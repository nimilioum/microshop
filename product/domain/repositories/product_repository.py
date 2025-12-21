from abc import ABC, abstractmethod
from lib.repository import IRepository
from product.domain import Product

class IProductRepository(IRepository, ABC):

    @abstractmethod
    def create(self, product: Product) -> None:
        pass

    @abstractmethod
    def update(self, product: Product) -> None:
        pass

    @abstractmethod
    def get(self, id: int) -> Product:
        pass

    @abstractmethod
    def delete(self, product: Product) -> None:
        pass