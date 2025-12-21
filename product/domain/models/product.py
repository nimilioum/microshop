from pydantic import BaseModel, Field, model_validator


class Product(BaseModel):
    id: int = Field(alias="_id")
    name: str = Field(alias="name", max_length=100)
    description: str
    quantity: int = Field(alias="quantity", ge=0)
    price: float = Field(alias="price", ge=0)
