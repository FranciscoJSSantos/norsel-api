"""
Script para diagnosticar problemas de encoding no banco de dados
"""

import os
import sys

sys.path.append(os.path.dirname(os.path.abspath(__file__)))

from app.core.database import SessionLocal
from app.models import Servico, Projeto, Cliente


def check_encoding_issues():
    """Verifica problemas de encoding em todos os registros"""

    db = SessionLocal()
    issues = []

    print("=" * 60)
    print("🔍 DIAGNÓSTICO DE ENCODING")
    print("=" * 60)

    # Verifica Serviços
    print("\n📝 Verificando Serviços...")
    try:
        servicos = db.query(Servico).all()
        for i, servico in enumerate(servicos):
            try:
                # Tenta acessar e converter campos de texto
                fields = {
                    'titulo': servico.titulo,
                    'descricao': servico.descricao,
                    'imagem': servico.imagem
                }

                for field_name, value in fields.items():
                    if value:
                        try:
                            # Tenta codificar em UTF-8
                            str_value = str(value)
                            str_value.encode('utf-8')
                        except UnicodeEncodeError as e:
                            issue = f"Servico #{i+1} - Campo '{field_name}': {e}"
                            issues.append(issue)
                            print(f"   ⚠️ {issue}")

            except Exception as e:
                issue = f"Servico #{i+1}: {str(e)}"
                issues.append(issue)
                print(f"   ❌ {issue}")

        print(f"   ✅ {len(servicos)} serviços verificados")

    except Exception as e:
        issue = f"ERRO CRÍTICO ao carregar serviços: {str(e)}"
        issues.append(issue)
        print(f"   ❌ {issue}")

    # Verifica Projetos
    print("\n📝 Verificando Projetos...")
    try:
        projetos = db.query(Projeto).all()
        for i, projeto in enumerate(projetos):
            try:
                fields = {
                    'nome': projeto.nome,
                    'descricao': projeto.descricao,
                    'imagem': projeto.imagem,
                    'tecnologias': projeto.tecnologias,
                    'link': projeto.link
                }

                for field_name, value in fields.items():
                    if value:
                        try:
                            str_value = str(value)
                            str_value.encode('utf-8')
                        except UnicodeEncodeError as e:
                            issue = f"Projeto #{i+1} - Campo '{field_name}': {e}"
                            issues.append(issue)
                            print(f"   ⚠️ {issue}")

            except Exception as e:
                issue = f"Projeto #{i+1}: {str(e)}"
                issues.append(issue)
                print(f"   ❌ {issue}")

        print(f"   ✅ {len(projetos)} projetos verificados")

    except Exception as e:
        issue = f"ERRO CRÍTICO ao carregar projetos: {str(e)}"
        issues.append(issue)
        print(f"   ❌ {issue}")

    # Verifica Clientes
    print("\n📝 Verificando Clientes...")
    try:
        clientes = db.query(Cliente).all()
        for i, cliente in enumerate(clientes):
            try:
                fields = {
                    'src': cliente.src,
                    'alt': cliente.alt
                }

                for field_name, value in fields.items():
                    if value:
                        try:
                            str_value = str(value)
                            str_value.encode('utf-8')
                        except UnicodeEncodeError as e:
                            issue = f"Cliente #{i+1} - Campo '{field_name}': {e}"
                            issues.append(issue)
                            print(f"   ⚠️ {issue}")

            except Exception as e:
                issue = f"Cliente #{i+1}: {str(e)}"
                issues.append(issue)
                print(f"   ❌ {issue}")

        print(f"   ✅ {len(clientes)} clientes verificados")

    except Exception as e:
        issue = f"ERRO CRÍTICO ao carregar clientes: {str(e)}"
        issues.append(issue)
        print(f"   ❌ {issue}")

    db.close()

    # Resumo
    print("\n" + "=" * 60)
    print("📊 RESUMO")
    print("=" * 60)

    if issues:
        print(f"⚠️ {len(issues)} problema(s) de encoding encontrado(s):")
        for issue in issues:
            print(f"   • {issue}")
    else:
        print("✅ Nenhum problema de encoding encontrado!")

    print("=" * 60)

    return issues


if __name__ == "__main__":
    check_encoding_issues()
