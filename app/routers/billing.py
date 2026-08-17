from decimal import Decimal

from fastapi import (
    APIRouter,
    BackgroundTasks,
    Depends,
    HTTPException,
    status,
)
from sqlalchemy.orm import Session

from app.database import get_db
from app.models.denomination import Denomination
from app.models.product import Product
from app.models.purchase import Purchase
from app.models.purchase_item import PurchaseItem
from app.schemas.billing import BillingRequest, BillingResponse
from app.services.denomination_service import calculate_change
from app.services.email_service import send_invoice_email


router = APIRouter(
    prefix="/billing",
    tags=["Billing"],
)


@router.post(
    "/",
    response_model=BillingResponse,
    status_code=status.HTTP_201_CREATED,
)
def generate_bill(
    request: BillingRequest,
    background_tasks: BackgroundTasks,
    db: Session = Depends(get_db),
):
    try:
        billing_items = []

        total_without_tax = Decimal("0.00")
        total_tax = Decimal("0.00")

        # ---------------------------------------------
        # 1. Validate products and calculate item totals
        # ---------------------------------------------
        for item in request.items:

            product = (
                db.query(Product)
                .filter(
                    Product.product_id == item.product_id
                )
                .with_for_update()
                .first()
            )

            if not product:
                raise HTTPException(
                    status_code=status.HTTP_404_NOT_FOUND,
                    detail=(
                        f"Product '{item.product_id}' "
                        "not found"
                    ),
                )

            if product.available_stock < item.quantity:
                raise HTTPException(
                    status_code=status.HTTP_400_BAD_REQUEST,
                    detail=(
                        f"Insufficient stock for "
                        f"'{product.product_id}'. "
                        f"Available stock: "
                        f"{product.available_stock}"
                    ),
                )

            unit_price = Decimal(product.unit_price)
            tax_percentage = Decimal(
                product.tax_percentage
            )

            purchase_price = (
                unit_price * item.quantity
            )

            tax_amount = (
                purchase_price
                * tax_percentage
                / Decimal("100")
            )

            total_price = (
                purchase_price + tax_amount
            )

            total_without_tax += purchase_price
            total_tax += tax_amount

            billing_items.append(
                {
                    "product": product,
                    "product_id": product.product_id,
                    "product_name": product.name,
                    "quantity": item.quantity,
                    "unit_price": unit_price,
                    "purchase_price": purchase_price,
                    "tax_percentage": tax_percentage,
                    "tax_amount": tax_amount,
                    "total_price": total_price,
                }
            )

        # ---------------------------------------------
        # 2. Calculate totals
        # ---------------------------------------------
        total_payable = (
            total_without_tax + total_tax
        )

        # Round down as required
        rounded_total = Decimal(
            int(total_payable)
        )

        # ---------------------------------------------
        # 3. Validate payment
        # ---------------------------------------------
        if request.paid_amount < rounded_total:
            raise HTTPException(
                status_code=status.HTTP_400_BAD_REQUEST,
                detail=(
                    f"Insufficient payment. "
                    f"Required: {rounded_total}, "
                    f"Received: {request.paid_amount}"
                ),
            )

        balance_amount = (
            request.paid_amount - rounded_total
        )

        # ---------------------------------------------
        # 4. Calculate exact change
        # ---------------------------------------------
        balance_for_change = int(balance_amount)

        try:
            denomination_result = calculate_change(
                balance_for_change,
                db,
            )
        except ValueError as exc:
            raise HTTPException(
                status_code=status.HTTP_400_BAD_REQUEST,
                detail=str(exc),
            ) from exc

        # ---------------------------------------------
        # 5. Create Purchase
        # ---------------------------------------------
        purchase = Purchase(
            customer_email=str(
                request.customer_email
            ),
            total_without_tax=total_without_tax,
            total_tax=total_tax,
            total_payable=total_payable,
            rounded_total=rounded_total,
            paid_amount=request.paid_amount,
            balance_amount=balance_amount,
        )

        db.add(purchase)
        db.flush()

        # ---------------------------------------------
        # 6. Create Purchase Items
        # ---------------------------------------------
        for item in billing_items:

            product = item["product"]

            purchase_item = PurchaseItem(
                purchase_id=purchase.id,
                product_id=product.id,
                quantity=item["quantity"],
                unit_price=item["unit_price"],
                tax_percentage=item[
                    "tax_percentage"
                ],
                purchase_price=item[
                    "purchase_price"
                ],
                tax_amount=item["tax_amount"],
                total_price=item["total_price"],
            )

            db.add(purchase_item)

            # Reduce product stock
            product.available_stock -= item[
                "quantity"
            ]

        # ---------------------------------------------
        # 7. Reduce denomination stock
        # ---------------------------------------------
        for denomination_item in denomination_result:

            value = denomination_item["value"]
            count = denomination_item["count"]

            denomination = (
                db.query(Denomination)
                .filter(
                    Denomination.value == value
                )
                .with_for_update()
                .first()
            )

            if not denomination:
                raise HTTPException(
                    status_code=status.HTTP_400_BAD_REQUEST,
                    detail=(
                        f"Denomination {value} "
                        "not found"
                    ),
                )

            if denomination.available_count < count:
                raise HTTPException(
                    status_code=status.HTTP_400_BAD_REQUEST,
                    detail=(
                        f"Insufficient denomination "
                        f"stock for {value}"
                    ),
                )

            denomination.available_count -= count

        # ---------------------------------------------
        # 8. Commit transaction
        # ---------------------------------------------
        db.commit()
        db.refresh(purchase)

        # ---------------------------------------------
        # 9. Build billing response
        # ---------------------------------------------
        billing_response = BillingResponse(
            purchase_id=purchase.id,
            customer_email=request.customer_email,
            items=[
                {
                    "product_id": item["product_id"],
                    "product_name": item["product_name"],
                    "quantity": item["quantity"],
                    "unit_price": item["unit_price"],
                    "purchase_price": item[
                        "purchase_price"
                    ],
                    "tax_percentage": item[
                        "tax_percentage"
                    ],
                    "tax_amount": item[
                        "tax_amount"
                    ],
                    "total_price": item[
                        "total_price"
                    ],
                }
                for item in billing_items
            ],
            total_without_tax=total_without_tax,
            total_tax=total_tax,
            total_payable=total_payable,
            rounded_total=rounded_total,
            paid_amount=request.paid_amount,
            balance_amount=balance_amount,
            denominations=denomination_result,
        )

        # ---------------------------------------------
        # 10. Send invoice in background
        # ---------------------------------------------
        background_tasks.add_task(
            send_invoice_email,
            str(request.customer_email),
            billing_response,
        )

        return billing_response

    except HTTPException:
        db.rollback()
        raise

    except Exception:
        db.rollback()

        raise HTTPException(
            status_code=status.HTTP_500_INTERNAL_SERVER_ERROR,
            detail="Failed to generate bill",
        )