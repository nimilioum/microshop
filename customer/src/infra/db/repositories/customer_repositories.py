from uuid import UUID

from microshop_lib.db.session import DBSession
from microshop_lib.errors.errors import ObjectNotFoundError, ObjectChangedError, DomainError
from psycopg.errors import UniqueViolation
from sqlalchemy.exc import IntegrityError
from sqlmodel import Session

from domain.models import Customer
from domain.repositories import ICustomerRepository
from infra.db.models import CustomerDB


class CustomerRepository(ICustomerRepository):

    def __init__(self, session: Session):
        self.session = session

    async def _get_by_id(self, customer_id: UUID) -> CustomerDB:
        product = self.session.get(CustomerDB, customer_id)
        if product is None:
            raise ObjectNotFoundError("Product not found")

        return CustomerDB.model_validate(product.model_dump())

    async def update(self, costumer_id: UUID, customer: Customer) -> Customer:
        c = await self._get_by_id(costumer_id)
        if c.updated_at != customer.updated_at:
            raise ObjectChangedError("Customer already changed")
        c.sqlmodel_update(customer.model_dump(exclude_unset=True))
        c = self.session.merge(c)
        try:
            self.session.commit()
        except IntegrityError as e:
            self.session.rollback()

            if isinstance(e.orig, UniqueViolation):
                match e.orig.constraint_name:
                    case "uq_customer_phone":
                        raise DomainError("Customer phone already exists")
                    case "uq_customer_email":
                        raise DomainError("Customer email already exists")
        self.session.refresh(c)
        return Customer.model_validate(c.model_dump())

    async def get(self, costumer_id: UUID) -> Customer:
        c = await self._get_by_id(costumer_id)
        return Customer.model_validate(c.model_dump())

    async def create(self, customer: Customer) -> Customer:
        c = CustomerDB.model_validate(customer.model_dump())
        self.session.add(c)
        self.session.commit()
        self.session.refresh(c)
        return Customer.model_validate(c.model_dump())


class CustomerRepositoryFactory:

    @staticmethod
    def create() -> CustomerRepository:
        session = DBSession()
        return CustomerRepository(session.get_session())
