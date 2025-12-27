from abc import ABC, abstractmethod
from typing import List
from uuid import UUID

from microshop_lib.repository import IRepository
from domain.models import Product, Category


class ICategoryRepository(IRepository, ABC):

    @abstractmethod
    async def get(self, category_id: UUID) -> Category:
        pass

    @abstractmethod
    async def get_all(self) -> List[Category]:
        pass

    @abstractmethod
    async def create(self, category: Category) -> Category:
        pass

    @abstractmethod
    async def update(self, category_id: UUID, category: Category) -> Category:
        pass

    @abstractmethod
    async def delete(self, category_id: UUID) -> None:
        pass
