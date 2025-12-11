"""
Script para migrar imagens locais do norsel-vision para Cloudflare R2

Este script:
1. Lê todas as imagens das pastas assets do norsel-vision
2. Faz upload para o Cloudflare R2
3. Gera um arquivo JSON com o mapeamento das URLs antigas -> novas
4. Atualiza o banco de dados com as novas URLs
"""

import os
import sys
from pathlib import Path
import json
from sqlalchemy.orm import Session

# Adiciona o diretório app ao path
sys.path.append(os.path.dirname(os.path.abspath(__file__)))

from app.core.database import SessionLocal
from app.core.r2_storage import r2_storage
from app.models import Servico, Projeto, Cliente


# Caminho para o projeto norsel-vision
NORSEL_VISION_PATH = r"C:\git\norsel-vision"
ASSETS_PATH = os.path.join(NORSEL_VISION_PATH, "src", "assets")


class ImageMigrator:
    """Classe para migrar imagens para R2"""

    def __init__(self):
        self.url_mapping = {}
        self.stats = {
            "servicos": 0,
            "portfolio": 0,
            "clientes": 0,
            "total": 0,
            "errors": []
        }

    def migrate_folder(self, folder_name: str, r2_folder: str) -> dict:
        """
        Migra todas as imagens de uma pasta local para R2

        Args:
            folder_name: Nome da pasta em assets (ex: 'servicos')
            r2_folder: Nome da pasta no R2 (ex: 'servicos')

        Returns:
            Dicionário com mapeamento de URLs
        """
        folder_path = os.path.join(ASSETS_PATH, folder_name)

        if not os.path.exists(folder_path):
            print(f"⚠️  Pasta não encontrada: {folder_path}")
            return {}

        print(f"\n📁 Migrando pasta: {folder_name}")
        print(f"   Origem: {folder_path}")
        print(f"   Destino R2: {r2_folder}/")

        mapping = {}
        count = 0

        # Lista todos os arquivos de imagem
        for filename in os.listdir(folder_path):
            filepath = os.path.join(folder_path, filename)

            # Verifica se é arquivo (não pasta)
            if not os.path.isfile(filepath):
                continue

            # Verifica se é imagem
            ext = os.path.splitext(filename)[1].lower()
            if ext not in ['.jpg', '.jpeg', '.png', '.gif', '.webp', '.svg']:
                continue

            try:
                # Faz upload para R2
                print(f"   ⬆️  Uploading: {filename}... ", end="")

                url = r2_storage.upload_from_local_path(
                    local_path=filepath,
                    folder=r2_folder,
                    filename=filename
                )

                # Salva mapeamento
                old_url = f"/assets/{folder_name}/{filename}"
                mapping[old_url] = url

                count += 1
                print(f"✅ OK")
                print(f"      Nova URL: {url}")

            except Exception as e:
                error_msg = f"Erro ao migrar {filename}: {str(e)}"
                print(f"❌ ERRO")
                print(f"      {error_msg}")
                self.stats["errors"].append(error_msg)

        self.stats[r2_folder] = count
        self.stats["total"] += count

        print(f"\n✅ {count} imagens migradas de {folder_name}")

        return mapping

    def migrate_all(self) -> dict:
        """Migra todas as imagens de todas as pastas"""

        print("=" * 60)
        print("🚀 MIGRAÇÃO DE IMAGENS PARA CLOUDFLARE R2")
        print("=" * 60)

        # Migra cada pasta
        folders = [
            ("servicos", "servicos"),
            ("projetos", "projetos"),
            ("clientes", "clientes"),
        ]

        for local_folder, r2_folder in folders:
            folder_mapping = self.migrate_folder(local_folder, r2_folder)
            self.url_mapping.update(folder_mapping)

        # Salva mapeamento em arquivo JSON
        self.save_mapping()

        # Exibe estatísticas
        self.print_stats()

        return self.url_mapping

    def save_mapping(self):
        """Salva mapeamento de URLs em arquivo JSON"""
        mapping_file = "image_url_mapping.json"

        with open(mapping_file, 'w', encoding='utf-8') as f:
            json.dump(self.url_mapping, f, indent=2, ensure_ascii=False)

        print(f"\n💾 Mapeamento salvo em: {mapping_file}")

    def print_stats(self):
        """Exibe estatísticas da migração"""
        print("\n" + "=" * 60)
        print("📊 ESTATÍSTICAS DA MIGRAÇÃO")
        print("=" * 60)
        print(f"Serviços:  {self.stats['servicos']} imagens")
        print(f"Projetos:  {self.stats['projetos']} imagens")
        print(f"Clientes:  {self.stats['clientes']} imagens")
        print(f"{'─' * 40}")
        print(f"TOTAL:     {self.stats['total']} imagens")

        if self.stats["errors"]:
            print(f"\n⚠️  ERROS: {len(self.stats['errors'])}")
            for error in self.stats["errors"]:
                print(f"   • {error}")
        else:
            print(f"\n✅ Nenhum erro!")

        print("=" * 60)

    def safe_print(self, text: str):
        """Imprime texto lidando com possíveis erros de encoding"""
        try:
            print(text)
        except UnicodeEncodeError:
            # Se falhar, tenta com ASCII ignorando caracteres especiais
            print(text.encode('ascii', 'ignore').decode('ascii'))

    def update_database(self, db: Session):
        """Atualiza URLs no banco de dados"""

        print("\n" + "=" * 60)
        print("💾 ATUALIZANDO BANCO DE DADOS")
        print("=" * 60)

        updated = {
            "servicos": 0,
            "projetos": 0,
            "clientes": 0
        }
        errors = []

        # Atualiza Serviços
        print("\n📝 Atualizando Serviços...")
        try:
            servicos = db.query(Servico).all()
            for servico in servicos:
                try:
                    if servico.imagem and servico.imagem in self.url_mapping:
                        old_url = servico.imagem
                        new_url = self.url_mapping[old_url]
                        servico.imagem = new_url
                        updated["servicos"] += 1
                        # Tenta imprimir com safe_print
                        titulo = str(servico.titulo) if servico.titulo else "Sem titulo"
                        self.safe_print(f"   ✅ {titulo}")
                        self.safe_print(f"      {old_url} -> {new_url}")
                except Exception as e:
                    error_msg = f"Erro ao atualizar servico: {str(e)}"
                    errors.append(error_msg)
                    print(f"   ⚠️ {error_msg}")
        except Exception as e:
            error_msg = f"Erro ao processar servicos: {str(e)}"
            errors.append(error_msg)
            print(f"❌ {error_msg}")

        # Atualiza Projetos
        print("\n📝 Atualizando Projetos...")
        try:
            projetos = db.query(Projeto).all()
            for projeto in projetos:
                try:
                    if projeto.imagem and projeto.imagem in self.url_mapping:
                        old_url = projeto.imagem
                        new_url = self.url_mapping[old_url]
                        projeto.imagem = new_url
                        updated["projetos"] += 1
                        nome = str(projeto.nome) if projeto.nome else "Sem nome"
                        self.safe_print(f"   ✅ {nome}")
                        self.safe_print(f"      {old_url} -> {new_url}")
                except Exception as e:
                    error_msg = f"Erro ao atualizar projeto: {str(e)}"
                    errors.append(error_msg)
                    print(f"   ⚠️ {error_msg}")
        except Exception as e:
            error_msg = f"Erro ao processar projetos: {str(e)}"
            errors.append(error_msg)
            print(f"❌ {error_msg}")

        # Atualiza Clientes
        print("\n📝 Atualizando Clientes...")
        try:
            clientes = db.query(Cliente).all()
            for cliente in clientes:
                try:
                    if cliente.src and cliente.src in self.url_mapping:
                        old_url = cliente.src
                        new_url = self.url_mapping[old_url]
                        cliente.src = new_url
                        updated["clientes"] += 1
                        alt = str(cliente.alt) if cliente.alt else "Sem alt"
                        self.safe_print(f"   ✅ {alt}")
                        self.safe_print(f"      {old_url} -> {new_url}")
                except Exception as e:
                    error_msg = f"Erro ao atualizar cliente: {str(e)}"
                    errors.append(error_msg)
                    print(f"   ⚠️ {error_msg}")
        except Exception as e:
            error_msg = f"Erro ao processar clientes: {str(e)}"
            errors.append(error_msg)
            print(f"❌ {error_msg}")

        # Commit das mudanças
        try:
            db.commit()
            print("\n✅ Mudanças commitadas com sucesso!")
        except Exception as e:
            print(f"\n❌ Erro ao commitar mudanças: {e}")
            db.rollback()
            raise

        print("\n" + "=" * 60)
        print("📊 REGISTROS ATUALIZADOS")
        print("=" * 60)
        print(f"Serviços:  {updated['servicos']}")
        print(f"Projetos:  {updated['projetos']}")
        print(f"Clientes:  {updated['clientes']}")
        print(f"{'─' * 40}")
        print(f"TOTAL:     {sum(updated.values())}")

        if errors:
            print(f"\n⚠️ Erros encontrados: {len(errors)}")
            for error in errors:
                print(f"   • {error}")

        print("=" * 60)


