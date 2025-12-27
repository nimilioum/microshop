from microshop_lib.db import BaseModel
from sqlmodel import Field


class CategoryDB(BaseModel, table=True):
    __tablename__ = 'categories'

    name: str = Field(max_length=100, unique=True, index=True)
