from datetime import datetime
from pydantic import BaseModel, Field
from uuid import UUID


class CategoryCreateInputSchema(BaseModel):
    name: str = Field(max_length=100)


class CategoryUpdateInputSchema(BaseModel):
    name: str = Field(max_length=100)
    updated_at: datetime
