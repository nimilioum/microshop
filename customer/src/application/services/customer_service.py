from uuid import UUID
from domain.models import Customer
from domain.repositories import ICustomerRepository
from domain.service import CustomerService


class CustomerApplicationService:

    def __init__(self, repo: ICustomerRepository):
        self.service = CustomerService(repo)

    async def update_customer(self, customer_id: UUID, customer: Customer):
        return await self.service.update_customer(customer_id, customer)

    async def get_customer_by_id(self, customer_id: UUID) -> Customer:
        return await self.service.get_customer(customer_id)
