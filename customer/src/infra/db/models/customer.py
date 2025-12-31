from microshop_lib.db import BaseModel
from sqlmodel import Field, UniqueConstraint


class CustomerDB(BaseModel, table=True):
    __tablename__ = 'customers'

    __table_args__ = (
        UniqueConstraint("phone", name="uq_customer_phone"),
        UniqueConstraint("email", name="uq_customer_email"),
    )

    first_name: str | None = Field(max_length=100)
    last_name: str | None = Field(max_length=100)
    email: str | None = Field(max_length=100, unique=True)
    address: str | None = Field(max_length=1000)
    phone: str | None = Field(max_length=100, unique=True)
