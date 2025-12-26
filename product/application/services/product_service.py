from domain import Product, IProductRepository
from domain.services import ProductService
from fastapi import Depends
from infra.db.repositories import ProductRepositoryFactory

class ProductApplicationService:

    def __init__(self, repo: IProductRepository):
        self.service =  ProductService(repo)

    async def get_product_by_id(self, product_id: int) -> Product:
        return await self.service.get_product_by_id(product_id)

    async def create_product(self, product: Product) -> Product:
        return await self.service.create_product(product)

    async def update_product(self, product: Product) -> Product:
        return await self.service.update_product(product)

    async def delete_product(self, product: Product) -> None:
        await self.service.delete_product(product)
