"""
Router para upload de imagens
Gerencia upload de imagens para o Cloudflare R2
"""

from fastapi import APIRouter, UploadFile, File, HTTPException, status
from typing import List
import io

from app.core.r2_storage import r2_storage

router = APIRouter(prefix="/upload", tags=["upload"])

# Tipos de arquivo permitidos
ALLOWED_EXTENSIONS = {'.jpg', '.jpeg', '.png', '.gif', '.webp', '.svg'}
ALLOWED_CONTENT_TYPES = {
    'image/jpeg',
    'image/jpg',
    'image/png',
    'image/gif',
    'image/webp',
    'image/svg+xml'
}

# Tamanho máximo: 5MB
MAX_FILE_SIZE = 5 * 1024 * 1024


def validate_image(file: UploadFile) -> None:
    """Valida se o arquivo é uma imagem válida"""

    # Valida content type
    if file.content_type not in ALLOWED_CONTENT_TYPES:
        raise HTTPException(
            status_code=status.HTTP_400_BAD_REQUEST,
            detail=f"Tipo de arquivo não permitido. Use: {', '.join(ALLOWED_CONTENT_TYPES)}"
        )

    # Valida extensão
    import os
    ext = os.path.splitext(file.filename)[1].lower()
    if ext not in ALLOWED_EXTENSIONS:
        raise HTTPException(
            status_code=status.HTTP_400_BAD_REQUEST,
            detail=f"Extensão não permitida. Use: {', '.join(ALLOWED_EXTENSIONS)}"
        )


@router.post("/image", response_model=dict)
async def upload_image(
    file: UploadFile = File(...),
    folder: str = "geral"
):
    """
    Upload de imagem para Cloudflare R2

    Args:
        file: Arquivo de imagem
        folder: Pasta de destino (servicos, projetos, clientes, geral)

    Returns:
        {
            "url": "https://pub-xxx.r2.dev/folder/filename.jpg",
            "filename": "filename.jpg",
            "folder": "servicos",
            "size": 12345
        }
    """
    try:
        # Valida a imagem
        validate_image(file)

        # Lê o conteúdo do arquivo
        contents = await file.read()

        # Valida tamanho
        if len(contents) > MAX_FILE_SIZE:
            raise HTTPException(
                status_code=status.HTTP_400_BAD_REQUEST,
                detail=f"Arquivo muito grande. Máximo: {MAX_FILE_SIZE / 1024 / 1024}MB"
            )

        # Faz upload para R2
        file_io = io.BytesIO(contents)
        url = r2_storage.upload_file(
            file_content=file_io,
            folder=folder,
            filename=file.filename,
            content_type=file.content_type
        )

        return {
            "url": url,
            "filename": file.filename,
            "folder": folder,
            "size": len(contents),
            "message": "Upload realizado com sucesso"
        }

    except HTTPException:
        raise
    except Exception as e:
        raise HTTPException(
            status_code=status.HTTP_500_INTERNAL_SERVER_ERROR,
            detail=f"Erro ao fazer upload: {str(e)}"
        )


@router.post("/images/batch", response_model=dict)
async def upload_multiple_images(
    files: List[UploadFile] = File(...),
    folder: str = "geral"
):
    """
    Upload de múltiplas imagens

    Args:
        files: Lista de arquivos de imagem
        folder: Pasta de destino

    Returns:
        {
            "uploaded": [
                {"url": "...", "filename": "..."},
                ...
            ],
            "failed": [
                {"filename": "...", "error": "..."},
                ...
            ],
            "total": 10,
            "success": 8,
            "failed": 2
        }
    """
    uploaded = []
    failed = []

    for file in files:
        try:
            # Valida a imagem
            validate_image(file)

            # Lê o conteúdo
            contents = await file.read()

            # Valida tamanho
            if len(contents) > MAX_FILE_SIZE:
                failed.append({
                    "filename": file.filename,
                    "error": f"Arquivo muito grande (máx {MAX_FILE_SIZE / 1024 / 1024}MB)"
                })
                continue

            # Upload
            file_io = io.BytesIO(contents)
            url = r2_storage.upload_file(
                file_content=file_io,
                folder=folder,
                filename=file.filename,
                content_type=file.content_type
            )

            uploaded.append({
                "url": url,
                "filename": file.filename,
                "size": len(contents)
            })

        except Exception as e:
            failed.append({
                "filename": file.filename,
                "error": str(e)
            })

    return {
        "uploaded": uploaded,
        "failed": failed,
        "total": len(files),
        "success": len(uploaded),
        "failed_count": len(failed)
    }


@router.delete("/image", response_model=dict)
async def delete_image(url: str):
    """
    Deleta uma imagem do R2

    Args:
        url: URL completa da imagem

    Returns:
        {"message": "Imagem deletada com sucesso"}
    """
    try:
        r2_storage.delete_file(url)
        return {"message": "Imagem deletada com sucesso"}

    except Exception as e:
        raise HTTPException(
            status_code=status.HTTP_500_INTERNAL_SERVER_ERROR,
            detail=f"Erro ao deletar imagem: {str(e)}"
        )


@router.get("/images", response_model=dict)
async def list_images(folder: str = None):
    """
    Lista imagens do R2

    Args:
        folder: Pasta específica (opcional)

    Returns:
        {
            "images": [
                {
                    "key": "servicos/image.jpg",
                    "url": "https://...",
                    "size": 12345,
                    "last_modified": "2024-01-01T00:00:00"
                },
                ...
            ],
            "total": 10
        }
    """
    try:
        images = r2_storage.list_files(folder)
        return {
            "images": images,
            "total": len(images)
        }

    except Exception as e:
        raise HTTPException(
            status_code=status.HTTP_500_INTERNAL_SERVER_ERROR,
            detail=f"Erro ao listar imagens: {str(e)}"
        )


@router.get("/image/exists", response_model=dict)
async def check_image_exists(url: str):
    """
    Verifica se uma imagem existe no R2

    Args:
        url: URL completa da imagem

    Returns:
        {"exists": true/false}
    """
    try:
        exists = r2_storage.file_exists(url)
        return {"exists": exists, "url": url}

    except Exception as e:
        raise HTTPException(
            status_code=status.HTTP_500_INTERNAL_SERVER_ERROR,
            detail=f"Erro ao verificar imagem: {str(e)}"
        )
