# -*- coding: utf-8 -*-
"""
Script para corrigir URLs no banco de dados manualmente
Atualiza com as URLs corretas do R2 baseado no mapeamento criado
"""

import os
import sys

sys.path.append(os.path.dirname(os.path.abspath(__file__)))

from app.core.database import SessionLocal
from app.models import Servico, Projeto, Cliente


def fix_urls():
    """Corrige URLs no banco de dados"""

    db = SessionLocal()

    print("=" * 70)
    print("CORRIGINDO URLs NO BANCO DE DADOS")
    print("=" * 70)

    # Mapeamentos manuais baseados no R2
    base_url = "https://pub-76c51cfa9a7d4dd795a0ac1bdf6dde85.r2.dev"

    # Atualiza Serviços
    print("\nAtualizando Servicos...")
    servicos_map = {
        "Soluções Fotovoltaicas": f"{base_url}/servicos/solucoes_fotovoltaicas.png",
        "Projetos Elétricos e de Infraestrutura": f"{base_url}/servicos/projetos_eletricos_insfraestrutura.png",
        "Otimização e Segurança": f"{base_url}/servicos/otimizacao_seguranca.png",
        "Soluções Sustentáveis": f"{base_url}/servicos/solucoes_sustentaveis.png",
        "Perícia Técnica e Consultoria": f"{base_url}/servicos/pericia_tecnica_consultoria.png"
    }

    servicos = db.query(Servico).all()
    for servico in servicos:
        if servico.titulo in servicos_map:
            old_url = servico.imagem
            servico.imagem = servicos_map[servico.titulo]
            print(f"   Atualizado: {servico.titulo}")
            print(f"      De: {old_url}")
            print(f"      Para: {servico.imagem}")

    # Atualiza Projetos
    print("\nAtualizando Projetos...")
    projetos_map = {
        "Arena GM Society": f"{base_url}/projetos/arena_gm_society.png",
        "RT Alevinos": f"{base_url}/projetos/rt_alevinos.png",
        "Fábio Especialista Solar": f"{base_url}/projetos/fabio_especialista_solar.png",
        "Hotel Tropical": f"{base_url}/projetos/hotel_tropical.png",
        "Santa Pizza Gourmet": f"{base_url}/projetos/santa_pizza_gourmet.png",
        "Magg's Sanduíches": f"{base_url}/projetos/maggs_sanduiches.png"
    }

    projetos = db.query(Projeto).all()
    for projeto in projetos:
        if projeto.nome in projetos_map:
            old_url = projeto.imagem
            projeto.imagem = projetos_map[projeto.nome]
            print(f"   Atualizado: {projeto.nome}")
            print(f"      De: {old_url}")
            print(f"      Para: {projeto.imagem}")

    # Atualiza Clientes (já temos o mapeamento exato)
    print("\nAtualizando Clientes...")
    clientes_map = {
        "7inove": f"{base_url}/clientes/7inove.png",
        "Ampery": f"{base_url}/clientes/ampery.png",
        "Carlos Lima Eletricidade": f"{base_url}/clientes/carloslimaeletricidade.png",
        "Choqueseg": f"{base_url}/clientes/Choqueseg.png",
        "Dudde": f"{base_url}/clientes/dudde.png",
        "Eco Solar Energy": f"{base_url}/clientes/Eco_Solar_Energy.png",
        "EP Engenharia": f"{base_url}/clientes/ep_engenharia.png",
        "EP Elétrica": f"{base_url}/clientes/ep_eletrica.png",
        "Fiel Solar": f"{base_url}/clientes/fielsolar.png",
        "Gloria Tech": f"{base_url}/clientes/gloriatech.png",
        "Home Protect": f"{base_url}/clientes/Home_Protect.png",
        "Inovare": f"{base_url}/clientes/inovare.png",
        "MEA Solutions": f"{base_url}/clientes/measolutions.png",
        "New Energy": f"{base_url}/clientes/newenergy.png",
        "Nordeste": f"{base_url}/clientes/nordeste2.png",
        "O Sol Energia": f"{base_url}/clientes/osolenergia.png",
        "Sigma": f"{base_url}/clientes/sigma.png",
        "Solar Life": f"{base_url}/clientes/solarlife.png",
        "Top Sol": f"{base_url}/clientes/topsol.png",
        "Voltz": f"{base_url}/clientes/voltz.png"
    }

    clientes = db.query(Cliente).all()
    for cliente in clientes:
        if cliente.alt in clientes_map:
            old_url = cliente.src
            cliente.src = clientes_map[cliente.alt]
            # Só imprime se mudou
            if old_url != cliente.src:
                print(f"   Atualizado: {cliente.alt}")
                print(f"      De: {old_url}")
                print(f"      Para: {cliente.src}")

    # Commit das mudanças
    try:
        db.commit()
        print("\n" + "=" * 70)
        print("URLS ATUALIZADAS COM SUCESSO!")
        print("=" * 70)
    except Exception as e:
        print(f"\nERRO ao commitar mudancas: {e}")
        db.rollback()
        raise
    finally:
        db.close()


if __name__ == "__main__":
    resposta = input("\nDeseja atualizar as URLs no banco? (s/N): ")
    if resposta.lower() == 's':
        fix_urls()
        print("\nConcluido! Execute 'python check_db_urls.py' para verificar.")
    else:
        print("Operacao cancelada.")
