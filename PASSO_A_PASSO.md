# Passo a Passo - Resolver Encoding UTF-8

## Situação Atual

❌ Seu banco `blog.db` tem dados em encoding incorreto (Windows-1252 ou Latin-1)
❌ Isso impede a migração de imagens para o R2

## Solução

Você precisa RECRIAR o banco de dados. Siga os passos abaixo:

---

## PASSO 1: Recriar o Banco

Execute o comando:

```bash
python recreate_db_utf8.py
```

Quando perguntar "Deseja continuar? (s/N):", digite **s** e pressione Enter.

O script vai:
1. Fazer backup do banco antigo (cria `blog_backup_YYYYMMDD_HHMMSS.db`)
2. Deletar o `blog.db` atual
3. Criar novo banco com UTF-8
4. Popular com os dados em UTF-8
5. Verificar que está tudo OK

**Saída esperada:**
```
🎉 BANCO DE DADOS RECRIADO COM SUCESSO!
✅ O banco agora está com encoding UTF-8 correto!
```

---

## PASSO 2: Verificar Encoding

Execute o diagnóstico:

```bash
python diagnose_encoding.py
```

**Saída esperada:**
```
📝 Verificando Serviços...
   ✓ Soluções Fotovoltaicas
   ✓ Projetos Elétricos e de Infraestrutura
   ...
   ✅ 5 serviços verificados

📝 Verificando Projetos...
   ✓ Arena GM Society
   ✓ RT Alevinos
   ...
   ✅ 6 projetos verificados

📝 Verificando Clientes...
   ✓ 7inove
   ✓ Ampery
   ...
   ✅ 20 clientes verificados

📊 RESUMO
✅ Nenhum problema de encoding encontrado!
```

Se ver erros aqui, PARE e avise que algo deu errado.

---

## PASSO 3: Migrar Imagens para R2

Agora sim, execute a migração:

```bash
python migrate_images_to_r2.py
```

Quando perguntar "Deseja continuar? (s/N):", digite **s** e pressione Enter.

**Saída esperada:**
```
🚀 MIGRAÇÃO DE IMAGENS PARA CLOUDFLARE R2
📁 Migrando pasta: servicos
   ⬆️  Uploading: solar-panels.jpg... ✅ OK
   ...

💾 Deseja atualizar o banco de dados agora? (s/N): s

📝 Atualizando Serviços...
   ✅ Soluções Fotovoltaicas
   ...

🎉 MIGRAÇÃO CONCLUÍDA!
```

---

## PASSO 4: Testar a API

Inicie o servidor:

```bash
python -m uvicorn app.main:app --reload
```

Acesse no navegador:
- http://localhost:8000/api/servicos
- http://localhost:8000/api/projetos
- http://localhost:8000/api/clientes

Deve ver os dados com acentuação correta e URLs do R2!

---

## Se Algo Der Errado

### No Passo 1:
- Verifique se não tem o servidor rodando (`uvicorn`)
- Feche qualquer ferramenta que esteja acessando `blog.db`
- Tente novamente

### Restaurar Backup (se necessário):
```bash
# Liste os backups
dir blog_backup_*.db

# Restaure o mais recente
copy blog_backup_YYYYMMDD_HHMMSS.db blog.db
```

---

## Arquivos Importantes

Depois de completar tudo com sucesso:

✅ **Manter:**
- `blog.db` (novo banco com UTF-8)
- `image_url_mapping.json` (mapeamento das URLs)
- Scripts Python (.py)

🗑️ **Pode deletar:**
- `blog_backup_*.db` (depois de confirmar que está tudo OK)
- Arquivos `.md` de documentação (se quiser)

---

## Status Atual

- [ ] PASSO 1: Recriar banco ← **VOCÊ ESTÁ AQUI**
- [ ] PASSO 2: Verificar encoding
- [ ] PASSO 3: Migrar imagens
- [ ] PASSO 4: Testar API

Comece executando: `python recreate_db_utf8.py`
