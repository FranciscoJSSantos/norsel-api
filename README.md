# Blog API

API completa para gerenciamento de blog desenvolvida com FastAPI.

## Recursos

- CRUD completo para Posts, Categorias, Tags, Usuários e Comentários
- Sistema de relacionamentos N:N entre Posts e Tags
- Logs de ações em posts
- Sistema de comentários com moderação
- Contador de visualizações
- Suporte a status de posts (draft, published, archived)

## Estrutura do Banco de Dados

### Tabelas

- **users** - Usuários/Autores do blog
- **categories** - Categorias dos posts
- **tags** - Tags para classificação
- **posts** - Artigos do blog
- **post_tags** - Relacionamento N:N entre posts e tags
- **comments** - Comentários nos posts
- **post_logs** - Histórico de alterações nos posts

## Instalação

### Opção 1: Usando Docker (Recomendado)

A forma mais rápida de executar a aplicação com PostgreSQL:

```bash
# 1. Clone o repositório
git clone <repo-url>
cd norsel-blog-api

# 2. Inicie os containers
docker-compose up -d

# 3. (Opcional) Popule o banco com dados de exemplo
docker-compose exec api python seed_data.py

# comandos extras para limpar
docker-compose down
docker-compose build --no-cache
docker-compose up -d
```

A API estará disponível em: http://localhost:8000

PostgreSQL estará disponível em: localhost:5432

- Usuário: `blog_user`
- Senha: `blog_password`
- Database: `blog_db`

### Opção 2: Instalação Local

1. Clone o repositório
2. Instale as dependências usando uv:

```bash
uv sync
```

3. Copie o arquivo `.env.example` para `.env` e configure as variáveis:

```bash
cp .env.example .env
```

4. Inicialize o banco de dados:

```bash
uv run python init_db.py
```

5. (Opcional) Popule o banco com dados de exemplo:

```bash
uv run python seed_data.py
```

## Executar a aplicação'

### Com Docker

```bash
docker-compose up -d
```

Para ver os logs:

```bash
docker-compose logs -f api
```

Para parar os containers:

```bash
docker-compose down
```

### Localmente (sem Docker)

```bash
uv run uvicorn app.main:app --reload
```

A API estará disponível em: http://localhost:8000

## Documentação

Acesse a documentação interativa da API:

- Swagger UI: http://localhost:8000/docs
- ReDoc: http://localhost:8000/redoc

## Endpoints Principais

### Posts

- `GET /posts/` - Lista posts (com filtros por status e categoria)
- `GET /posts/{post_id}` - Busca post por ID
- `GET /posts/slug/{slug}` - Busca post por slug
- `POST /posts/` - Cria novo post
- `PUT /posts/{post_id}` - Atualiza post
- `DELETE /posts/{post_id}` - Deleta post
- `POST /posts/{post_id}/increment-views` - Incrementa visualizações

### Categorias

- `GET /categories/` - Lista categorias
- `GET /categories/{category_id}` - Busca categoria
- `POST /categories/` - Cria categoria
- `PUT /categories/{category_id}` - Atualiza categoria
- `DELETE /categories/{category_id}` - Deleta categoria

### Tags

- `GET /tags/` - Lista tags
- `GET /tags/{tag_id}` - Busca tag
- `POST /tags/` - Cria tag
- `PUT /tags/{tag_id}` - Atualiza tag
- `DELETE /tags/{tag_id}` - Deleta tag

### Usuários

- `GET /users/` - Lista usuários
- `GET /users/{user_id}` - Busca usuário
- `POST /users/` - Cria usuário
- `PUT /users/{user_id}` - Atualiza usuário
- `DELETE /users/{user_id}` - Deleta usuário

### Comentários

- `GET /comments/` - Lista comentários (com filtro por status)
- `GET /comments/post/{post_id}` - Lista comentários de um post
- `GET /comments/{comment_id}` - Busca comentário
- `POST /comments/` - Cria comentário
- `PUT /comments/{comment_id}` - Atualiza status do comentário
- `DELETE /comments/{comment_id}` - Deleta comentário

## Configuração do Banco de Dados

### Com Docker

O docker-compose já configura automaticamente o PostgreSQL. Nenhuma configuração adicional necessária.

### Sem Docker

Por padrão, a aplicação usa SQLite. Para usar PostgreSQL localmente:

1. Instale o PostgreSQL
2. Crie um banco de dados
3. Atualize a variável `DATABASE_URL` no arquivo `.env`:

```
DATABASE_URL=postgresql://blog_user:blog_password@localhost:5432/blog_db
```

## Funcionalidades Avançadas

### Sistema de Logs

Toda alteração em posts é registrada na tabela `post_logs` com informações sobre:

- Usuário que fez a alteração
- Tipo de ação (create, update, publish, delete)
- Resumo das mudanças em formato JSON

### SEO

Posts incluem campos opcionais para otimização:

- `seo_title` - Título otimizado para SEO
- `seo_description` - Descrição meta
- `slug` - URL amigável

### Sistema de Status

Posts podem ter diferentes status:

- `draft` - Rascunho
- `published` - Publicado
- `archived` - Arquivado

### Comentários com Moderação

Comentários têm status:

- `pending` - Aguardando aprovação
- `approved` - Aprovado
- `spam` - Marcado como spam

## Próximos Passos

- Implementar autenticação JWT
- Adicionar paginação avançada
- Implementar busca full-text
- Adicionar upload de imagens
- Implementar rate limiting
- Adicionar testes automatizados
