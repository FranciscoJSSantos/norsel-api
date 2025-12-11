from datetime import datetime
from sqlalchemy.orm import Session, joinedload
from typing import List
from app.models.post import Post, PostTag
from app.models.post_log import PostLog
from app.schemas.post import PostCreate, PostUpdate
from app.crud.user import get_or_create_user_by_name
from app.crud.category import get_or_create_category_by_name


def get_post(db: Session, post_id: int) -> Post | None:
    return db.query(Post).options(
        joinedload(Post.author),
        joinedload(Post.category),
        joinedload(Post.tags)
    ).filter(Post.id == post_id).first()


def get_post_by_slug(db: Session, slug: str) -> Post | None:
    return db.query(Post).options(
        joinedload(Post.author),
        joinedload(Post.category),
        joinedload(Post.tags)
    ).filter(Post.slug == slug).first()


def get_posts(
    db: Session,
    skip: int = 0,
    limit: int = 10,
    status: str | None = None,
    category_id: int | None = None
) -> List[Post]:
    query = db.query(Post).options(
        joinedload(Post.author),
        joinedload(Post.category),
        joinedload(Post.tags)
    )

    if status:
        query = query.filter(Post.status == status)
    if category_id:
        query = query.filter(Post.category_id == category_id)

    return query.order_by(Post.created_at.desc()).offset(skip).limit(limit).all()


def create_post(db: Session, post: PostCreate, user_id: int) -> Post:
    tag_ids = post.tag_ids
    post_data = post.model_dump(exclude={"tag_ids", "author", "category"})

    # Resolver autor: se foi passado como string, buscar/criar
    if post.author:
        author = get_or_create_user_by_name(db, post.author)
        post_data["author_id"] = author.id
    elif not post.author_id:
        # Se não foi passado nem string nem ID, usar o user_id da sessão
        post_data["author_id"] = user_id

    # Resolver categoria: se foi passada como string, buscar/criar
    if post.category:
        category = get_or_create_category_by_name(db, post.category)
        post_data["category_id"] = category.id

    db_post = Post(**post_data)
    db.add(db_post)
    db.flush()

    # Add tags
    for tag_id in tag_ids:
        post_tag = PostTag(post_id=db_post.id, tag_id=tag_id)
        db.add(post_tag)

    # Create log
    log = PostLog(
        post_id=db_post.id,
        user_id=user_id,
        action="create",
        changes={"status": "created"}
    )
    db.add(log)

    db.commit()
    db.refresh(db_post)
    return db_post


def update_post(db: Session, post_id: int, post: PostUpdate, user_id: int) -> Post | None:
    db_post = db.query(Post).filter(Post.id == post_id).first()
    if not db_post:
        return None

    update_data = post.model_dump(exclude_unset=True, exclude={"tag_ids", "author", "category"})
    changes = {}

    # Resolver autor: se foi passado como string, buscar/criar
    if post.author:
        author = get_or_create_user_by_name(db, post.author)
        update_data["author_id"] = author.id

    # Resolver categoria: se foi passada como string, buscar/criar
    if post.category:
        category = get_or_create_category_by_name(db, post.category)
        update_data["category_id"] = category.id

    for key, value in update_data.items():
        if hasattr(db_post, key):
            old_value = getattr(db_post, key)
            if old_value != value:
                changes[key] = {"old": old_value, "new": value}
                setattr(db_post, key, value)

    # Handle status change
    if "status" in update_data and update_data["status"] == "published" and not db_post.published_at:
        db_post.published_at = datetime.utcnow()

    # Update tags if provided
    if post.tag_ids is not None:
        # Remove existing tags
        db.query(PostTag).filter(PostTag.post_id == post_id).delete()
        # Add new tags
        for tag_id in post.tag_ids:
            post_tag = PostTag(post_id=post_id, tag_id=tag_id)
            db.add(post_tag)

    # Create log
    if changes:
        log = PostLog(
            post_id=post_id,
            user_id=user_id,
            action="update",
            changes=changes
        )
        db.add(log)

    db.commit()
    db.refresh(db_post)
    return db_post


def delete_post(db: Session, post_id: int, user_id: int) -> bool:
    db_post = db.query(Post).filter(Post.id == post_id).first()
    if not db_post:
        return False

    db.delete(db_post)
    db.commit()
    return True


def increment_views(db: Session, post_id: int) -> Post | None:
    db_post = db.query(Post).filter(Post.id == post_id).first()
    if db_post:
        db_post.views += 1
        db.commit()
        db.refresh(db_post)
    return db_post
