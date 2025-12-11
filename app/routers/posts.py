from fastapi import APIRouter, Depends, HTTPException, status
from sqlalchemy.orm import Session
from typing import List

from app.core.database import get_db
from app.schemas import post as schemas
from app.crud import post as crud

router = APIRouter(prefix="/posts", tags=["posts"])


@router.get("/", response_model=List[schemas.PostDetail])
def read_posts(
    skip: int = 0,
    limit: int = 10,
    status: str | None = None,
    category_id: int | None = None,
    db: Session = Depends(get_db)
):
    posts = crud.get_posts(db, skip=skip, limit=limit, status=status, category_id=category_id)
    return posts


@router.get("/{post_id}", response_model=schemas.PostDetail)
def read_post(post_id: int, db: Session = Depends(get_db)):
    db_post = crud.get_post(db, post_id=post_id)
    if db_post is None:
        raise HTTPException(status_code=404, detail="Post not found")
    return db_post


@router.get("/slug/{slug}", response_model=schemas.PostDetail)
def read_post_by_slug(slug: str, db: Session = Depends(get_db)):
    db_post = crud.get_post_by_slug(db, slug=slug)
    if db_post is None:
        raise HTTPException(status_code=404, detail="Post not found")
    return db_post


@router.post("/", response_model=schemas.Post, status_code=status.HTTP_201_CREATED)
def create_post(post: schemas.PostCreate, db: Session = Depends(get_db)):
    # In production, get user_id from authentication token
    user_id = post.author_id
    return crud.create_post(db=db, post=post, user_id=user_id)


@router.put("/{post_id}", response_model=schemas.PostDetail)
def update_post(post_id: int, post: schemas.PostUpdate, db: Session = Depends(get_db)):
    # In production, get user_id from authentication token
    user_id = 1
    db_post = crud.update_post(db=db, post_id=post_id, post=post, user_id=user_id)
    if db_post is None:
        raise HTTPException(status_code=404, detail="Post not found")
    return db_post


@router.delete("/{post_id}", status_code=status.HTTP_204_NO_CONTENT)
def delete_post(post_id: int, db: Session = Depends(get_db)):
    # In production, get user_id from authentication token
    user_id = 1
    success = crud.delete_post(db=db, post_id=post_id, user_id=user_id)
    if not success:
        raise HTTPException(status_code=404, detail="Post not found")
    return None


@router.post("/{post_id}/increment-views", response_model=schemas.Post)
def increment_post_views(post_id: int, db: Session = Depends(get_db)):
    db_post = crud.increment_views(db=db, post_id=post_id)
    if db_post is None:
        raise HTTPException(status_code=404, detail="Post not found")
    return db_post
