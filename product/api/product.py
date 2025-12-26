from fastapi import APIRouter, Depends
from application.services import ProductApplicationService
from starlette.status import HTTP_204_NO_CONTENT

from domain import Product

router = APIRouter(
    prefix="/",
)

@router.get("/{id}", response_model=Product)
async def get_product_by_id(id:int, service: ProductApplicationService = Depends(ProductApplicationService)):
    return service.get_product_by_id(id)

@router.post("/", response_model=Product)
async def create_product(product: Product, service: ProductApplicationService = Depends(ProductApplicationService)):
    return service.create_product(product)

@router.put("/{id}", response_model=Product)
async def update_product(product: Product, service: ProductApplicationService = Depends(ProductApplicationService)):
    return service.update_product(product)

@router.delete("/{id}", response_model=None, status_code=HTTP_204_NO_CONTENT)
async def delete_product(id: int, service: ProductApplicationService = Depends(ProductApplicationService)):
    return service.delete_product(id)