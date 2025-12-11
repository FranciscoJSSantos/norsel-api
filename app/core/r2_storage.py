"""
Cloudflare R2 Storage Service
Gerencia upload, download e exclusão de imagens no Cloudflare R2
"""

import boto3
from botocore.client import Config
from botocore.exceptions import ClientError
from typing import BinaryIO, Optional
import uuid
import os
from pathlib import Path

from app.core.config import settings


class R2Storage:
    """Service para gerenciar arquivos no Cloudflare R2"""

    def __init__(self):
        """Inicializa cliente S3 compatível para Cloudflare R2"""
        self.client = boto3.client(
            's3',
            endpoint_url=settings.R2_ENDPOINT_URL,
            aws_access_key_id=settings.R2_ACCESS_KEY_ID,
            aws_secret_access_key=settings.R2_SECRET_ACCESS_KEY,
            config=Config(signature_version='s3v4'),
            region_name='auto'  # R2 usa 'auto' como região
        )
        self.bucket_name = settings.R2_BUCKET_NAME
        self.public_url = settings.R2_PUBLIC_URL

    def upload_file(
        self,
        file_content: BinaryIO,
        folder: str,
        filename: Optional[str] = None,
        content_type: Optional[str] = None
    ) -> str:
        """
        Faz upload de um arquivo para o R2

        Args:
            file_content: Conteúdo do arquivo (bytes)
            folder: Pasta no bucket (ex: 'servicos', 'projetos', 'clientes')
            filename: Nome do arquivo (opcional, gera UUID se não fornecido)
            content_type: MIME type do arquivo

        Returns:
            URL pública do arquivo
        """
        try:
            # Gera nome único se não fornecido
            if not filename:
                ext = self._get_extension_from_content_type(content_type)
                filename = f"{uuid.uuid4()}{ext}"

            # Remove caracteres especiais do filename
            filename = self._sanitize_filename(filename)

            # Caminho completo no bucket
            key = f"{folder}/{filename}"

            # Metadados do upload
            extra_args = {}
            if content_type:
                extra_args['ContentType'] = content_type
                extra_args['CacheControl'] = 'public, max-age=31536000'  # Cache 1 ano

            # Upload
            self.client.upload_fileobj(
                file_content,
                self.bucket_name,
                key,
                ExtraArgs=extra_args
            )

            # Retorna URL pública
            return f"{self.public_url}/{key}"

        except ClientError as e:
            raise Exception(f"Erro ao fazer upload para R2: {str(e)}")

    def delete_file(self, file_url: str) -> bool:
        """
        Remove um arquivo do R2

        Args:
            file_url: URL completa do arquivo

        Returns:
            True se deletado com sucesso
        """
        try:
            # Extrai a chave (path) da URL
            key = file_url.replace(f"{self.public_url}/", "")

            # Deleta o arquivo
            self.client.delete_object(
                Bucket=self.bucket_name,
                Key=key
            )

            return True

        except ClientError as e:
            raise Exception(f"Erro ao deletar arquivo do R2: {str(e)}")

    def upload_from_local_path(
        self,
        local_path: str,
        folder: str,
        filename: Optional[str] = None
    ) -> str:
        """
        Faz upload de um arquivo local para o R2

        Args:
            local_path: Caminho do arquivo local
            folder: Pasta no bucket
            filename: Nome do arquivo (opcional)

        Returns:
            URL pública do arquivo
        """
        try:
            # Lê o arquivo local
            with open(local_path, 'rb') as f:
                # Detecta content type
                content_type = self._get_content_type_from_extension(local_path)

                # Usa o nome do arquivo local se não fornecido
                if not filename:
                    filename = os.path.basename(local_path)

                return self.upload_file(f, folder, filename, content_type)

        except FileNotFoundError:
            raise Exception(f"Arquivo não encontrado: {local_path}")
        except Exception as e:
            raise Exception(f"Erro ao fazer upload de arquivo local: {str(e)}")

    def list_files(self, folder: Optional[str] = None) -> list[dict]:
        """
        Lista arquivos no bucket

        Args:
            folder: Pasta específica (opcional)

        Returns:
            Lista de dicionários com informações dos arquivos
        """
        try:
            params = {'Bucket': self.bucket_name}
            if folder:
                params['Prefix'] = f"{folder}/"

            response = self.client.list_objects_v2(**params)

            files = []
            for obj in response.get('Contents', []):
                files.append({
                    'key': obj['Key'],
                    'url': f"{self.public_url}/{obj['Key']}",
                    'size': obj['Size'],
                    'last_modified': obj['LastModified']
                })

            return files

        except ClientError as e:
            raise Exception(f"Erro ao listar arquivos do R2: {str(e)}")

    def file_exists(self, file_url: str) -> bool:
        """
        Verifica se um arquivo existe no R2

        Args:
            file_url: URL completa do arquivo

        Returns:
            True se o arquivo existe
        """
        try:
            key = file_url.replace(f"{self.public_url}/", "")
            self.client.head_object(Bucket=self.bucket_name, Key=key)
            return True
        except ClientError:
            return False

    @staticmethod
    def _sanitize_filename(filename: str) -> str:
        """Remove caracteres especiais do nome do arquivo"""
        # Mantém apenas letras, números, pontos, hífens e underscores
        import re
        name, ext = os.path.splitext(filename)
        name = re.sub(r'[^a-zA-Z0-9_-]', '_', name)
        return f"{name}{ext}"

    @staticmethod
    def _get_extension_from_content_type(content_type: Optional[str]) -> str:
        """Retorna extensão baseada no content type"""
        mime_to_ext = {
            'image/jpeg': '.jpg',
            'image/jpg': '.jpg',
            'image/png': '.png',
            'image/gif': '.gif',
            'image/webp': '.webp',
            'image/svg+xml': '.svg',
        }
        return mime_to_ext.get(content_type, '.jpg')

    @staticmethod
    def _get_content_type_from_extension(filepath: str) -> str:
        """Retorna content type baseado na extensão do arquivo"""
        ext_to_mime = {
            '.jpg': 'image/jpeg',
            '.jpeg': 'image/jpeg',
            '.png': 'image/png',
            '.gif': 'image/gif',
            '.webp': 'image/webp',
            '.svg': 'image/svg+xml',
        }
        ext = Path(filepath).suffix.lower()
        return ext_to_mime.get(ext, 'application/octet-stream')


# Singleton instance
r2_storage = R2Storage()
