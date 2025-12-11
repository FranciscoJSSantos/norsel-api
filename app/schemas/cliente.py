from datetime import datetime
from pydantic import BaseModel, ConfigDict


class ClienteBase(BaseModel):
    alt: str
    src: str
    title: str
    ordem: int = 0


class ClienteCreate(ClienteBase):
    pass


class ClienteUpdate(BaseModel):
    alt: str | None = None
    src: str | None = None
    title: str | None = None
    ordem: int | None = None


class Cliente(ClienteBase):
    id: int
    created_at: datetime
    updated_at: datetime

    model_config = ConfigDict(from_attributes=True)
