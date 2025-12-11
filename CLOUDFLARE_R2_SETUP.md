# Cloudflare R2 - Guia Completo de Configuração e Uso

## 📋 Índice

1. [Visão Geral](#visão-geral)
2. [Configuração Inicial](#configuração-inicial)
3. [Endpoints da API](#endpoints-da-api)
4. [Migração de Imagens Existentes](#migração-de-imagens-existentes)
5. [Uso no Frontend](#uso-no-frontend)
6. [Troubleshooting](#troubleshooting)

---

## 🎯 Visão Geral

O Cloudflare R2 é um serviço de armazenamento de objetos compatível com S3, sem taxas de saída de dados. Este projeto está configurado para usar o R2 para armazenar todas as imagens do sistema (serviços, projetos, clientes).

### Características

- **Armazenamento distribuído**: Imagens armazenadas globalmente na edge do Cloudflare
- **Alta performance**: CDN integrado para entrega rápida
- **Sem custos de saída**: Não há cobrança por bandwidth
- **S3 Compatible**: Usa a API padrão S3 (boto3)
- **Validação de segurança**: Tipos de arquivo, tamanho máximo, sanitização de nomes

---

## ⚙️ Configuração Inicial

### 1. Instalar Dependências

```bash
pip install boto3
```

Ou adicione ao `requirements.txt`:
```
boto3==1.34.0
```

### 2. Configurar Variáveis de Ambiente

Crie um arquivo `.env` na raiz do projeto com as credenciais do R2:

```env
# Cloudflare R2 Configuration
R2_ACCOUNT_ID=sua_account_id_aqui
R2_ACCESS_KEY_ID=sua_access_key_id_aqui
R2_SECRET_ACCESS_KEY=sua_secret_access_key_aqui
R2_BUCKET_NAME=norsel-imagens
R2_PUBLIC_URL=https://pub-76c51cfa9a7d4dd795a0ac1bdf6dde85.r2.dev
R2_ENDPOINT_URL=https://cefb9df970db08934e2816b85e71fc8d.r2.cloudflarestorage.com
```

### 3. Obter Credenciais do Cloudflare

1. Acesse o [Cloudflare Dashboard](https://dash.cloudflare.com)
2. Vá para **R2** no menu lateral
3. Clique no bucket `norsel-imagens`
4. Vá para **Settings** > **R2 API Tokens**
5. Clique em **Create API Token**
6. Copie `Access Key ID` e `Secret Access Key`

### 4. Verificar Configuração

Execute o script de migração no modo teste:

```bash
python migrate_images_to_r2.py
```

Se as credenciais estiverem corretas, você verá:
```
✅ Configuração OK!
```

---

## 🚀 Endpoints da API

### Upload de Imagem

**POST** `/upload/image`

Faz upload de uma imagem para o R2.

**Parâmetros:**
- `file`: Arquivo de imagem (multipart/form-data)
- `folder`: Pasta de destino (query parameter)
  - `servicos` - Imagens de serviços
  - `projetos` - Imagens de projetos
  - `clientes` - Logos de clientes
  - `geral` - Outras imagens

**Validações:**
- Tipos permitidos: JPG, PNG, GIF, WEBP, SVG
- Tamanho máximo: 5MB
- Nome do arquivo sanitizado automaticamente

**Resposta:**
```json
{
  "url": "https://pub-xxx.r2.dev/servicos/imagem.jpg",
  "filename": "imagem.jpg",
  "folder": "servicos",
  "size": 123456,
  "message": "Upload realizado com sucesso"
}
```

**Exemplo cURL:**
```bash
curl -X POST "http://localhost:8000/upload/image?folder=servicos" \
  -F "file=@/path/to/image.jpg"
```

---

### Upload em Lote

**POST** `/upload/images/batch`

Upload de múltiplas imagens de uma vez.

**Parâmetros:**
- `files`: Lista de arquivos (multipart/form-data)
- `folder`: Pasta de destino (query parameter)

**Resposta:**
```json
{
  "uploaded": [
    {
      "url": "https://pub-xxx.r2.dev/servicos/img1.jpg",
      "filename": "img1.jpg",
      "size": 123456
    }
  ],
  "failed": [
    {
      "filename": "img2.jpg",
      "error": "Arquivo muito grande"
    }
  ],
  "total": 2,
  "success": 1,
  "failed_count": 1
}
```

---

### Listar Imagens

**GET** `/upload/images`

Lista todas as imagens armazenadas no R2.

**Parâmetros:**
- `folder` (opcional): Filtrar por pasta

**Resposta:**
```json
{
  "images": [
    {
      "key": "servicos/imagem.jpg",
      "url": "https://pub-xxx.r2.dev/servicos/imagem.jpg",
      "size": 123456,
      "last_modified": "2024-01-01T00:00:00"
    }
  ],
  "total": 1
}
```

---

### Deletar Imagem

**DELETE** `/upload/image`

Remove uma imagem do R2.

**Parâmetros:**
- `url`: URL completa da imagem (query parameter)

**Resposta:**
```json
{
  "message": "Imagem deletada com sucesso"
}
```

---

### Verificar Existência

**GET** `/upload/image/exists`

Verifica se uma imagem existe no R2.

**Parâmetros:**
- `url`: URL completa da imagem (query parameter)

**Resposta:**
```json
{
  "exists": true,
  "url": "https://pub-xxx.r2.dev/servicos/imagem.jpg"
}
```

---

## 📦 Migração de Imagens Existentes

O script `migrate_images_to_r2.py` migra todas as imagens locais para o R2.

### Executar Migração

```bash
python migrate_images_to_r2.py
```

### O que o script faz:

1. **Scannea pastas locais**:
   - `C:\git\norsel-vision\src\assets\servicos`
   - `C:\git\norsel-vision\src\assets\portfolio`
   - `C:\git\norsel-vision\src\assets\clientes`

2. **Faz upload para R2**:
   - Mantém o nome do arquivo original
   - Organiza em pastas: `servicos/`, `projetos/`, `clientes/`
   - Mostra progresso em tempo real

3. **Gera mapeamento**:
   - Cria arquivo `image_url_mapping.json`
   - Mapeia URLs antigas → URLs do R2
   - Exemplo:
     ```json
     {
       "/assets/servicos/solar.png": "https://pub-xxx.r2.dev/servicos/solar.png"
     }
     ```

4. **Atualiza banco de dados** (opcional):
   - Atualiza URLs em `Servico.imagem`
   - Atualiza URLs em `Projeto.imagem`
   - Atualiza URLs em `Cliente.src`

### Saída do Script

```
==============================================================
🚀 MIGRAÇÃO DE IMAGENS PARA CLOUDFLARE R2
==============================================================

📁 Migrando pasta: servicos
   Origem: C:\git\norsel-vision\src\assets\servicos
   Destino R2: servicos/
   ⬆️  Uploading: solar.png... ✅ OK
      Nova URL: https://pub-xxx.r2.dev/servicos/solar.png
   ⬆️  Uploading: eletrica.png... ✅ OK
      Nova URL: https://pub-xxx.r2.dev/servicos/eletrica.png

✅ 2 imagens migradas de servicos

💾 Mapeamento salvo em: image_url_mapping.json

==============================================================
📊 ESTATÍSTICAS DA MIGRAÇÃO
==============================================================
Serviços:  2 imagens
Projetos:  5 imagens
Clientes:  8 imagens
────────────────────────────────────────
TOTAL:     15 imagens
✅ Nenhum erro!
==============================================================
```

---

## 💻 Uso no Frontend

### Componente ImageUpload

O componente `ImageUpload` facilita o upload de imagens nos formulários.

**Uso básico:**

```tsx
import ImageUpload from "@/components/ImageUpload";

function MeuFormulario() {
  const [imagemUrl, setImagemUrl] = useState("");

  return (
    <ImageUpload
      currentImage={imagemUrl}
      onImageChange={(url) => setImagemUrl(url)}
      folder="servicos"
      label="Imagem do Serviço"
    />
  );
}
```

**Props:**
- `currentImage`: URL da imagem atual (opcional)
- `onImageChange`: Callback com a nova URL após upload
- `folder`: Pasta de destino (`servicos`, `projetos`, `clientes`, `geral`)
- `label`: Label do campo (padrão: "Imagem")
- `disabled`: Desabilitar upload (padrão: false)

**Funcionalidades:**
- Preview da imagem atual
- Validação automática de tipo e tamanho
- Loading state durante upload
- Mensagens de erro amigáveis
- Botão para remover imagem
- Drag & drop (futuro)

### API Client

Use o `uploadApi` para operações programáticas:

```typescript
import { uploadApi } from "@/services/uploadApi";

// Upload de uma imagem
const file = event.target.files[0];
const result = await uploadApi.uploadImage(file, 'servicos');
console.log(result.url); // URL da imagem no R2

// Upload em lote
const files = Array.from(event.target.files);
const result = await uploadApi.uploadMultipleImages(files, 'projetos');

// Listar imagens
const { images } = await uploadApi.listImages('servicos');

// Deletar imagem
await uploadApi.deleteImage(imageUrl);
```

### Integração nos Componentes

Os componentes já estão integrados:

- ✅ **Servicos.tsx** - Upload de imagens de serviços
- ✅ **Portfolio.tsx** - Upload de imagens de projetos
- ✅ **Clientes.tsx** - Upload de logos de clientes

Ao criar/editar um item, o componente `ImageUpload` aparece automaticamente no formulário.

---

## 🔧 Troubleshooting

### Erro: "Credenciais do R2 não configuradas"

**Causa:** Variáveis de ambiente não configuradas.

**Solução:**
1. Verifique se o arquivo `.env` existe
2. Confirme que as variáveis estão corretas
3. Reinicie o servidor FastAPI

---

### Erro: "Tipo de arquivo não permitido"

**Causa:** Tentativa de upload de arquivo não-imagem.

**Solução:**
- Use apenas: JPG, PNG, GIF, WEBP, SVG
- Verifique a extensão do arquivo

---

### Erro: "Arquivo muito grande"

**Causa:** Imagem excede 5MB.

**Solução:**
- Comprima a imagem antes do upload
- Use ferramentas como TinyPNG, ImageOptim
- Considere converter para WEBP (melhor compressão)

---

### Imagem não aparece no frontend

**Causa:** CORS ou URL incorreta.

**Solução:**
1. Verifique a URL no R2:
   ```bash
   curl https://pub-xxx.r2.dev/servicos/imagem.jpg
   ```

2. Confirme configuração CORS no bucket:
   - Acesse R2 > Bucket > Settings > CORS
   - Adicione:
     ```json
     [
       {
         "AllowedOrigins": ["*"],
         "AllowedMethods": ["GET", "HEAD"],
         "AllowedHeaders": ["*"],
         "MaxAgeSeconds": 3600
       }
     ]
     ```

---

### Erro durante migração

**Causa:** Arquivo local não encontrado ou permissão negada.

**Solução:**
1. Verifique caminho no script:
   ```python
   NORSEL_VISION_PATH = r"C:\git\norsel-vision"
   ```

2. Confirme que as pastas existem:
   ```
   C:\git\norsel-vision\src\assets\servicos
   C:\git\norsel-vision\src\assets\portfolio
   C:\git\norsel-vision\src\assets\clientes
   ```

3. Verifique permissões de leitura dos arquivos

---

## 📚 Referências

- [Cloudflare R2 Docs](https://developers.cloudflare.com/r2/)
- [Boto3 Documentation](https://boto3.amazonaws.com/v1/documentation/api/latest/index.html)
- [S3 API Reference](https://docs.aws.amazon.com/AmazonS3/latest/API/Welcome.html)

---

## ✅ Checklist de Deploy

Antes de colocar em produção:

- [ ] Credenciais R2 configuradas no `.env`
- [ ] Boto3 instalado (`pip install boto3`)
- [ ] Migração de imagens concluída
- [ ] Banco de dados atualizado com URLs do R2
- [ ] CORS configurado no bucket R2
- [ ] Bucket público habilitado
- [ ] Frontend testado com uploads
- [ ] Testes de validação (tipo, tamanho) verificados
- [ ] Backups das imagens locais criados

---

**Última atualização:** 2024-01-01
**Versão da documentação:** 1.0.0
