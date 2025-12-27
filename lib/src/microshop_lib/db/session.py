import os
from sqlalchemy import Engine
from sqlmodel import create_engine, Session
from microshop_lib.utils import Singleton

def get_db_url() -> str:
    return (f"postgresql+psycopg://{os.getenv('DB_USERNAME')}:{os.getenv('DB_PASSWORD')}"
           f"@{os.getenv('DB_ADDRESS')}:{os.getenv('DB_PORT')}/{os.getenv('DB_NAME')}")


class DBSession:
    __metaclass__ = Singleton

    def __init__(self):
        self.engine = create_engine(get_db_url())

    def get_session(self) -> Session:
        return Session(self.engine)
