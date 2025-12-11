# -*- coding: utf-8 -*-
"""
Script para verificar URLs no banco de dados
"""

import os
import sys

sys.path.append(os.path.dirname(os.path.abspath(__file__)))

from app.core.database import SessionLocal
from app.models import Servico, Projeto, Cliente


def check_urls():
    """Verifica URLs atuais no banco"""

    db = SessionLocal()

    print("=" * 70)
    print("VERIFICANDO URLs NO BANCO DE DADOS")
    print("=" * 70)

    # Verifica Serviços
    print("\nServicos:")
    servicos = db.query(Servico).all()
    for i, servico in enumerate(servicos, 1):
        titulo = str(servico.titulo) if servico.titulo else "N/A"
        imagem = str(servico.imagem) if servico.imagem else "N/A"
        print(f"   {i}. {titulo}")
        print(f"      Imagem: {imagem}")

    # Verifica Projetos
    print("\nProjetos:")
    projetos = db.query(Projeto).all()
    for i, projeto in enumerate(projetos, 1):
        nome = str(projeto.nome) if projeto.nome else "N/A"
        imagem = str(projeto.imagem) if projeto.imagem else "N/A"
        print(f"   {i}. {nome}")
        print(f"      Imagem: {imagem}")

    # Verifica Clientes
    print("\nClientes:")
    clientes = db.query(Cliente).all()
    for i, cliente in enumerate(clientes, 1):
        alt = str(cliente.alt) if cliente.alt else "N/A"
        src = str(cliente.src) if cliente.src else "N/A"
        print(f"   {i}. {alt}")
        print(f"      Src: {src}")

    db.close()

    print("\n" + "=" * 70)


if __name__ == "__main__":
    check_urls()
