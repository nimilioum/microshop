from uuid import UUID

from fastapi import APIRouter, Depends
from fastapi_restful.cbv import cbv
from starlette.status import HTTP_204_NO_CONTENT
from application.services import ProductApplicationService
from domain import Product
from infra.db.repositories import ProductRepositoryFactory
from api.schemas import ProductCreateInputSchema, ProductUpdateInputSchema

def get_service() -> ProductApplicationService:
    return ProductApplicationService(ProductRepositoryFactory.create())

product_router = APIRouter(
    prefix="",
)


@cbv(product_router)
class ProductRouter:
    service: ProductApplicationService = Depends(get_service)

    @product_router.get("/{id}", response_model=Product)
    async def get_product_by_id(self, id: UUID):
        return await self.service.get_product_by_id(id)

    @product_router.post("/", response_model=Product)
    async def create_product(self, product: ProductCreateInputSchema):
        return await self.service.create_product(Product.model_validate(product.model_dump()))

    @product_router.put("/{id}", response_model=Product)
    async def update_product(self, product: ProductUpdateInputSchema):
        return await self.service.update_product(Product.model_validate(product.model_dump()))

    @product_router.delete("/{id}", response_model=None, status_code=HTTP_204_NO_CONTENT)
    async def delete_product(self, id: UUID):
        return await self.service.delete_product(id)