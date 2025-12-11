from datetime import datetime
from pydantic import BaseModel, ConfigDict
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
    author_id: int
    tag_ids: List[int] = []


class PostUpdate(BaseModel):
    title: str | None = None
    slug: str | None = None
    content: str | None = None
    excerpt: str | None = None
    featured_image: str | None = None
    status: str | None = None
    category_id: int | None = None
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
