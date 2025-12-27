from typing import List
from uuid import UUID

from fastapi import APIRouter, Depends
from fastapi_restful.cbv import cbv
from starlette.status import HTTP_204_NO_CONTENT
from application.services import CategoryApplicationService
from domain import Category, Product
from infra.db.repositories import CategoryRepositoryFactory, ProductRepositoryFactory
from api.schemas import CategoryCreateInputSchema, CategoryUpdateInputSchema

def get_service() -> CategoryApplicationService:
    return CategoryApplicationService(CategoryRepositoryFactory.create(), ProductRepositoryFactory.create())

category_router = APIRouter(
    prefix="/category",
)


@cbv(category_router)
class CategoryRouter:
    service: CategoryApplicationService = Depends(get_service)

    @category_router.get("/", response_model=List[Category])
    async def get_all_categories(self):
        return await self.service.get_all_categories()

    @category_router.get("/{id}", response_model=Category)
    async def get_one_category(self, id: UUID):
        return await self.service.get_category_by_id(id)

    @category_router.post("/", response_model=Category)
    async def create_category(self, category: CategoryCreateInputSchema):
        return await self.service.create_category(Category.model_validate(category.model_dump()))

    @category_router.put("/{id}", response_model=Category)
    async def update_category(self, id: UUID, category: CategoryUpdateInputSchema):
        return await self.service.update_category(id, Category.model_load(category.model_dump()))

    @category_router.get("/{id}/products", response_model=list[Product])
    async def get_all_products(self, id: UUID):
        return await self.service.get_category_products(id)

    @category_router.delete("/{id}", response_model=None, status_code=HTTP_204_NO_CONTENT)
    async def delete_category(self, id: UUID):
        return await self.service.delete_category(id)
