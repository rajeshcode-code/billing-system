from decimal import Decimal

from pydantic import BaseModel, EmailStr, Field


class BillingItemRequest(BaseModel):
    product_id: str = Field(min_length=1)
    quantity: int = Field(gt=0)


class BillingRequest(BaseModel):
    customer_email: EmailStr
    items: list[BillingItemRequest] = Field(min_length=1)
    paid_amount: Decimal = Field(gt=0)


class DenominationResult(BaseModel):
    value: int
    count: int


class BillingItemResponse(BaseModel):
    product_id: str
    product_name: str
    quantity: int
    unit_price: Decimal
    purchase_price: Decimal
    tax_percentage: Decimal
    tax_amount: Decimal
    total_price: Decimal


class BillingResponse(BaseModel):
    purchase_id: int
    customer_email: EmailStr

    items: list[BillingItemResponse]

    total_without_tax: Decimal
    total_tax: Decimal
    total_payable: Decimal
    rounded_total: Decimal
    paid_amount: Decimal
    balance_amount: Decimal

    denominations: list[DenominationResult]