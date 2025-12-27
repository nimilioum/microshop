from typing import List
from uuid import UUID
from domain.models import Category, Product
from domain.repositories import ICategoryRepository, IProductRepository


class CategoryService:

    def __init__(self, repo: ICategoryRepository, product_repo: IProductRepository) -> None:
        self.repo = repo
        self.product_repo = product_repo


    async def get_by_id(self, category_id: UUID) -> Category:
        return await self.repo.get(category_id)

    async def get_all_categories(self) -> List[Category]:
        return await self.repo.get_all()

    async def get_category_products(self, category_id: UUID) -> List[Product]:
        return await self.product_repo.get_products_by_category(category_id)

    async def create_category(self, category: Category) -> Category:
        return await self.repo.create(category)

    async def update_category(self, category_id: UUID, category: Category) -> Category:
        return await self.repo.update(category_id, category)

    async def delete_category(self, category_id: UUID) -> None:
        return await self.repo.delete(category_id)
