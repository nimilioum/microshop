from uuid import UUID

from microshop_lib.db import BaseModel
from sqlmodel import Field, Relationship
from decimal import Decimal

from .category import CategoryDB


class ProductDB(BaseModel, table=True):
    __tablename__ = "products"

    name: str = Field(max_length=100, unique=True)
    description: str = Field(max_length=500)
    quantity: int = Field(ge=0)
    price: Decimal = Field(ge=0)
    category_id: UUID = Field(default=None, foreign_key="categories.id", ondelete='SET NULL', nullable=True)
    category: CategoryDB | None = Relationship()