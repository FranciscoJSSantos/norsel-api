from sqlalchemy import String, Text, Integer, JSON
from sqlalchemy.orm import Mapped, mapped_column, relationship
from typing import List, TYPE_CHECKING

from .base import Base, TimestampMixin

if TYPE_CHECKING:
    from .servico_log import ServicoLog


class Servico(Base, TimestampMixin):
    __tablename__ = "servicos"

    id: Mapped[int] = mapped_column(primary_key=True, index=True)
    titulo: Mapped[str] = mapped_column(String(500), nullable=False)
    descricao: Mapped[str] = mapped_column(Text, nullable=False)
    caracteristicas: Mapped[List[str]] = mapped_column(JSON, nullable=False, default=list)
    imagem: Mapped[str | None] = mapped_column(String(500), nullable=True)
    ordem: Mapped[int] = mapped_column(Integer, default=0, nullable=False)

    # Relationships
    logs: Mapped[List["ServicoLog"]] = relationship("ServicoLog", back_populates="servico", cascade="all, delete-orphan")
