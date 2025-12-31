from abc import ABC
from typing import Optional
from uuid import UUID
from domain.repositories import ICustomerRepository
from domain.models import Customer


class CustomerService:

    def __init__(self, repo: ICustomerRepository):
        self.repo = repo

    async def get_customer(self, customer_id: UUID) -> Customer:
        return await self.repo.get(customer_id)

    async def create_customer(self, customer_id: UUID, email: Optional[str]) -> Customer:
        return await self.repo.create(Customer.model_validate({
            'email': email,
            'id': customer_id
        }))

    async def update_customer(self, customer_id: UUID, customer: Customer) -> Customer:
        customer.id = customer_id
        return await self.repo.update(customer_id, customer)

    async def check_customer_has_admin(self, customer_id: UUID) -> bool:
        c = await self.repo.get(customer_id)
        return c.has_address()

