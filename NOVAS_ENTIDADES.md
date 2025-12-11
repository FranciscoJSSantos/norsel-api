# Novas Entidades da API - Norsel

Este documento descreve as novas entidades adicionadas à API: **Serviços**, **Projetos** e **Clientes**.

## 📋 Sumário

- [Instalação e Configuração](#instalação-e-configuração)
- [Estrutura das Entidades](#estrutura-das-entidades)
- [Endpoints Disponíveis](#endpoints-disponíveis)
- [Exemplos de Uso](#exemplos-de-uso)
- [Sistema de Logs](#sistema-de-logs)

---

## 🚀 Instalação e Configuração

### 1. Criar as tabelas no banco de dados

```bash
python init_db.py
```

### 2. Popular com dados iniciais (opcional)

```bash
python seed_new_entities.py
```

### 3. Iniciar o servidor

```bash
uvicorn app.main:app --reload
```

A API estará disponível em `http://localhost:8000`

Documentação interativa: `http://localhost:8000/docs`

---

## 📊 Estrutura das Entidades

### Serviço (Servico)

Representa os serviços oferecidos pela empresa.

```json
{
  "id": 1,
  "titulo": "Soluções Fotovoltaicas",
  "descricao": "Projetos de energia solar personalizados...",
  "caracteristicas": [
    "Análise de viabilidade técnica e financeira",
    "Dimensionamento de sistemas on-grid e off-grid"
  ],
  "imagem": "/assets/servicos/solar-panels.jpg",
  "ordem": 1,
  "created_at": "2025-01-15T10:00:00",
  "updated_at": "2025-01-15T10:00:00"
}
```

**Campos:**
- `id` (int): ID único do serviço
- `titulo` (string): Título do serviço
- `descricao` (string): Descrição detalhada
- `caracteristicas` (array): Lista de características do serviço
- `imagem` (string, opcional): URL da imagem
- `ordem` (int): Ordem de exibição (padrão: 0)
- `created_at` (datetime): Data de criação
- `updated_at` (datetime): Data da última atualização

---

### Projeto (Projeto)

Representa os projetos realizados pela empresa (portfolio).

```json
{
  "id": 1,
  "nome": "Arena GM Society",
  "local": "Ametista do Sul - RS",
  "ano": "2024",
  "descricao": "Projeto completo de infraestrutura elétrica...",
  "imagem": "/assets/portfolio/arena-gm-society.jpg",
  "ordem": 1,
  "created_at": "2025-01-15T10:00:00",
  "updated_at": "2025-01-15T10:00:00"
}
```

**Campos:**
- `id` (int): ID único do projeto
- `nome` (string): Nome do projeto
- `local` (string): Localização do projeto
- `ano` (string): Ano de execução
- `descricao` (string): Descrição do projeto
- `imagem` (string): URL da imagem
- `ordem` (int): Ordem de exibição (padrão: 0)
- `created_at` (datetime): Data de criação
- `updated_at` (datetime): Data da última atualização

---

### Cliente (Cliente)

Representa os clientes e parceiros da empresa.

```json
{
  "id": 1,
  "alt": "7inove",
  "src": "/assets/clientes/7inove.png",
  "title": "Parceiro integrador",
  "ordem": 1,
  "created_at": "2025-01-15T10:00:00",
  "updated_at": "2025-01-15T10:00:00"
}
```

**Campos:**
- `id` (int): ID único do cliente
- `alt` (string): Nome único do cliente (usado como identificador)
- `src` (string): URL da logo do cliente
- `title` (string): Descrição/tooltip do cliente
- `ordem` (int): Ordem de exibição (padrão: 0)
- `created_at` (datetime): Data de criação
- `updated_at` (datetime): Data da última atualização

---

## 🔌 Endpoints Disponíveis

### Serviços

| Método | Endpoint | Descrição |
|--------|----------|-----------|
| GET | `/servicos/` | Lista todos os serviços |
| GET | `/servicos/{id}` | Obtém um serviço específico |
| POST | `/servicos/` | Cria um novo serviço |
| PUT | `/servicos/{id}` | Atualiza um serviço |
| DELETE | `/servicos/{id}` | Deleta um serviço |
| POST | `/servicos/reorder` | Reordena os serviços |

### Projetos

| Método | Endpoint | Descrição |
|--------|----------|-----------|
| GET | `/projetos/` | Lista todos os projetos |
| GET | `/projetos/{id}` | Obtém um projeto específico |
| POST | `/projetos/` | Cria um novo projeto |
| PUT | `/projetos/{id}` | Atualiza um projeto |
| DELETE | `/projetos/{id}` | Deleta um projeto |
| POST | `/projetos/reorder` | Reordena os projetos |

### Clientes

| Método | Endpoint | Descrição |
|--------|----------|-----------|
| GET | `/clientes/` | Lista todos os clientes |
| GET | `/clientes/{id}` | Obtém um cliente específico |
| GET | `/clientes/alt/{alt}` | Obtém um cliente por nome (alt) |
| POST | `/clientes/` | Cria um novo cliente |
| PUT | `/clientes/{id}` | Atualiza um cliente |
| DELETE | `/clientes/{id}` | Deleta um cliente |
| POST | `/clientes/reorder` | Reordena os clientes |

---

## 💡 Exemplos de Uso

### 1. Listar todos os serviços

```bash
curl http://localhost:8000/servicos/
```

```javascript
// JavaScript/React
const response = await fetch('http://localhost:8000/servicos/');
const servicos = await response.json();
```

### 2. Criar um novo serviço

```bash
curl -X POST http://localhost:8000/servicos/ \
  -H "Content-Type: application/json" \
  -d '{
    "titulo": "Novo Serviço",
    "descricao": "Descrição do serviço",
    "caracteristicas": ["Característica 1", "Característica 2"],
    "imagem": "/path/to/image.jpg",
    "ordem": 6
  }'
```

```javascript
// JavaScript/React
const response = await fetch('http://localhost:8000/servicos/', {
  method: 'POST',
  headers: { 'Content-Type': 'application/json' },
  body: JSON.stringify({
    titulo: "Novo Serviço",
    descricao: "Descrição do serviço",
    caracteristicas: ["Característica 1", "Característica 2"],
    imagem: "/path/to/image.jpg",
    ordem: 6
  })
});
const servico = await response.json();
```

### 3. Atualizar um serviço

```bash
curl -X PUT http://localhost:8000/servicos/1 \
  -H "Content-Type: application/json" \
  -d '{
    "titulo": "Serviço Atualizado"
  }'
```

```javascript
// JavaScript/React
const response = await fetch('http://localhost:8000/servicos/1', {
  method: 'PUT',
  headers: { 'Content-Type': 'application/json' },
  body: JSON.stringify({
    titulo: "Serviço Atualizado"
  })
});
```

### 4. Deletar um serviço

```bash
curl -X DELETE http://localhost:8000/servicos/1
```

```javascript
// JavaScript/React
await fetch('http://localhost:8000/servicos/1', {
  method: 'DELETE'
});
```

### 5. Reordenar itens

```bash
curl -X POST http://localhost:8000/servicos/reorder \
  -H "Content-Type: application/json" \
  -d '[
    {"id": 1, "ordem": 2},
    {"id": 2, "ordem": 1},
    {"id": 3, "ordem": 3}
  ]'
```

```javascript
// JavaScript/React
const response = await fetch('http://localhost:8000/servicos/reorder', {
  method: 'POST',
  headers: { 'Content-Type': 'application/json' },
  body: JSON.stringify([
    {id: 1, ordem: 2},
    {id: 2, ordem: 1},
    {id: 3, ordem: 3}
  ])
});
```

---

## 📝 Sistema de Logs

Todas as operações de criação, atualização, deleção e reordenação são registradas em tabelas de logs:

- `servico_logs`: Logs de operações em serviços
- `projeto_logs`: Logs de operações em projetos
- `cliente_logs`: Logs de operações em clientes

**Estrutura do Log:**

```json
{
  "id": 1,
  "servico_id": 1,
  "user_id": 1,
  "action": "update",
  "changes": {
    "titulo": {
      "old": "Título Antigo",
      "new": "Título Novo"
    }
  },
  "created_at": "2025-01-15T10:00:00"
}
```

**Ações registradas:**
- `create`: Criação de novo registro
- `update`: Atualização de registro existente
- `delete`: Deleção de registro
- `reorder`: Reordenação de itens

---

## 🔄 Integração com Frontend (norsel-vision)

Para integrar com o frontend React existente, você pode criar um arquivo `api.ts` similar ao `blogApi.ts`:

```typescript
// src/services/api.ts
const API_URL = 'http://localhost:8000';

// Serviços
export const getServicos = async () => {
  const response = await fetch(`${API_URL}/servicos/`);
  return response.json();
};

export const createServico = async (servico: ServicoCreate) => {
  const response = await fetch(`${API_URL}/servicos/`, {
    method: 'POST',
    headers: { 'Content-Type': 'application/json' },
    body: JSON.stringify(servico)
  });
  return response.json();
};

// Projetos
export const getProjetos = async () => {
  const response = await fetch(`${API_URL}/projetos/`);
  return response.json();
};

// Clientes
export const getClientes = async () => {
  const response = await fetch(`${API_URL}/clientes/`);
  return response.json();
};
```

E criar hooks customizados com React Query:

```typescript
// src/hooks/useServicos.ts
import { useQuery, useMutation, useQueryClient } from '@tanstack/react-query';
import * as api from '../services/api';

export const useServicos = () => {
  return useQuery({
    queryKey: ['servicos'],
    queryFn: api.getServicos
  });
};

export const useCreateServico = () => {
  const queryClient = useQueryClient();
  return useMutation({
    mutationFn: api.createServico,
    onSuccess: () => {
      queryClient.invalidateQueries({ queryKey: ['servicos'] });
    }
  });
};
```

---

## ✅ Checklist de Implementação

- [x] Models criados (Servico, Projeto, Cliente)
- [x] Models de logs criados (ServicoLog, ProjetoLog, ClienteLog)
- [x] Schemas Pydantic criados
- [x] CRUD operations implementadas
- [x] Routers com endpoints REST completos
- [x] Sistema de logs para auditoria
- [x] Endpoint de reordenação
- [x] Script de seed com dados iniciais
- [x] Integração com main.py
- [x] Documentação completa

---

## 🎯 Próximos Passos

1. **Autenticação**: Implementar sistema de autenticação JWT para proteger os endpoints de criação/edição/deleção
2. **Upload de Imagens**: Criar endpoint para upload de imagens dos serviços, projetos e clientes
3. **Validações**: Adicionar validações mais rigorosas nos schemas
4. **Paginação**: Implementar paginação para listas grandes
5. **Filtros**: Adicionar filtros por ano (projetos), tipo (serviços), etc.
6. **Cache**: Implementar cache para melhorar performance
7. **Testes**: Criar testes unitários e de integração

---

**Desenvolvido para Norsel - Engenharia Elétrica**
