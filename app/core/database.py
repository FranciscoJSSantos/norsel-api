from sqlalchemy import create_engine, event
from sqlalchemy.orm import sessionmaker
from typing import Generator

from .config import settings

# Configura connect_args apropriadamente para cada tipo de banco
if "sqlite" in settings.DATABASE_URL:
    connect_args = {
        "check_same_thread": False,
    }
else:
    connect_args = {}

engine = create_engine(
    settings.DATABASE_URL,
    connect_args=connect_args,
    echo=False,
)

# Para SQLite, garante que usa UTF-8
if "sqlite" in settings.DATABASE_URL:
    @event.listens_for(engine, "connect")
    def set_sqlite_pragma(dbapi_conn, connection_record):
        cursor = dbapi_conn.cursor()
        cursor.execute("PRAGMA encoding = 'UTF-8'")
        cursor.close()

SessionLocal = sessionmaker(autocommit=False, autoflush=False, bind=engine)


def get_db() -> Generator:
    db = SessionLocal()
    try:
        yield db
    finally:
        db.close()
