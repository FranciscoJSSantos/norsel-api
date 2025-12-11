# Instalação Rápida - Cloudflare R2

## 🚀 Setup em 5 Minutos

### 1️⃣ Instalar Boto3

```bash
pip install boto3
```

### 2️⃣ Configurar .env

Crie/edite o arquivo `.env` na raiz do projeto:

```env
# Cloudflare R2 Configuration
R2_ACCOUNT_ID=sua_account_id_aqui
R2_ACCESS_KEY_ID=sua_access_key_id_aqui
R2_SECRET_ACCESS_KEY=sua_secret_access_key_aqui
R2_BUCKET_NAME=norsel-imagens
R2_PUBLIC_URL=https://pub-76c51cfa9a7d4dd795a0ac1bdf6dde85.r2.dev
R2_ENDPOINT_URL=https://cefb9df970db08934e2816b85e71fc8d.r2.cloudflarestorage.com
```

**⚠️ IMPORTANTE:** Substitua `R2_ACCESS_KEY_ID` e `R2_SECRET_ACCESS_KEY` pelas suas credenciais reais!

### 3️⃣ Obter Credenciais

1. Acesse https://dash.cloudflare.com
2. Vá para **R2** > **norsel-imagens**
3. **Settings** > **R2 API Tokens**
4. **Create API Token**
5. Copie `Access Key ID` e `Secret Access Key`
6. Cole no `.env`

### 4️⃣ Testar Configuração

```bash
python migrate_images_to_r2.py
```

Deve aparecer:
```
✅ Configuração OK!
```

### 5️⃣ Migrar Imagens (Opcional)

Se você já tem imagens locais em `C:\git\norsel-vision\src\assets`, execute:

```bash
python migrate_images_to_r2.py
```

Responda `s` quando perguntado.

### 6️⃣ Iniciar API

```bash
uvicorn app.main:app --reload
```

### 7️⃣ Testar Upload

Acesse http://localhost:8000/docs e teste o endpoint:

**POST** `/upload/image`
- Faça upload de uma imagem de teste
- Verifique se retorna a URL do R2

---

## ✅ Verificação

Se tudo estiver certo:

1. ✅ API inicia sem erros
2. ✅ Upload funciona no Swagger UI
3. ✅ Imagens aparecem na URL retornada
4. ✅ Frontend consegue fazer upload

---

## 🆘 Problemas?

### Erro: "Credenciais não configuradas"
→ Verifique o arquivo `.env`

### Erro: "Access Denied"
→ Credenciais incorretas, gere novas no Cloudflare

### Imagem não aparece
→ Verifique se o bucket está público

---

## 📖 Documentação Completa

Para detalhes completos, veja: [CLOUDFLARE_R2_SETUP.md](./CLOUDFLARE_R2_SETUP.md)

---

**Pronto!** Agora você pode usar upload de imagens no sistema. 🎉
