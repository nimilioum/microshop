from uuid import UUID

from domain.models import Product
from domain.repositories import IProductRepository
from sqlmodel import Session, select
from microshop_lib.errors import ObjectChangedError, ObjectNotFoundError
from microshop_lib.db import DBSession
from infra.db.models import ProductDB


class ProductRepository(IProductRepository):

    def __init__(self, session: Session):
        self.session = session

    async def _get_by_id(self, product_id: UUID) -> ProductDB:
        product = self.session.get(ProductDB, product_id)
        if product is None:
            raise ObjectNotFoundError("Product not found")

        return ProductDB.model_validate(product.model_dump())

    async def create(self, product: Product) -> Product:
        p = ProductDB.model_validate(product.model_dump())
        self.session.add(p)
        self.session.commit()
        self.session.refresh(p)

        return Product.model_validate(p.model_dump())

    async def update(self, product: Product) -> Product:
        p = await self._get_by_id(product.id)
        if p.updated_at != product.updated_at:
            raise ObjectChangedError("Product has already been changed")
        p.sqlmodel_update(product.model_dump())
        p = self.session.merge(p)
        self.session.commit()
        self.session.refresh(p)

        return Product.model_validate(p.model_dump())

    async def get(self, product_id: UUID) -> Product:
        product = await self._get_by_id(product_id)

        return Product.model_validate(product.model_dump())

    async def delete(self, product_id: UUID) -> None:
        product = await self._get_by_id(product_id)

        product = self.session.merge(product)
        self.session.delete(product)
        self.session.commit()


class ProductRepositoryFactory:
    @staticmethod
    def create() -> ProductRepository:
        session = DBSession()
        return ProductRepository(session.get_session())

