from uuid import UUID
from pydantic import Field, model_validator
from microshop_lib.domain import BaseDomainModel


class Product(BaseDomainModel):
    name: str = Field(max_length=100)
    description: str = Field(max_length=500)
    quantity: int = Field(ge=0)
    price: float = Field(ge=0)
    category_id: UUID | None = Field(default=None)
