# Correção de Problemas de Encoding

## Problema Identificado

O erro `'utf-8' codec can't decode byte 0xe3 in position 58: invalid continuation byte` ocorre quando há dados no banco de dados que não estão codificados em UTF-8.

O byte `0xe3` geralmente representa caracteres portugueses como "ã", "ção", etc. em encoding Latin-1 ou Windows-1252.

## Mudanças Realizadas

### 1. Script de Migração (`migrate_images_to_r2.py`)

Adicionado tratamento robusto de erros:
- Método `safe_print()` para lidar com problemas de encoding na impressão
- Try-catch individual para cada registro
- Conversão explícita para string antes de imprimir
- Mensagens de erro detalhadas sem quebrar a execução
- Rollback automático em caso de erro no commit

### 2. Configuração do Banco (`app/core/database.py`)

Adicionado suporte explícito para UTF-8 no SQLite:
- Event listener que configura `PRAGMA encoding = 'UTF-8'` ao conectar
- Melhoria na estrutura do código de configuração

### 3. Script de Diagnóstico (`diagnose_encoding.py`)

Criado script para identificar problemas de encoding:
```bash
python diagnose_encoding.py
```

Este script verifica todos os registros em busca de problemas de encoding e reporta quais campos estão problemáticos.

## Como Resolver

### Opção 1: Executar o Script de Migração

O script agora está mais robusto e deve continuar executando mesmo com problemas de encoding:

```bash
python migrate_images_to_r2.py
```

### Opção 2: Diagnosticar Primeiro

1. Execute o diagnóstico:
```bash
python diagnose_encoding.py
```

2. Se encontrar problemas, você pode:
   - Corrigir manualmente os registros problemáticos no banco
   - Ou deixar o script de migração pular esses registros (ele agora não quebra)

### Opção 3: Recriar o Banco de Dados

Se houver muitos problemas, pode ser mais fácil:

1. Fazer backup do banco atual:
```bash
copy blog.db blog_backup.db
```

2. Deletar o banco:
```bash
del blog.db
```

3. Recriar com encoding correto:
```bash
python init_db.py
```

4. Re-popular com dados em UTF-8:
```bash
python seed_new_entities.py
```

## Verificação

Após executar qualquer solução, verifique se está tudo OK:

1. Execute o diagnóstico:
```bash
python diagnose_encoding.py
```

2. Teste a migração:
```bash
python migrate_images_to_r2.py
```

## Prevenção

Para evitar problemas futuros:

1. Sempre use UTF-8 ao criar arquivos Python
2. Configure seu editor para salvar em UTF-8
3. Use `encoding='utf-8'` ao abrir arquivos
4. A configuração do banco agora força UTF-8 automaticamente

## Notas

- O script de migração agora é mais resiliente e continua mesmo com erros
- Erros são registrados mas não param a execução
- O commit só acontece se não houver erros graves
- Use o script de diagnóstico regularmente para detectar problemas cedo
