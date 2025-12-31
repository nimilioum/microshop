from abc import ABC, abstractmethod
from uuid import UUID

from microshop_lib.repository import IRepository

from domain.models import Customer


class ICustomerRepository(IRepository, ABC):

    @abstractmethod
    async def update(self, costumer_id: UUID, customer: Customer) -> Customer:
        pass

    @abstractmethod
    async def get(self, costumer_id: UUID) -> Customer:
        pass

    @abstractmethod
    async def create(self, customer: Customer) -> Customer:
        pass

