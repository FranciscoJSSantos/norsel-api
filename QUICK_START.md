# 🚀 Guia Rápido - Norsel API

## Início Rápido em 3 Passos

### 1️⃣ Criar Banco de Dados

```bash
python init_db.py
```

✅ Isso cria todas as tabelas necessárias:
- servicos, servico_logs
- projetos, projeto_logs
- clientes, cliente_logs
- + tabelas existentes (posts, users, etc.)

---

### 2️⃣ Popular com Dados Iniciais (Opcional)

```bash
# Dados do blog (usuários, categorias, posts)
python seed_data.py

# Dados das novas entidades (serviços, projetos, clientes)
python seed_new_entities.py
```

✅ Isso adiciona:
- 5 serviços
- 6 projetos
- 20 clientes
- 2 usuários (admin e autor)
- 3 categorias
- 5 tags
- 3 posts

---

### 3️⃣ Iniciar Servidor

```bash
uvicorn app.main:app --reload
```

✅ Servidor rodando em: `http://localhost:8000`

---

## 📖 Acessar Documentação

Abra no navegador:

```
http://localhost:8000/docs
```

Você verá a documentação interativa (Swagger UI) com todos os endpoints disponíveis.

---

## 🧪 Testar Endpoints

### Opção 1: Usar o Script de Teste

```bash
python test_new_endpoints.py
```

### Opção 2: Testar Manualmente com cURL

```bash
# Listar serviços
curl http://localhost:8000/servicos/

# Listar projetos
curl http://localhost:8000/projetos/

# Listar clientes
curl http://localhost:8000/clientes/

# Criar novo serviço
curl -X POST http://localhost:8000/servicos/ \
  -H "Content-Type: application/json" \
  -d '{
    "titulo": "Novo Serviço",
    "descricao": "Descrição do serviço",
    "caracteristicas": ["Item 1", "Item 2"],
    "ordem": 1
  }'
```

### Opção 3: Usar a Interface Swagger

1. Acesse `http://localhost:8000/docs`
2. Expanda o endpoint desejado
3. Clique em "Try it out"
4. Preencha os dados
5. Clique em "Execute"

---

## 📋 Endpoints Principais

### Serviços
- `GET /servicos/` - Listar todos
- `POST /servicos/` - Criar novo
- `PUT /servicos/{id}` - Atualizar
- `DELETE /servicos/{id}` - Deletar

### Projetos
- `GET /projetos/` - Listar todos
- `POST /projetos/` - Criar novo
- `PUT /projetos/{id}` - Atualizar
- `DELETE /projetos/{id}` - Deletar

### Clientes
- `GET /clientes/` - Listar todos
- `GET /clientes/alt/{nome}` - Buscar por nome
- `POST /clientes/` - Criar novo
- `PUT /clientes/{id}` - Atualizar
- `DELETE /clientes/{id}` - Deletar

---

## 🔧 Configuração do Frontend (React)

### 1. Atualizar URL da API

No frontend (norsel-vision), crie ou atualize o arquivo de configuração:

```typescript
// src/config/api.ts
export const API_URL = 'http://localhost:8000';
```

### 2. Criar Serviço de API

```typescript
// src/services/norselApi.ts
const API_URL = 'http://localhost:8000';

export const servicosApi = {
  getAll: () => fetch(`${API_URL}/servicos/`).then(r => r.json()),
  getById: (id) => fetch(`${API_URL}/servicos/${id}`).then(r => r.json()),
  create: (data) => fetch(`${API_URL}/servicos/`, {
    method: 'POST',
    headers: { 'Content-Type': 'application/json' },
    body: JSON.stringify(data)
  }).then(r => r.json()),
  update: (id, data) => fetch(`${API_URL}/servicos/${id}`, {
    method: 'PUT',
    headers: { 'Content-Type': 'application/json' },
    body: JSON.stringify(data)
  }).then(r => r.json()),
  delete: (id) => fetch(`${API_URL}/servicos/${id}`, { method: 'DELETE' }),
};

// Mesma estrutura para projetosApi e clientesApi
```

### 3. Usar React Query (Recomendado)

```typescript
// src/hooks/useServicos.ts
import { useQuery, useMutation, useQueryClient } from '@tanstack/react-query';
import { servicosApi } from '../services/norselApi';

export const useServicos = () => {
  return useQuery({
    queryKey: ['servicos'],
    queryFn: servicosApi.getAll
  });
};

export const useCreateServico = () => {
  const queryClient = useQueryClient();
  return useMutation({
    mutationFn: servicosApi.create,
    onSuccess: () => {
      queryClient.invalidateQueries({ queryKey: ['servicos'] });
    }
  });
};
```

### 4. Atualizar Componente

```typescript
// src/pages/Servicos.tsx
import { useServicos, useCreateServico } from '../hooks/useServicos';

function Servicos() {
  const { data: servicos, isLoading } = useServicos();
  const createMutation = useCreateServico();

  const handleCreate = (data) => {
    createMutation.mutate(data);
  };

  if (isLoading) return <div>Carregando...</div>;

  return (
    <div>
      {servicos?.map(servico => (
        <div key={servico.id}>{servico.titulo}</div>
      ))}
    </div>
  );
}
```

---

## 🐛 Solução de Problemas

### Erro: "ModuleNotFoundError"
```bash
# Instale as dependências
pip install fastapi uvicorn sqlalchemy pydantic python-multipart
```

### Erro: "CORS policy"
O CORS já está configurado para aceitar todas as origens. Se ainda tiver problema, verifique se o servidor está rodando.

### Erro: "Table already exists"
Se as tabelas já existem e você quer recriá-las:
```bash
# Deletar o arquivo do banco
rm blog.db

# Recriar as tabelas
python init_db.py
```

### Servidor não inicia
Verifique se a porta 8000 não está em uso:
```bash
# Windows
netstat -ano | findstr :8000

# Linux/Mac
lsof -i :8000
```

---

## 📚 Mais Informações

- **Documentação Completa**: Veja `NOVAS_ENTIDADES.md`
- **Detalhes de Implementação**: Veja `README_IMPLEMENTACAO.md`
- **Documentação Interativa**: `http://localhost:8000/docs`
- **Redoc**: `http://localhost:8000/redoc`

---

## ✅ Checklist de Verificação

- [ ] Banco de dados criado (`python init_db.py`)
- [ ] Dados iniciais populados (`python seed_new_entities.py`)
- [ ] Servidor rodando (`uvicorn app.main:app --reload`)
- [ ] Endpoints testados (via Swagger ou script de teste)
- [ ] Frontend atualizado (se aplicável)

---

**Pronto! Sua API está funcionando! 🎉**

Para dúvidas ou problemas, consulte a documentação completa ou abra uma issue.
