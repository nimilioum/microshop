from domain.models import Product
from domain.repositories import IProductRepository


class ProductService:

    def __init__(self, repo: IProductRepository):
        self.repo = repo

    async def create_product(self, product: Product) -> Product:
        await self.repo.create(product)

    async def update_product(self, product: Product) -> Product:
        await self.repo.update(product)

    async def delete_product(self, product: Product) -> None:
        await self.repo.delete(product)

    async def get_product_by_id(self, product_id: int) -> Product:
        return await self.repo.get(product_id)
