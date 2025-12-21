from uuid import UUID
from pydantic import BaseModel, Field, model_validator


class Product(BaseModel):
    id: UUID | None = None
    name: str = Field(max_length=100)
    description: str = Field(max_length=500)
    quantity: int = Field(ge=0)
    price: float = Field(ge=0)
