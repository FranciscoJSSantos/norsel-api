# -*- coding: utf-8 -*-
from app.core.database import SessionLocal
from app.models import Servico, Projeto, Cliente


def seed_new_entities():
    db = SessionLocal()

    try:
        print("Seeding new entities (Servicos, Projetos, Clientes)...")

        # Create Servicos
        servicos_data = [
            {
                "titulo": "Soluções Fotovoltaicas",
                "descricao": "Projetos de energia solar personalizados para reduzir custos e promover sustentabilidade.",
                "caracteristicas": [
                    "Análise de viabilidade técnica e financeira",
                    "Dimensionamento de sistemas on-grid e off-grid",
                    "Especificação de equipamentos de alta eficiência",
                    "Suporte completo em todas as etapas do projeto"
                ],
                "imagem": "/assets/servicos/solar-panels.jpg",
                "ordem": 1
            },
            {
                "titulo": "Projetos Elétricos e de Infraestrutura",
                "descricao": "Planejamento e execução de projetos elétricos completos para residências, comércios e indústrias.",
                "caracteristicas": [
                    "Projetos de baixa e média tensão",
                    "Adequação às normas técnicas (NBR 5410, NR10)",
                    "Dimensionamento de quadros elétricos e cabeamento",
                    "Integração com sistemas de automação"
                ],
                "imagem": "/assets/servicos/electrical-panel.jpg",
                "ordem": 2
            },
            {
                "titulo": "Otimização e Segurança",
                "descricao": "Melhoria de eficiência energética e garantia de segurança nas instalações elétricas.",
                "caracteristicas": [
                    "Auditorias energéticas detalhadas",
                    "Identificação de desperdícios e oportunidades de economia",
                    "Implementação de sistemas de proteção contra surtos",
                    "Adequação de instalações à NR10"
                ],
                "imagem": "/assets/servicos/safety-equipment.jpg",
                "ordem": 3
            },
            {
                "titulo": "Soluções Sustentáveis",
                "descricao": "Projetos que aliam tecnologia e sustentabilidade para um futuro mais verde.",
                "caracteristicas": [
                    "Sistemas de energia renovável",
                    "Eficiência energética em edificações",
                    "Integração de tecnologias limpas",
                    "Consultoria em certificações ambientais"
                ],
                "imagem": "/assets/servicos/sustainability.jpg",
                "ordem": 4
            },
            {
                "titulo": "Perícia Técnica e Consultoria",
                "descricao": "Análises técnicas especializadas e consultoria para tomada de decisões estratégicas.",
                "caracteristicas": [
                    "Laudos técnicos para sinistros e irregularidades",
                    "Consultoria em projetos de engenharia elétrica",
                    "Análise de viabilidade de novos empreendimentos",
                    "Suporte a processos judiciais e extrajudiciais"
                ],
                "imagem": "/assets/servicos/consulting.jpg",
                "ordem": 5
            }
        ]

        servicos = []
        for servico_data in servicos_data:
            servico = Servico(**servico_data)
            db.add(servico)
            servicos.append(servico)
        db.flush()

        # Create Projetos
        projetos_data = [
            {
                "nome": "Arena GM Society",
                "local": "Ametista do Sul - RS",
                "ano": "2024",
                "descricao": "Projeto completo de infraestrutura elétrica para arena esportiva, incluindo sistema de iluminação de alta performance e quadro de distribuição.",
                "imagem": "/assets/portfolio/arena-gm-society.jpg",
                "ordem": 1
            },
            {
                "nome": "RT Alevinos",
                "local": "RS",
                "ano": "2023",
                "descricao": "Implementação de sistema elétrico para fazenda de alevinos com foco em eficiência energética e segurança das instalações.",
                "imagem": "/assets/portfolio/rt-alevinos.jpg",
                "ordem": 2
            },
            {
                "nome": "Fábio Especialista Solar",
                "local": "Brasil",
                "ano": "2025",
                "descricao": "Projeto de sistema fotovoltaico residencial de alta eficiência com integração à rede elétrica.",
                "imagem": "/assets/portfolio/fabio-solar.jpg",
                "ordem": 3
            },
            {
                "nome": "Hotel Tropical",
                "local": "Brasil",
                "ano": "2025",
                "descricao": "Modernização completa do sistema elétrico de hotel, incluindo automação e eficiência energética.",
                "imagem": "/assets/portfolio/hotel-tropical.jpg",
                "ordem": 4
            },
            {
                "nome": "Santa Pizza Gourmet",
                "local": "Brasil",
                "ano": "2024",
                "descricao": "Projeto elétrico comercial para restaurante, com sistema de climatização e iluminação especial.",
                "imagem": "/assets/portfolio/santa-pizza.jpg",
                "ordem": 5
            },
            {
                "nome": "Magg's Sanduíches",
                "local": "Brasil",
                "ano": "2024",
                "descricao": "Infraestrutura elétrica para lanchonete, incluindo dimensionamento para equipamentos comerciais.",
                "imagem": "/assets/portfolio/maggs-sanduiches.jpg",
                "ordem": 6
            }
        ]

        projetos = []
        for projeto_data in projetos_data:
            projeto = Projeto(**projeto_data)
            db.add(projeto)
            projetos.append(projeto)
        db.flush()

        # Create Clientes
        clientes_data = [
            {"alt": "7inove", "src": "/assets/clientes/7inove.png", "title": "Parceiro integrador", "ordem": 1},
            {"alt": "Ampery", "src": "/assets/clientes/ampery.png", "title": "Parceiro integrador", "ordem": 2},
            {"alt": "Carlos Lima Eletricidade", "src": "/assets/clientes/carlos-lima.png", "title": "Parceiro de serviços", "ordem": 3},
            {"alt": "Choqueseg", "src": "/assets/clientes/choqueseg.png", "title": "Parceiro de segurança", "ordem": 4},
            {"alt": "Dudde", "src": "/assets/clientes/dudde.png", "title": "Cliente corporativo", "ordem": 5},
            {"alt": "Eco Solar Energy", "src": "/assets/clientes/eco-solar.png", "title": "Parceiro em energia solar", "ordem": 6},
            {"alt": "EP Engenharia", "src": "/assets/clientes/ep-engenharia.png", "title": "Parceiro de engenharia", "ordem": 7},
            {"alt": "EP Elétrica", "src": "/assets/clientes/ep-eletrica.png", "title": "Parceiro elétrico", "ordem": 8},
            {"alt": "Fiel Solar", "src": "/assets/clientes/fiel-solar.png", "title": "Parceiro em energia solar", "ordem": 9},
            {"alt": "Gloria Tech", "src": "/assets/clientes/gloria-tech.png", "title": "Cliente tecnologia", "ordem": 10},
            {"alt": "Home Protect", "src": "/assets/clientes/home-protect.png", "title": "Parceiro proteção", "ordem": 11},
            {"alt": "Inovare", "src": "/assets/clientes/inovare.png", "title": "Cliente inovação", "ordem": 12},
            {"alt": "MEA Solutions", "src": "/assets/clientes/mea-solutions.png", "title": "Parceiro soluções", "ordem": 13},
            {"alt": "New Energy", "src": "/assets/clientes/new-energy.png", "title": "Parceiro energia", "ordem": 14},
            {"alt": "Nordeste", "src": "/assets/clientes/nordeste.png", "title": "Cliente regional", "ordem": 15},
            {"alt": "O Sol Energia", "src": "/assets/clientes/o-sol-energia.png", "title": "Parceiro solar", "ordem": 16},
            {"alt": "Sigma", "src": "/assets/clientes/sigma.png", "title": "Cliente corporativo", "ordem": 17},
            {"alt": "Solar Life", "src": "/assets/clientes/solar-life.png", "title": "Parceiro solar", "ordem": 18},
            {"alt": "Top Sol", "src": "/assets/clientes/top-sol.png", "title": "Parceiro solar", "ordem": 19},
            {"alt": "Voltz", "src": "/assets/clientes/voltz.png", "title": "Parceiro elétrico", "ordem": 20}
        ]

        clientes = []
        for cliente_data in clientes_data:
            cliente = Cliente(**cliente_data)
            db.add(cliente)
            clientes.append(cliente)
        db.flush()

        db.commit()
        print("New entities seeded successfully!")
        print(f"Created {len(servicos)} serviços")
        print(f"Created {len(projetos)} projetos")
        print(f"Created {len(clientes)} clientes")

    except Exception as e:
        print(f"Error seeding new entities: {e}")
        db.rollback()
        raise
    finally:
        db.close()


if __name__ == "__main__":
    seed_new_entities()
