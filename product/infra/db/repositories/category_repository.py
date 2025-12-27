from typing import List
from uuid import UUID
from sqlalchemy.exc import IntegrityError
from psycopg.errors import UniqueViolation
from sqlmodel import Session, select

from microshop_lib.errors import ObjectNotFoundError, ObjectChangedError, DomainError
from domain.models import Category
from domain.repositories import ICategoryRepository
from microshop_lib.db import DBSession
from infra.db.models import CategoryDB

class CategoryRepository(ICategoryRepository):

    def __init__(self, session: Session):
        self.session = session

    async def _get_by_id(self, category_id: UUID) -> CategoryDB:
        category = self.session.get(CategoryDB, category_id)
        if category is None:
            raise ObjectNotFoundError("Category not found")

        return CategoryDB.model_validate(category.model_dump())

    async def get(self, category_id: UUID) -> Category:
        category = await self._get_by_id(category_id)

        return Category.model_validate(category.model_dump())

    async def get_all(self) -> List[Category]:
        results = self.session.exec(select(CategoryDB)).all()
        categories: list[Category] = []
        for result in results:
            categories.append(Category.model_validate(result.model_dump()))
        return categories

    async def create(self, category: Category) -> Category:
        c = CategoryDB.model_validate(category.model_dump())
        self.session.add(c)
        try:
            self.session.commit()
        except IntegrityError as e:
            self.session.rollback()
            print("IntegrityError")

            if isinstance(e.orig, UniqueViolation):
                raise DomainError("Category name already exists") from e

        self.session.refresh(c)

        return Category.model_validate(c.model_dump())

    async def update(self, category_id: UUID, category: Category) -> Category:
        c = await self._get_by_id(category_id)
        if c.updated_at != category.updated_at:
            raise ObjectChangedError("Category has already been changed")
        c.sqlmodel_update(category.model_dump())
        c = self.session.merge(c)
        try:
            self.session.commit()
        except IntegrityError as e:
            self.session.rollback()
            if isinstance(e.orig, UniqueViolation):
                raise DomainError("Category name already exists") from e
        self.session.refresh(c)

        return Category.model_validate(c.model_dump())


    async def delete(self, category_id: UUID) -> None:
        category = await self._get_by_id(category_id)

        category = self.session.merge(category)
        self.session.delete(category)
        self.session.commit()


class CategoryRepositoryFactory:

    @staticmethod
    def create() -> CategoryRepository:
        return CategoryRepository(DBSession().get_session())
