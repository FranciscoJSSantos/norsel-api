from sqlalchemy.orm import Session
from typing import List
from app.models.user import User
from app.schemas.user import UserCreate, UserUpdate
from app.core.security import get_password_hash


def get_user(db: Session, user_id: int) -> User | None:
    return db.query(User).filter(User.id == user_id).first()


def get_user_by_email(db: Session, email: str) -> User | None:
    return db.query(User).filter(User.email == email).first()


def get_user_by_email_or_name(db: Session, identifier: str) -> User | None:
    """
    Busca usuário por email OU nome.
    Útil para login com flexibilidade.
    """
    return db.query(User).filter(
        (User.email == identifier) | (User.name == identifier)
    ).first()


def get_users(db: Session, skip: int = 0, limit: int = 100) -> List[User]:
    return db.query(User).offset(skip).limit(limit).all()


def create_user(db: Session, user: UserCreate) -> User:
    hashed_password = get_password_hash(user.password)
    user_data = user.model_dump(exclude={"password"})
    db_user = User(**user_data, password_hash=hashed_password)
    db.add(db_user)
    db.commit()
    db.refresh(db_user)
    return db_user


def update_user(db: Session, user_id: int, user: UserUpdate) -> User | None:
    db_user = db.query(User).filter(User.id == user_id).first()
    if not db_user:
        return None

    update_data = user.model_dump(exclude_unset=True, exclude={"password"})
    for key, value in update_data.items():
        setattr(db_user, key, value)

    if user.password:
        db_user.password_hash = get_password_hash(user.password)

    db.commit()
    db.refresh(db_user)
    return db_user


def delete_user(db: Session, user_id: int) -> bool:
    db_user = db.query(User).filter(User.id == user_id).first()
    if not db_user:
        return False

    db.delete(db_user)
    db.commit()
    return True


def get_or_create_user_by_name(db: Session, name: str) -> User:
    """
    Busca um usuário pelo nome ou cria um novo se não existir.
    Útil para criação automática de autores ao criar posts.
    """
    # Buscar usuário existente pelo nome
    db_user = db.query(User).filter(User.name == name).first()

    if db_user:
        return db_user

    # Criar novo usuário
    # Gera email único baseado no nome
    email_slug = name.lower().replace(" ", ".").replace("_", ".")
    base_email = f"{email_slug}@norselengenharia.com"
    email = base_email

    # Garantir que o email seja único
    counter = 1
    while db.query(User).filter(User.email == email).first():
        email = f"{email_slug}{counter}@norselengenharia.com"
        counter += 1

    # Criar usuário com senha padrão
    db_user = User(
        name=name,
        email=email,
        password_hash=get_password_hash("senha123"),  # Senha padrão
        role="author"
    )
    db.add(db_user)
    db.commit()
    db.refresh(db_user)
    return db_user
