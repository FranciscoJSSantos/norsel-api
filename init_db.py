from app.core.database import engine
from app.models.base import Base
from app.models import User, Category, Tag, Post, PostTag, Comment, PostLog


def init_db():
    print("Creating database tables...")
    Base.metadata.create_all(bind=engine)
    print("Database tables created successfully!")


if __name__ == "__main__":
    init_db()
