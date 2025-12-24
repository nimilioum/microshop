from abc import ABC, abstractmethod
from microshop_lib.repository import IRepository
from domain.models import Product

class IProductRepository(IRepository, ABC):

    @abstractmethod
    async def create(self, product: Product) -> None:
        pass

    @abstractmethod
    async def update(self, product: Product) -> None:
        pass

    @abstractmethod
    async def get(self, product_id: int) -> Product | None:
        pass

    @abstractmethod
    async def delete(self, product_id: int) -> None:
        pass