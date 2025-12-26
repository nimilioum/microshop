from microshop_lib.db import BaseModel
from sqlmodel import Field
from decimal import Decimal

class ProductDB(BaseModel, table=True):
    __tablename__ = "products"

    name: str = Field(max_length=100, unique=True)
    description: str = Field(max_length=500)
    quantity: int = Field(ge=0)
    price: Decimal = Field(ge=0)