def main():
    """Função principal"""

    print("\n🔧 Verificando configuração do R2...")

    from app.core.config import settings

    if not settings.R2_ACCESS_KEY_ID or not settings.R2_SECRET_ACCESS_KEY:
        print("\n❌ ERRO: Credenciais do R2 não configuradas!")
        print("\nConfigure as variáveis no arquivo .env:")
        print("  R2_ACCESS_KEY_ID=...")
        print("  R2_SECRET_ACCESS_KEY=...")
        print("  R2_ACCOUNT_ID=...")
        return

    print("✅ Configuração OK!")

    # Confirma com usuário
    print("\n⚠️  ATENÇÃO:")
    print("   Este script irá:")
    print("   1. Fazer upload de todas as imagens locais para o R2")
    print("   2. Atualizar o banco de dados com as novas URLs")
    print()

    resposta = input("Deseja continuar? (s/N): ")
    if resposta.lower() != 's':
        print("❌ Migração cancelada.")
        return

    # Executa migração
    migrator = ImageMigrator()
    migrator.migrate_all()

    # Atualiza banco de dados
    print("\n📊 Deseja atualizar o banco de dados agora? (s/N): ", end="")
    resposta = input()
    if resposta.lower() == 's':
        db = SessionLocal()
        try:
            migrator.update_database(db)
            print("\n✅ Banco de dados atualizado com sucesso!")
        except Exception as e:
            print(f"\n❌ Erro ao atualizar banco de dados: {e}")
            db.rollback()
        finally:
            db.close()
    else:
        print("\n💡 Você pode atualizar o banco depois executando:")
        print("   python update_db_urls.py")

    print("\n" + "=" * 60)
    print("🎉 MIGRAÇÃO CONCLUÍDA!")
    print("=" * 60)
    print("\n💡 Próximos passos:")
    print("   1. Verifique as imagens no R2")
    print("   2. Teste os endpoints da API")
    print("   3. Atualize o frontend para usar as novas URLs")
    print()


if __name__ == "__main__":
    main()
