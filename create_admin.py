"""
Script para criar usuário admin no banco de dados.
Execute este script uma vez para criar o usuário admin inicial.

Uso:
    python create_admin.py
"""
from app.core.database import SessionLocal
from app.core.security import get_password_hash
from app.models.user import User
from app.crud.user import get_user_by_email_or_name

def create_admin_user():
    db = SessionLocal()
    try:
        # Verificar se admin já existe
        existing_admin = get_user_by_email_or_name(db, "admin")
        if existing_admin:
            print("[AVISO] Usuario admin ja existe no banco de dados!")
            print(f"   Nome: {existing_admin.name}")
            print(f"   Email: {existing_admin.email}")
            print(f"   Role: {existing_admin.role}")
            return

        # Criar novo usuário admin
        admin_user = User(
            name="admin",
            email="admin@norsel.com",
            password_hash=get_password_hash("Bmw9900@!"),
            role="admin"
        )

        db.add(admin_user)
        db.commit()
        db.refresh(admin_user)

        print("[SUCESSO] Usuario admin criado com sucesso!")
        print(f"   ID: {admin_user.id}")
        print(f"   Nome: {admin_user.name}")
        print(f"   Email: {admin_user.email}")
        print(f"   Role: {admin_user.role}")
        print("\n[CREDENCIAIS DE LOGIN]")
        print(f"   Usuario: admin")
        print(f"   Senha: Bmw9900@!")
        print("\nVoce pode fazer login usando 'admin' ou 'admin@norsel.com' como usuario.")

    except Exception as e:
        print(f"[ERRO] Erro ao criar usuario admin: {e}")
        db.rollback()
    finally:
        db.close()

if __name__ == "__main__":
    print("Criando usuario admin...\n")
    create_admin_user()
