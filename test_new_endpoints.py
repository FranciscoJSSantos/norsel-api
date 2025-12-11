"""
Script de teste para verificar se os novos endpoints estão funcionando corretamente.
Execute após iniciar o servidor: uvicorn app.main:app --reload
"""

import requests
import json

BASE_URL = "http://localhost:8000"


def test_servicos():
    print("\n" + "="*50)
    print("TESTANDO ENDPOINTS DE SERVIÇOS")
    print("="*50)

    # GET - Listar serviços
    print("\n1. GET /servicos/ - Listar todos os serviços")
    response = requests.get(f"{BASE_URL}/servicos/")
    print(f"Status: {response.status_code}")
    if response.status_code == 200:
        servicos = response.json()
        print(f"Total de serviços: {len(servicos)}")
        if servicos:
            print(f"Primeiro serviço: {servicos[0]['titulo']}")

    # POST - Criar novo serviço
    print("\n2. POST /servicos/ - Criar novo serviço")
    novo_servico = {
        "titulo": "Serviço de Teste",
        "descricao": "Descrição de teste",
        "caracteristicas": ["Teste 1", "Teste 2"],
        "imagem": "/test.jpg",
        "ordem": 99
    }
    response = requests.post(f"{BASE_URL}/servicos/", json=novo_servico)
    print(f"Status: {response.status_code}")
    if response.status_code == 201:
        created = response.json()
        print(f"Serviço criado com ID: {created['id']}")

        # PUT - Atualizar serviço
        print("\n3. PUT /servicos/{id} - Atualizar serviço")
        update_data = {"titulo": "Serviço de Teste Atualizado"}
        response = requests.put(f"{BASE_URL}/servicos/{created['id']}", json=update_data)
        print(f"Status: {response.status_code}")
        if response.status_code == 200:
            print(f"Novo título: {response.json()['titulo']}")

        # DELETE - Deletar serviço
        print("\n4. DELETE /servicos/{id} - Deletar serviço")
        response = requests.delete(f"{BASE_URL}/servicos/{created['id']}")
        print(f"Status: {response.status_code}")
        if response.status_code == 204:
            print("Serviço deletado com sucesso!")


def test_projetos():
    print("\n" + "="*50)
    print("TESTANDO ENDPOINTS DE PROJETOS")
    print("="*50)

    # GET - Listar projetos
    print("\n1. GET /projetos/ - Listar todos os projetos")
    response = requests.get(f"{BASE_URL}/projetos/")
    print(f"Status: {response.status_code}")
    if response.status_code == 200:
        projetos = response.json()
        print(f"Total de projetos: {len(projetos)}")
        if projetos:
            print(f"Primeiro projeto: {projetos[0]['nome']}")

    # POST - Criar novo projeto
    print("\n2. POST /projetos/ - Criar novo projeto")
    novo_projeto = {
        "nome": "Projeto de Teste",
        "local": "Local de Teste",
        "ano": "2025",
        "descricao": "Descrição de teste",
        "imagem": "/test.jpg",
        "ordem": 99
    }
    response = requests.post(f"{BASE_URL}/projetos/", json=novo_projeto)
    print(f"Status: {response.status_code}")
    if response.status_code == 201:
        created = response.json()
        print(f"Projeto criado com ID: {created['id']}")

        # DELETE
        response = requests.delete(f"{BASE_URL}/projetos/{created['id']}")
        print(f"\n3. DELETE - Status: {response.status_code}")


def test_clientes():
    print("\n" + "="*50)
    print("TESTANDO ENDPOINTS DE CLIENTES")
    print("="*50)

    # GET - Listar clientes
    print("\n1. GET /clientes/ - Listar todos os clientes")
    response = requests.get(f"{BASE_URL}/clientes/")
    print(f"Status: {response.status_code}")
    if response.status_code == 200:
        clientes = response.json()
        print(f"Total de clientes: {len(clientes)}")
        if clientes:
            print(f"Primeiro cliente: {clientes[0]['alt']}")

    # POST - Criar novo cliente
    print("\n2. POST /clientes/ - Criar novo cliente")
    novo_cliente = {
        "alt": "cliente-teste-12345",
        "src": "/test.png",
        "title": "Cliente de Teste",
        "ordem": 99
    }
    response = requests.post(f"{BASE_URL}/clientes/", json=novo_cliente)
    print(f"Status: {response.status_code}")
    if response.status_code == 201:
        created = response.json()
        print(f"Cliente criado com ID: {created['id']}")

        # GET by ALT
        print("\n3. GET /clientes/alt/{alt} - Buscar por nome")
        response = requests.get(f"{BASE_URL}/clientes/alt/{created['alt']}")
        print(f"Status: {response.status_code}")
        if response.status_code == 200:
            print(f"Cliente encontrado: {response.json()['title']}")

        # DELETE
        response = requests.delete(f"{BASE_URL}/clientes/{created['id']}")
        print(f"\n4. DELETE - Status: {response.status_code}")


def test_health():
    print("\n" + "="*50)
    print("TESTANDO ENDPOINTS GERAIS")
    print("="*50)

    print("\n1. GET / - Root endpoint")
    response = requests.get(f"{BASE_URL}/")
    print(f"Status: {response.status_code}")
    print(f"Resposta: {response.json()}")

    print("\n2. GET /health - Health check")
    response = requests.get(f"{BASE_URL}/health")
    print(f"Status: {response.status_code}")
    print(f"Resposta: {response.json()}")


if __name__ == "__main__":
    print("\n🧪 INICIANDO TESTES DA API")
    print("\nCertifique-se de que o servidor está rodando em http://localhost:8000")
    print("Execute: uvicorn app.main:app --reload")

    input("\nPressione ENTER para continuar...")

    try:
        test_health()
        test_servicos()
        test_projetos()
        test_clientes()

        print("\n" + "="*50)
        print("✅ TODOS OS TESTES CONCLUÍDOS!")
        print("="*50)

    except requests.exceptions.ConnectionError:
        print("\n❌ ERRO: Não foi possível conectar ao servidor.")
        print("Certifique-se de que o servidor está rodando em http://localhost:8000")
    except Exception as e:
        print(f"\n❌ ERRO: {e}")
