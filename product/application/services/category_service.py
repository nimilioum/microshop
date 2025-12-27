from typing import List
from uuid import UUID

from domain import Product, ICategoryRepository, IProductRepository, Category
from domain.services import CategoryService


class CategoryApplicationService:
    def __init__(self, repo: ICategoryRepository, product_repo: IProductRepository) -> None:
        self.service = CategoryService(repo, product_repo)

    async def create_category(self, category: Category) -> Category:
        return await self.service.create_category(category)

    async def update_category(self, category_id: UUID, category: Category) -> Category:
        return await self.service.update_category(category_id, category)

    async def get_all_categories(self) -> List[Category]:
        return await self.service.get_all_categories()

    async def get_category_by_id(self, category_id: UUID) -> Category:
        return await self.service.get_by_id(category_id)

    async def get_category_products(self, category_id: UUID) -> List[Product]:
        return await self.service.get_category_products(category_id)

    async def delete_category(self, category_id: UUID) -> None:
        return await self.service.delete_category(category_id)
