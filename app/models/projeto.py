from sqlalchemy import String, Text, Integer
from sqlalchemy.orm import Mapped, mapped_column, relationship
from typing import List, TYPE_CHECKING

from .base import Base, TimestampMixin

if TYPE_CHECKING:
    from .projeto_log import ProjetoLog


class Projeto(Base, TimestampMixin):
    __tablename__ = "projetos"

    id: Mapped[int] = mapped_column(primary_key=True, index=True)
    nome: Mapped[str] = mapped_column(String(500), nullable=False)
    local: Mapped[str] = mapped_column(String(500), nullable=False)
    ano: Mapped[str] = mapped_column(String(4), nullable=False)
    descricao: Mapped[str] = mapped_column(Text, nullable=False)
    imagem: Mapped[str] = mapped_column(String(500), nullable=False)
    ordem: Mapped[int] = mapped_column(Integer, default=0, nullable=False)

    # Relationships
    logs: Mapped[List["ProjetoLog"]] = relationship("ProjetoLog", back_populates="projeto", cascade="all, delete-orphan")
