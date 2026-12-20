
from decimal import Decimal

from pydantic import BaseModel, Field, ConfigDict


# Schema for creating a product
class ProductCreate(BaseModel):

    name: str = Field(
        min_length=2,
        max_length=200
    )

    description: str | None = None

    price: Decimal = Field(
        gt=0
    )

    stock: int = Field(
        ge=0
    )

    category_id: int


# Schema for updating a product
class ProductUpdate(BaseModel):

    name: str | None = Field(
        default=None,
        min_length=2,
        max_length=200
    )

    description: str | None = None

    price: Decimal | None = Field(
        default=None,
        gt=0
    )

    stock: int | None = Field(
        default=None,
        ge=0
    )

    category_id: int | None = None


# Schema for returning product details
class ProductResponse(BaseModel):

    id: int
    name: str
    description: str | None
    price: Decimal
    stock: int
    category_id: int

    model_config = ConfigDict(from_attributes=True)
