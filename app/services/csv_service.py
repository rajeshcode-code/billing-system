import csv
import io

from sqlalchemy.orm import Session

from app.models.purchase import Purchase


def generate_purchase_csv(db: Session) -> str:
    output = io.StringIO()

    writer = csv.writer(output)

    writer.writerow([
        "purchase_id",
        "customer_email",
        "product_id",
        "product_name",
        "quantity",
        "unit_price",
        "purchase_price",
        "tax_percentage",
        "tax_amount",
        "total_price",
        "total_without_tax",
        "total_tax",
        "total_payable",
        "rounded_total",
        "paid_amount",
        "balance_amount",
        "created_at",
    ])

    purchases = (
        db.query(Purchase)
        .order_by(Purchase.id.desc())
        .all()
    )

    for purchase in purchases:

        for item in purchase.items:

            writer.writerow([
                purchase.id,
                purchase.customer_email,
                item.product.product_id,
                item.product.name,
                item.quantity,
                item.unit_price,
                item.purchase_price,
                item.tax_percentage,
                item.tax_amount,
                item.total_price,
                purchase.total_without_tax,
                purchase.total_tax,
                purchase.total_payable,
                purchase.rounded_total,
                purchase.paid_amount,
                purchase.balance_amount,
                purchase.created_at,
            ])

    return output.getvalue()