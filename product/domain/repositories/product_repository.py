from abc import ABC, abstractmethod
from lib.repository import IRepository
from product.domain import Product

class IProductRepository(IRepository, ABC):

    def create(self, product: Product) -> None:
        pass

    def update(self, product: Product) -> None:
        pass

    def get(self, id: int) -> Product:
        pass

    def delete(self, product: Product) -> None:
        pass