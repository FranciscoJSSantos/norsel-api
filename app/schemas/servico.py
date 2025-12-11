from datetime import datetime
from pydantic import BaseModel, ConfigDict
from typing import List


class ServicoBase(BaseModel):
    titulo: str
    descricao: str
    caracteristicas: List[str]
    imagem: str | None = None
    ordem: int = 0


class ServicoCreate(ServicoBase):
    pass


class ServicoUpdate(BaseModel):
    titulo: str | None = None
    descricao: str | None = None
    caracteristicas: List[str] | None = None
    imagem: str | None = None
    ordem: int | None = None


class Servico(ServicoBase):
    id: int
    created_at: datetime
    updated_at: datetime

    model_config = ConfigDict(from_attributes=True)
