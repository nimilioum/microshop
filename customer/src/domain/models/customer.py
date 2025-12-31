from typing import Any

from microshop_lib.domain import BaseDomainModel
from pydantic import Field


class Customer(BaseDomainModel):
    first_name: str | None = Field(default=None, max_length=100)
    last_name: str | None = Field(default=None, max_length=100)
    email: str | None = Field(default=None, max_length=100)
    address: str | None = Field(default=None, max_length=1000)
    phone: str | None = Field(default=None, max_length=100)

    def has_address(self) -> bool:
        return bool(self.address)
