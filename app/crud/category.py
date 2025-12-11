from sqlalchemy.orm import Session
from typing import List
from app.models.category import Category
from app.schemas.category import CategoryCreate, CategoryUpdate


def get_category(db: Session, category_id: int) -> Category | None:
    return db.query(Category).filter(Category.id == category_id).first()


def get_category_by_slug(db: Session, slug: str) -> Category | None:
    return db.query(Category).filter(Category.slug == slug).first()


def get_categories(db: Session, skip: int = 0, limit: int = 100) -> List[Category]:
    return db.query(Category).offset(skip).limit(limit).all()


def create_category(db: Session, category: CategoryCreate) -> Category:
    db_category = Category(**category.model_dump())
    db.add(db_category)
    db.commit()
    db.refresh(db_category)
    return db_category


def update_category(db: Session, category_id: int, category: CategoryUpdate) -> Category | None:
    db_category = db.query(Category).filter(Category.id == category_id).first()
    if not db_category:
        return None

    update_data = category.model_dump(exclude_unset=True)
    for key, value in update_data.items():
        setattr(db_category, key, value)

    db.commit()
    db.refresh(db_category)
    return db_category


def delete_category(db: Session, category_id: int) -> bool:
    db_category = db.query(Category).filter(Category.id == category_id).first()
    if not db_category:
        return False

    db.delete(db_category)
    db.commit()
    return True


def get_category_by_name(db: Session, name: str) -> Category | None:
    """Busca uma categoria pelo nome exato."""
    return db.query(Category).filter(Category.name == name).first()


def get_or_create_category_by_name(db: Session, name: str) -> Category:
    """
    Busca uma categoria pelo nome ou cria uma nova se não existir.
    Útil para criação automática de categorias ao criar posts.
    """
    # Buscar categoria existente pelo nome
    db_category = get_category_by_name(db, name)

    if db_category:
        return db_category

    # Criar nova categoria
    # Gera slug único baseado no nome
    base_slug = name.lower()\
        .replace(" ", "-")\
        .replace("_", "-")\
        .replace("ã", "a")\
        .replace("õ", "o")\
        .replace("á", "a")\
        .replace("é", "e")\
        .replace("í", "i")\
        .replace("ó", "o")\
        .replace("ú", "u")\
        .replace("â", "a")\
        .replace("ê", "e")\
        .replace("ô", "o")\
        .replace("ç", "c")

    slug = base_slug

    # Garantir que o slug seja único
    counter = 1
    while db.query(Category).filter(Category.slug == slug).first():
        slug = f"{base_slug}-{counter}"
        counter += 1

    # Criar categoria
    db_category = Category(
        name=name,
        slug=slug,
        description=f"Categoria {name}"
    )
    db.add(db_category)
    db.commit()
    db.refresh(db_category)
    return db_category
