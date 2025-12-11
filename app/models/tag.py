from sqlalchemy import String
from sqlalchemy.orm import Mapped, mapped_column, relationship
from typing import List, TYPE_CHECKING

from .base import Base

if TYPE_CHECKING:
    from .post import Post, PostTag


class Tag(Base):
    __tablename__ = "tags"

    id: Mapped[int] = mapped_column(primary_key=True, index=True)
    name: Mapped[str] = mapped_column(String(255), nullable=False)
    slug: Mapped[str] = mapped_column(String(255), unique=True, index=True, nullable=False)

    # Relationships
    post_tags: Mapped[List["PostTag"]] = relationship("PostTag", back_populates="tag", cascade="all, delete-orphan")
    posts: Mapped[List["Post"]] = relationship(
        "Post", secondary="post_tags", back_populates="tags", viewonly=True
    )
