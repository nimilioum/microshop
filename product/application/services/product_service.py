from uuid import UUID

from domain import Product, IProductRepository
from domain.services import ProductService
from fastapi import Depends
from infra.db.repositories import ProductRepositoryFactory

class ProductApplicationService:

    def __init__(self, repo: IProductRepository):
        self.service =  ProductService(repo)

    async def get_product_by_id(self, product_id: UUID) -> Product:
        return await self.service.get_product_by_id(product_id)

    async def create_product(self, product: Product) -> Product:
        p = await self.service.create_product(product)
        print(p)
        return p

    async def update_product(self, product: Product) -> Product:
        return await self.service.update_product(product)

    async def delete_product(self, product_id: UUID) -> None:
        await self.service.delete_product(product_id)
