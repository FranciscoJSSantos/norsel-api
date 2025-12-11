# Guia para Recriar o Banco de Dados com UTF-8

## Problema

O banco SQLite atual foi criado/populado com encoding incorreto (provavelmente Windows-1252), causando erros ao ler dados com acentuação portuguesa.

## Solução: Recriar o Banco

Execute o script automatizado que faz tudo:

```bash
python recreate_db_utf8.py
```

### O que o script faz:

1. ✅ **Backup automático** - Cria `blog_backup_YYYYMMDD_HHMMSS.db`
2. ✅ **Deleta banco atual** - Remove `blog.db`
3. ✅ **Cria novas tabelas** - Com configuração UTF-8 forçada
4. ✅ **Popula dados** - Insere dados em UTF-8
5. ✅ **Verifica encoding** - Testa leitura dos dados

## Após Recriar

### 1. Teste o banco

```bash
python diagnose_encoding.py
```

Deve retornar:
```
✅ Nenhum problema de encoding encontrado!
```

### 2. Execute a migração de imagens

```bash
python migrate_images_to_r2.py
```

Agora deve funcionar sem erros de encoding!

### 3. Teste a API

```bash
python -m uvicorn app.main:app --reload
```

Acesse:
- http://localhost:8000/api/servicos
- http://localhost:8000/api/projetos
- http://localhost:8000/api/clientes

## Mudanças Realizadas

### 1. Configuração do Banco (`app/core/database.py`)
- Adicionado event listener que força UTF-8 no SQLite
- `PRAGMA encoding = 'UTF-8'` aplicado automaticamente

### 2. Scripts com Encoding Explícito
Todos os scripts agora declaram `# -*- coding: utf-8 -*-`:
- `init_db.py`
- `seed_new_entities.py`
- `recreate_db_utf8.py`
- `migrate_images_to_r2.py`

### 3. Script de Migração Robusto
- Tratamento individual de erros por registro
- Método `safe_print()` para problemas de console
- Não quebra mais no primeiro erro

## Se Algo Der Errado

O backup está em `blog_backup_YYYYMMDD_HHMMSS.db`

Para restaurar:
```bash
copy blog_backup_YYYYMMDD_HHMMSS.db blog.db
```

## Prevenção Futura

1. Sempre use `# -*- coding: utf-8 -*-` no topo dos arquivos Python
2. Configure seu editor para salvar em UTF-8
3. A configuração do banco agora força UTF-8 automaticamente
4. Execute `diagnose_encoding.py` regularmente para detectar problemas

## Estrutura de Dados

Depois da recriação, você terá:

### Serviços (5 registros)
- Soluções Fotovoltaicas
- Projetos Elétricos e de Infraestrutura
- Otimização e Segurança
- Soluções Sustentáveis
- Perícia Técnica e Consultoria

### Projetos (6 registros)
- Arena GM Society
- RT Alevinos
- Fábio Especialista Solar
- Hotel Tropical
- Santa Pizza Gourmet
- Magg's Sanduíches

### Clientes (20 registros)
- Logos de parceiros e clientes

Todos com acentuação portuguesa correta em UTF-8!
