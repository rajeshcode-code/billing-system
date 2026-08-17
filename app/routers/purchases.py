from fastapi import APIRouter, Depends, HTTPException, status
from sqlalchemy import select
from sqlalchemy.orm import Session, selectinload

from app.database import get_db
from app.models.purchase import Purchase
from app.schemas.purchase import PurchaseResponse


router = APIRouter(
    prefix="/purchases",
    tags=["Purchases"],
)


@router.get(
    "/{purchase_id}",
    response_model=PurchaseResponse,
)
def get_purchase(
    purchase_id: int,
    db: Session = Depends(get_db),
):
    purchase = db.scalar(
        select(Purchase)
        .options(
            selectinload(Purchase.items)
        )
        .where(Purchase.id == purchase_id)
    )

    if not purchase:
        raise HTTPException(
            status_code=status.HTTP_404_NOT_FOUND,
            detail="Purchase not found.",
        )

    return purchase


@router.get(
    "/customer/{customer_email}",
    response_model=list[PurchaseResponse],
)
def get_customer_purchases(
    customer_email: str,
    db: Session = Depends(get_db),
):
    purchases = db.scalars(
        select(Purchase)
        .options(
            selectinload(Purchase.items)
        )
        .where(
            Purchase.customer_email == customer_email
        )
        .order_by(Purchase.created_at.desc())
    ).unique().all()

    return purchases