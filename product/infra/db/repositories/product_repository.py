from typing import List
from uuid import UUID

from domain.models import Product
from domain.repositories import IProductRepository
from sqlmodel import Session, select
from microshop_lib.errors import ObjectChangedError, ObjectNotFoundError, DomainError
from microshop_lib.db import DBSession
from infra.db.models import ProductDB
from sqlalchemy.exc import IntegrityError
from psycopg.errors import UniqueViolation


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
        try:
            self.session.commit()
        except IntegrityError as e:
            self.session.rollback()
            if isinstance(e.orig, UniqueViolation):
                raise DomainError("Product name already exists")
        self.session.refresh(p)

        return Product.model_validate(p.model_dump())

    async def update(self, product: Product) -> Product:
        p = await self._get_by_id(product.id)
        if p.updated_at != product.updated_at:
            raise ObjectChangedError("Product has already been changed")
        p.sqlmodel_update(product.model_dump())
        p = self.session.merge(p)
        try:
            self.session.commit()
        except IntegrityError as e:
            self.session.rollback()
            if isinstance(e.orig, UniqueViolation):
                raise DomainError("Product name already exists")
        self.session.refresh(p)

        return Product.model_validate(p.model_dump())

    async def get(self, product_id: UUID) -> Product:
        product = await self._get_by_id(product_id)

        return Product.model_validate(product.model_dump())

    async def get_products_by_category(self, category_id: UUID) -> List[Product]:
        statement = select(ProductDB).where(ProductDB.category_id == category_id)
        results = self.session.exec(statement).all()

        products: List[Product] = []
        for r in results:
            products.append(Product.model_validate(r.model_dump()))

        return products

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

