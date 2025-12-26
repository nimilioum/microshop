from domain.models import Product
from domain.repositories import IProductRepository
from sqlmodel import Session, select
from microshop_lib.errors import ObjectChangedError, ObjectNotFoundError
from microshop_lib.db import DBSession


class ProductRepository(IProductRepository):

    def __init__(self, session: Session):
        self.session = session

    async def create(self, product: Product) -> Product:
        self.session.add(product)
        self.session.commit()

        return product

    async def update(self, product: Product) -> Product:
        statement = select(Product).where(Product.id == product.id, Product.updated_at == product.updated_at)
        product_old = self.session.exec(statement).first()
        if product_old is None:
            raise ObjectChangedError("Product has already been changed")
        self.session.add(product)
        self.session.commit()

        return product

    async def get(self, product_id: int) -> Product:
        product = self.session.get(Product, id)
        if product is None:
            raise ObjectNotFoundError("Product not found")

        return product

    async def delete(self, product_id: int) -> None:
        product = self.get(product_id)
        if product is None:
            raise ObjectNotFoundError("Product not found")

        self.session.delete(product)
        self.session.commit()


class ProductRepositoryFactory:
    @staticmethod
    def create() -> ProductRepository:
        session = DBSession()
        return ProductRepository(session.get_session())

