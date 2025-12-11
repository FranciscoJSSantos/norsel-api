from datetime import datetime
from pydantic import BaseModel, EmailStr, ConfigDict


class CommentBase(BaseModel):
    author_name: str
    author_email: EmailStr
    content: str


class CommentCreate(CommentBase):
    post_id: int


class CommentUpdate(BaseModel):
    status: str


class Comment(CommentBase):
    id: int
    post_id: int
    status: str
    created_at: datetime

    model_config = ConfigDict(from_attributes=True)
