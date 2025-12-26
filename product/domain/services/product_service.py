from uuid import UUID

from domain.models import Product
from domain.repositories import IProductRepository


class ProductService:

    def __init__(self, repo: IProductRepository):
        self.repo = repo

    async def create_product(self, product: Product) -> Product:
        return await self.repo.create(product)

    async def update_product(self, product: Product) -> Product:
        return await self.repo.update(product)

    async def delete_product(self, product_id: UUID) -> None:
        return await self.repo.delete(product_id)

    async def get_product_by_id(self, product_id: UUID) -> Product:
        return await self.repo.get(product_id)
