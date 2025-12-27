from pydantic import Field, model_validator
from microshop_lib.domain import BaseDomainModel


class Category(BaseDomainModel):
    name: str = Field(max_length=100)
