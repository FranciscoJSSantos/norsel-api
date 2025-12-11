# -*- coding: utf-8 -*-
"""
Script para recriar o banco de dados com encoding UTF-8 correto

Este script:
1. Faz backup do banco atual
2. Deleta o banco atual
3. Recria todas as tabelas
4. Popula com dados em UTF-8
"""

import os
import sys
import shutil
from datetime import datetime

sys.path.append(os.path.dirname(os.path.abspath(__file__)))

from app.core.database import engine
from app.models.base import Base
from app.models import (
    User, Category, Tag, Post, PostTag, Comment, PostLog,
    Servico, ServicoLog, Projeto, ProjetoLog, Cliente, ClienteLog
)


def backup_database():
    """Faz backup do banco de dados atual"""
    db_path = "blog.db"

    if not os.path.exists(db_path):
        print("⚠️  Banco de dados não encontrado, nada para fazer backup")
        return None

    timestamp = datetime.now().strftime("%Y%m%d_%H%M%S")
    backup_path = f"blog_backup_{timestamp}.db"

    print(f"📦 Fazendo backup do banco atual...")
    print(f"   {db_path} -> {backup_path}")

    try:
        shutil.copy2(db_path, backup_path)
        print(f"✅ Backup criado com sucesso!")
        return backup_path
    except Exception as e:
        print(f"❌ Erro ao criar backup: {e}")
        return None


def delete_database():
    """Deleta o banco de dados atual"""
    db_path = "blog.db"

    if not os.path.exists(db_path):
        print("⚠️  Banco de dados não existe")
        return

    print(f"🗑️  Deletando banco atual...")
    try:
        os.remove(db_path)
        print("✅ Banco deletado com sucesso!")
    except Exception as e:
        print(f"❌ Erro ao deletar banco: {e}")
        raise


def create_tables():
    """Cria todas as tabelas do banco"""
    print("\n📋 Criando tabelas do banco...")
    try:
        Base.metadata.create_all(bind=engine)
        print("✅ Tabelas criadas com sucesso!")
    except Exception as e:
        print(f"❌ Erro ao criar tabelas: {e}")
        raise


def seed_data():
    """Popula o banco com dados iniciais"""
    from seed_new_entities import seed_new_entities

    print("\n🌱 Populando banco com dados iniciais...")
    try:
        seed_new_entities()
        print("✅ Dados inseridos com sucesso!")
    except Exception as e:
        print(f"❌ Erro ao inserir dados: {e}")
        raise


def verify_encoding():
    """Verifica se o encoding está correto"""
    from app.core.database import SessionLocal

    print("\n🔍 Verificando encoding dos dados...")
    db = SessionLocal()

    try:
        # Testa ler alguns registros
        servicos = db.query(Servico).limit(3).all()
        projetos = db.query(Projeto).limit(3).all()
        clientes = db.query(Cliente).limit(3).all()

        # Testa imprimir (se tiver problema de encoding, vai falhar aqui)
        print("   Testando Serviços:")
        for s in servicos:
            print(f"      ✓ {s.titulo}")

        print("   Testando Projetos:")
        for p in projetos:
            print(f"      ✓ {p.nome}")

        print("   Testando Clientes:")
        for c in clientes:
            print(f"      ✓ {c.alt}")

        print("✅ Encoding UTF-8 verificado com sucesso!")

    except Exception as e:
        print(f"❌ Erro ao verificar encoding: {e}")
        raise
    finally:
        db.close()


def main():
    """Função principal"""

    print("=" * 70)
    print("🔄 RECRIAÇÃO DO BANCO DE DADOS COM UTF-8")
    print("=" * 70)

    # Confirma com usuário
    print("\n⚠️  ATENÇÃO:")
    print("   Este script irá:")
    print("   1. Fazer backup do banco atual")
    print("   2. DELETAR o banco atual")
    print("   3. Criar um novo banco com encoding UTF-8")
    print("   4. Popular com dados em UTF-8")
    print()

    resposta = input("Deseja continuar? (s/N): ")
    if resposta.lower() != 's':
        print("❌ Operação cancelada.")
        return

    # Executa os passos
    print("\n" + "=" * 70)

    # 1. Backup
    backup_path = backup_database()

    # 2. Deleta banco atual
    print()
    delete_database()

    # 3. Cria tabelas
    create_tables()

    # 4. Popula dados
    seed_data()

    # 5. Verifica encoding
    verify_encoding()

    # Resumo
    print("\n" + "=" * 70)
    print("🎉 BANCO DE DADOS RECRIADO COM SUCESSO!")
    print("=" * 70)

    if backup_path:
        print(f"\n💾 Backup do banco antigo: {backup_path}")

    print("\n✅ O banco agora está com encoding UTF-8 correto!")
    print("\n💡 Próximos passos:")
    print("   1. Execute: python migrate_images_to_r2.py")
    print("   2. Teste os endpoints da API")
    print("   3. Se tudo estiver OK, você pode deletar o backup")
    print()


if __name__ == "__main__":
    main()
