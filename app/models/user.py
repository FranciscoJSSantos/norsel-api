from datetime import datetime
from sqlalchemy import String, DateTime
from sqlalchemy.orm import Mapped, mapped_column, relationship
from typing import List, TYPE_CHECKING

from .base import Base, TimestampMixin

if TYPE_CHECKING:
    from .post import Post
    from .comment import Comment
    from .post_log import PostLog
    from .servico_log import ServicoLog
    from .projeto_log import ProjetoLog
    from .cliente_log import ClienteLog


class User(Base, TimestampMixin):
    __tablename__ = "users"

    id: Mapped[int] = mapped_column(primary_key=True, index=True)
    name: Mapped[str] = mapped_column(String(255), nullable=False)
    email: Mapped[str] = mapped_column(String(255), unique=True, index=True, nullable=False)
    password_hash: Mapped[str] = mapped_column(String(255), nullable=False)
    role: Mapped[str] = mapped_column(String(50), default="author", nullable=False)
    avatar: Mapped[str | None] = mapped_column(String(500), nullable=True)

    # Relationships
    posts: Mapped[List["Post"]] = relationship("Post", back_populates="author", cascade="all, delete-orphan")
    post_logs: Mapped[List["PostLog"]] = relationship("PostLog", back_populates="user", cascade="all, delete-orphan")
    servico_logs: Mapped[List["ServicoLog"]] = relationship("ServicoLog", back_populates="user", cascade="all, delete-orphan")
    projeto_logs: Mapped[List["ProjetoLog"]] = relationship("ProjetoLog", back_populates="user", cascade="all, delete-orphan")
    cliente_logs: Mapped[List["ClienteLog"]] = relationship("ClienteLog", back_populates="user", cascade="all, delete-orphan")
