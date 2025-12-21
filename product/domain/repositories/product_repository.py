from abc import ABC, abstractmethod
from lib.repository import IRepository
from product.domain import Product

class IProductRepository(IRepository, ABC):

    @abstractmethod
    async def create(self, product: Product) -> None:
        pass

    @abstractmethod
    async def update(self, product: Product) -> None:
        pass

    @abstractmethod
    async def get(self, id: int) -> Product:
        pass

    @abstractmethod
    async def delete(self, product: Product) -> None:
        pass