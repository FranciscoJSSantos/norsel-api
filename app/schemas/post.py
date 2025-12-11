from datetime import datetime
from pydantic import BaseModel, ConfigDict, model_validator
from typing import List
from .tag import Tag
from .category import Category
from .user import User


class PostBase(BaseModel):
    title: str
    slug: str
    content: str
    excerpt: str | None = None
    featured_image: str | None = None
    status: str = "draft"
    category_id: int | None = None
    reading_time: int | None = None
    seo_title: str | None = None
    seo_description: str | None = None


class PostCreate(PostBase):
    # Aceita tanto ID quanto nome do autor
    author_id: int | None = None
    author: str | None = None
    # Aceita tanto ID quanto nome da categoria
    category: str | None = None
    tag_ids: List[int] = []

    @model_validator(mode='after')
    def validate_author(self):
        """Garante que pelo menos author ou author_id seja fornecido."""
        if not self.author and not self.author_id:
            raise ValueError("É necessário fornecer 'author' (nome) ou 'author_id'")
        return self


class PostUpdate(BaseModel):
    title: str | None = None
    slug: str | None = None
    content: str | None = None
    excerpt: str | None = None
    featured_image: str | None = None
    status: str | None = None
    # Aceita tanto ID quanto nome da categoria
    category_id: int | None = None
    category: str | None = None
    # Aceita tanto ID quanto nome do autor
    author: str | None = None
    reading_time: int | None = None
    seo_title: str | None = None
    seo_description: str | None = None
    tag_ids: List[int] | None = None


class Post(PostBase):
    id: int
    author_id: int
    views: int
    created_at: datetime
    updated_at: datetime
    published_at: datetime | None

    model_config = ConfigDict(from_attributes=True)


class PostDetail(Post):
    author: User
    category: Category | None = None
    tags: List[Tag] = []

    model_config = ConfigDict(from_attributes=True)


class PostDetailSimplified(BaseModel):
    """Schema simplificado que retorna autor e categoria como strings."""
    id: int
    title: str
    slug: str
    content: str
    excerpt: str | None = None
    featured_image: str | None = None
    status: str
    author: str  # Nome do autor como string
    category: str | None = None  # Nome da categoria como string
    views: int
    reading_time: int | None = None
    seo_title: str | None = None
    seo_description: str | None = None
    created_at: datetime
    updated_at: datetime
    published_at: datetime | None
    tags: List[Tag] = []

    model_config = ConfigDict(from_attributes=True)

    @classmethod
    def from_post_detail(cls, post: "Post") -> "PostDetailSimplified":
        """Converte um Post com relacionamentos para formato simplificado."""
        return cls(
            id=post.id,
            title=post.title,
            slug=post.slug,
            content=post.content,
            excerpt=post.excerpt,
            featured_image=post.featured_image,
            status=post.status,
            author=post.author.name if hasattr(post, 'author') else "",
            category=post.category.name if hasattr(post, 'category') and post.category else None,
            views=post.views,
            reading_time=post.reading_time,
            seo_title=post.seo_title,
            seo_description=post.seo_description,
            created_at=post.created_at,
            updated_at=post.updated_at,
            published_at=post.published_at,
            tags=post.tags if hasattr(post, 'tags') else []
        )
