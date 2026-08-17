from decimal import Decimal

from pydantic import BaseModel, ConfigDict, Field


class ProductBase(BaseModel):
    product_id: str = Field(
        min_length=1,
        max_length=50,
    )

    name: str = Field(
        min_length=1,
        max_length=150,
    )

    available_stock: int = Field(
        default=0,
        ge=0,
    )

    unit_price: Decimal = Field(
        gt=0,
        decimal_places=2,
    )

    tax_percentage: Decimal = Field(
        ge=0,
        le=100,
        decimal_places=2,
    )


class ProductCreate(ProductBase):
    pass


class ProductUpdate(BaseModel):
    name: str | None = Field(
        default=None,
        min_length=1,
        max_length=150,
    )

    available_stock: int | None = Field(
        default=None,
        ge=0,
    )

    unit_price: Decimal | None = Field(
        default=None,
        gt=0,
        decimal_places=2,
    )

    tax_percentage: Decimal | None = Field(
        default=None,
        ge=0,
        le=100,
        decimal_places=2,
    )


class ProductResponse(ProductBase):
    id: int

    model_config = ConfigDict(
        from_attributes=True,
    )