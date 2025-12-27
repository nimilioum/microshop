from datetime import datetime
from pydantic import BaseModel, Field
from uuid import UUID


class ProductCreateInputSchema(BaseModel):
    name: str = Field(max_length=100)
    description: str = Field(max_length=500)
    quantity: int = Field(ge=0)
    price: float = Field(ge=0)
    category_id: UUID | None = Field(default=None)


class ProductUpdateInputSchema(BaseModel):
    name: str = Field(max_length=100)
    description: str = Field(max_length=500)
    quantity: int = Field(ge=0)
    price: float = Field(ge=0)
    category_id: UUID | None = Field(default=None)
    updated_at: datetime

