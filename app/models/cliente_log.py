from datetime import datetime
from sqlalchemy import String, Integer, ForeignKey, DateTime, JSON
from sqlalchemy.orm import Mapped, mapped_column, relationship
from typing import Dict, Any, TYPE_CHECKING

from .base import Base

if TYPE_CHECKING:
    from .cliente import Cliente
    from .user import User


class ClienteLog(Base):
    __tablename__ = "cliente_logs"

    id: Mapped[int] = mapped_column(primary_key=True, index=True)
    cliente_id: Mapped[int] = mapped_column(ForeignKey("clientes.id"), nullable=False)
    user_id: Mapped[int] = mapped_column(ForeignKey("users.id"), nullable=False)
    action: Mapped[str] = mapped_column(String(50), nullable=False)
    changes: Mapped[Dict[str, Any] | None] = mapped_column(JSON, nullable=True)
    created_at: Mapped[datetime] = mapped_column(DateTime, default=datetime.utcnow, nullable=False)

    # Relationships
    cliente: Mapped["Cliente"] = relationship("Cliente", back_populates="logs")
    user: Mapped["User"] = relationship("User", back_populates="cliente_logs")
