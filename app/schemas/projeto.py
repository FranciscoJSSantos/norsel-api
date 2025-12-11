from datetime import datetime
from pydantic import BaseModel, ConfigDict


class ProjetoBase(BaseModel):
    nome: str
    local: str
    ano: str
    descricao: str
    imagem: str
    ordem: int = 0


class ProjetoCreate(ProjetoBase):
    pass


class ProjetoUpdate(BaseModel):
    nome: str | None = None
    local: str | None = None
    ano: str | None = None
    descricao: str | None = None
    imagem: str | None = None
    ordem: int | None = None


class Projeto(ProjetoBase):
    id: int
    created_at: datetime
    updated_at: datetime

    model_config = ConfigDict(from_attributes=True)
