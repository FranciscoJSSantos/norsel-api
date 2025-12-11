# Criação Automática de Autores e Categorias no Blog

## Resumo

A API agora suporta criação automática de autores (users) e categorias quando você cria ou edita um post usando strings ao invés de IDs.

## Como Funciona

### Criando um Post

Você pode passar tanto **IDs** quanto **nomes** para autor e categoria:

```json
{
  "title": "Meu Post",
  "slug": "meu-post",
  "content": "Conteúdo do post...",
  "author": "João Silva",           // ← String - cria/busca automaticamente
  "category": "Energia Solar"       // ← String - cria/busca automaticamente
}
```

Ou usando IDs (modo antigo ainda funciona):

```json
{
  "title": "Meu Post",
  "slug": "meu-post",
  "content": "Conteúdo do post...",
  "author_id": 1,                   // ← ID do autor
  "category_id": 2                  // ← ID da categoria
}
```

### Editando um Post

O mesmo vale para edições:

```json
{
  "author": "Maria Santos",         // ← Muda o autor (cria se não existir)
  "category": "Dicas"               // ← Muda a categoria (cria se não existir)
}
```

## Criação Automática

### Autores

Quando você passa um nome de autor que não existe:

1. **Busca** primeiro se já existe um usuário com esse nome
2. **Cria** um novo usuário se não encontrar, com:
   - `name`: O nome fornecido
   - `email`: Gerado automaticamente como `nome.sobrenome@norselengenharia.com`
   - `password`: Senha padrão `senha123` (deve ser alterada depois)
   - `role`: `author`

**Exemplo:**
```
Autor fornecido: "João Silva"
Email gerado: "joao.silva@norselengenharia.com"
```

### Categorias

Quando você passa um nome de categoria que não existe:

1. **Busca** primeiro se já existe uma categoria com esse nome
2. **Cria** uma nova categoria se não encontrar, com:
   - `name`: O nome fornecido
   - `slug`: Gerado automaticamente do nome (ex: "energia-solar")
   - `description`: Gerado como "Categoria {nome}"

**Exemplo:**
```
Categoria fornecida: "Energia Solar"
Slug gerado: "energia-solar"
Descrição: "Categoria Energia Solar"
```

## Vantagens

✅ **Simplicidade**: Não precisa criar autor/categoria antes de criar o post
✅ **Flexibilidade**: Aceita tanto IDs quanto nomes
✅ **Consistência**: Reutiliza entidades existentes quando o nome já existe
✅ **Retrocompatibilidade**: Código antigo usando IDs continua funcionando

## Validações

- **Autor é obrigatório**: Deve fornecer `author` (string) OU `author_id` (int)
- **Categoria é opcional**: Pode fornecer `category` (string), `category_id` (int), ou nenhum dos dois

## Endpoints Afetados

- `POST /posts/` - Criar post
- `PUT /posts/{id}` - Editar post

## Exemplo Completo

```bash
# Criar post com autor e categoria novos
curl -X POST "http://localhost:8000/posts/" \
  -H "Content-Type: application/json" \
  -d '{
    "title": "Benefícios da Energia Solar",
    "slug": "beneficios-energia-solar",
    "content": "A energia solar traz diversos benefícios...",
    "author": "João Silva",
    "category": "Energia Solar",
    "status": "published"
  }'

# Resultado:
# - Criou usuário "João Silva" com email joao.silva@norselengenharia.com
# - Criou categoria "Energia Solar" com slug energia-solar
# - Criou o post vinculado a esses dois
```

## Notas Importantes

1. **Email único**: Se já existir um email `joao.silva@norselengenharia.com`, será criado `joao.silva1@norselengenharia.com`, depois `joao.silva2@`, etc.

2. **Slug único**: Se já existir uma categoria com slug `energia-solar`, será criado `energia-solar-1`, depois `energia-solar-2`, etc.

3. **Busca case-sensitive**: Os nomes são buscados exatamente como fornecidos. "João Silva" é diferente de "joão silva".

4. **Senha padrão**: Usuários criados automaticamente têm senha `senha123` - lembre-se de alterá-la!

## Arquivos Modificados

### CRUD
- `app/crud/user.py` - Adicionada função `get_or_create_user_by_name()`
- `app/crud/category.py` - Adicionadas funções `get_category_by_name()` e `get_or_create_category_by_name()`
- `app/crud/post.py` - Atualizado para usar as novas funções

### Schemas
- `app/schemas/post.py` - Adicionados campos `author` e `category` (strings) em `PostCreate` e `PostUpdate`
