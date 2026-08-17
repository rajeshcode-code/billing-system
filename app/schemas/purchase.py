from decimal import Decimal

from pydantic import BaseModel, ConfigDict, EmailStr


class PurchaseItemCreate(BaseModel):
    product_id: int
    quantity: int
    unit_price: Decimal
    purchase_price: Decimal
    tax_percentage: Decimal
    tax_amount: Decimal
    total_price: Decimal


class PurchaseCreate(BaseModel):
    customer_email: EmailStr

    total_without_tax: Decimal
    total_tax: Decimal
    total_payable: Decimal
    rounded_total: Decimal
    paid_amount: Decimal
    balance_amount: Decimal

    items: list[PurchaseItemCreate]


class PurchaseItemResponse(BaseModel):
    product_id: int
    quantity: int
    unit_price: Decimal
    purchase_price: Decimal
    tax_percentage: Decimal
    tax_amount: Decimal
    total_price: Decimal

    model_config = ConfigDict(
        from_attributes=True
    )


class PurchaseResponse(BaseModel):
    id: int
    customer_email: EmailStr

    total_without_tax: Decimal
    total_tax: Decimal
    total_payable: Decimal
    rounded_total: Decimal
    paid_amount: Decimal
    balance_amount: Decimal

    items: list[PurchaseItemResponse]

    model_config = ConfigDict(
        from_attributes=True
    )