from datetime import datetime
from slugify import slugify
from app.core.database import SessionLocal
from app.core.security import get_password_hash
from app.models import User, Category, Tag, Post, PostTag


def seed_database():
    db = SessionLocal()

    try:
        print("Seeding database...")

        # Create admin user
        admin = User(
            name="Admin User",
            email="admin@blog.com",
            password_hash=get_password_hash("admin123"),
            role="admin",
            avatar="https://ui-avatars.com/api/?name=Admin+User"
        )
        db.add(admin)
        db.flush()

        # Create author user
        author = User(
            name="John Doe",
            email="john@blog.com",
            password_hash=get_password_hash("author123"),
            role="author",
            avatar="https://ui-avatars.com/api/?name=John+Doe"
        )
        db.add(author)
        db.flush()

        # Create categories
        categories_data = [
            {"name": "Tecnologia", "slug": "tecnologia", "description": "Artigos sobre tecnologia"},
            {"name": "Programação", "slug": "programacao", "description": "Tutoriais e dicas de programação"},
            {"name": "Web Development", "slug": "web-development", "description": "Desenvolvimento web"},
        ]

        categories = []
        for cat_data in categories_data:
            category = Category(**cat_data)
            db.add(category)
            categories.append(category)
        db.flush()

        # Create tags
        tags_data = [
            {"name": "Python", "slug": "python"},
            {"name": "FastAPI", "slug": "fastapi"},
            {"name": "JavaScript", "slug": "javascript"},
            {"name": "React", "slug": "react"},
            {"name": "Tutorial", "slug": "tutorial"},
        ]

        tags = []
        for tag_data in tags_data:
            tag = Tag(**tag_data)
            db.add(tag)
            tags.append(tag)
        db.flush()

        # Create posts
        posts_data = [
            {
                "title": "Introdução ao FastAPI",
                "slug": "introducao-ao-fastapi",
                "content": "FastAPI é um framework moderno e rápido para construir APIs com Python...",
                "excerpt": "Aprenda os conceitos básicos do FastAPI",
                "status": "published",
                "author_id": author.id,
                "category_id": categories[1].id,
                "published_at": datetime.utcnow(),
                "reading_time": 5,
                "seo_title": "Introdução ao FastAPI - Tutorial Completo",
                "seo_description": "Tutorial completo sobre FastAPI para iniciantes",
            },
            {
                "title": "Como criar uma API REST",
                "slug": "como-criar-uma-api-rest",
                "content": "Neste tutorial vamos aprender a criar uma API REST completa...",
                "excerpt": "Guia prático para criar APIs REST",
                "status": "published",
                "author_id": admin.id,
                "category_id": categories[2].id,
                "published_at": datetime.utcnow(),
                "reading_time": 10,
            },
            {
                "title": "Python para iniciantes",
                "slug": "python-para-iniciantes",
                "content": "Python é uma linguagem de programação versátil e fácil de aprender...",
                "excerpt": "Comece sua jornada em Python",
                "status": "draft",
                "author_id": author.id,
                "category_id": categories[1].id,
                "reading_time": 8,
            },
        ]

        posts = []
        for post_data in posts_data:
            post = Post(**post_data)
            db.add(post)
            posts.append(post)
        db.flush()

        # Add tags to posts
        post_tags_mapping = [
            (posts[0], [tags[0], tags[1], tags[4]]),  # FastAPI post
            (posts[1], [tags[0], tags[1]]),            # API REST post
            (posts[2], [tags[0], tags[4]]),            # Python post
        ]

        for post, post_tags in post_tags_mapping:
            for tag in post_tags:
                post_tag = PostTag(post_id=post.id, tag_id=tag.id)
                db.add(post_tag)

        db.commit()
        print("Database seeded successfully!")
        print(f"Created {len(categories)} categories")
        print(f"Created {len(tags)} tags")
        print(f"Created 2 users")
        print(f"Created {len(posts)} posts")

    except Exception as e:
        print(f"Error seeding database: {e}")
        db.rollback()
    finally:
        db.close()


if __name__ == "__main__":
    seed_database()
