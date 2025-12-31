from typing import List
from uuid import UUID

from fastapi import APIRouter, Depends
from fastapi_restful.cbv import cbv
from application.services import CustomerApplicationService
from domain import Customer
from infra.db.repositories import CustomerRepositoryFactory
from api.schemas import CustomerUpdateInputSchema

def get_service() -> CustomerApplicationService:
    return CustomerApplicationService(CustomerRepositoryFactory.create(),)

customer_router = APIRouter(
    prefix="",
)


@cbv(customer_router)
class CustomerRouter:

    service: CustomerApplicationService = Depends(get_service)

    @customer_router.get("/{id}", response_model=Customer)
    async def get_by_id(self, id: UUID):
        return await self.service.get_customer_by_id(id)

    @customer_router.put("/{id}", response_model=Customer)
    async def update_customer(self, id: UUID, data: CustomerUpdateInputSchema):
        return await self.service.update_customer(id, Customer.model_validate(data.model_dump(exclude_unset=True)))
