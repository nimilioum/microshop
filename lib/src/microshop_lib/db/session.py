import os
from sqlalchemy import Engine
from sqlmodel import create_engine, Session

def get_db_url() -> str:
    return (f"postgresql://{os.getenv('DB_USERNAME')}:{os.getenv('DB_PASSWORD')}"
           f"@{os.getenv('DB_ADDRESS')}:{os.getenv('DB_PORT')}/{os.getenv('DB_NAME')}")


def get_engine() -> Engine:
    return create_engine(get_db_url())


def get_session() -> Session:
    return Session(get_engine())