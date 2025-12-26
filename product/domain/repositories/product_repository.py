from abc import ABC, abstractmethod
from uuid import UUID

from microshop_lib.repository import IRepository
from domain.models import Product

class IProductRepository(IRepository, ABC):

    @abstractmethod
    async def create(self, product: Product) -> Product:
        pass

    @abstractmethod
    async def update(self, product: Product) -> Product:
        pass

    @abstractmethod
    async def get(self, product_id: UUID) -> Product:
        pass

    @abstractmethod
    async def delete(self, product_id: UUID) -> None:
        pass