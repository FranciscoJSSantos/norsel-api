from sqlalchemy import String, Integer
from sqlalchemy.orm import Mapped, mapped_column, relationship
from typing import List, TYPE_CHECKING

from .base import Base, TimestampMixin

if TYPE_CHECKING:
    from .cliente_log import ClienteLog


class Cliente(Base, TimestampMixin):
    __tablename__ = "clientes"

    id: Mapped[int] = mapped_column(primary_key=True, index=True)
    alt: Mapped[str] = mapped_column(String(500), unique=True, index=True, nullable=False)
    src: Mapped[str] = mapped_column(String(500), nullable=False)
    title: Mapped[str] = mapped_column(String(500), nullable=False)
    ordem: Mapped[int] = mapped_column(Integer, default=0, nullable=False)

    # Relationships
    logs: Mapped[List["ClienteLog"]] = relationship("ClienteLog", back_populates="cliente", cascade="all, delete-orphan")
