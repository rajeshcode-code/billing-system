from decimal import Decimal

from pydantic import BaseModel, ConfigDict, Field


class PurchaseItemBase(BaseModel):
    product_id: int
    quantity: int = Field(gt=0)
    unit_price: Decimal = Field(gt=0, decimal_places=2)


class PurchaseItemCreate(PurchaseItemBase):
    pass


class PurchaseItemResponse(PurchaseItemBase):
    id: int
    purchase_id: int
    total_price: Decimal

    model_config = ConfigDict(from_attributes=True)