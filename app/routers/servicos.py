from fastapi import APIRouter, Depends, HTTPException, status
from sqlalchemy.orm import Session
from typing import List

from app.core.database import get_db
from app.schemas import servico as schemas
from app.crud import servico as crud

router = APIRouter(prefix="/servicos", tags=["servicos"])


@router.get("/", response_model=List[schemas.Servico])
def read_servicos(
    skip: int = 0,
    limit: int = 100,
    db: Session = Depends(get_db)
):
    """
    Retorna todos os serviços ordenados por ordem e ID
    """
    servicos = crud.get_servicos(db, skip=skip, limit=limit)
    return servicos


@router.get("/{servico_id}", response_model=schemas.Servico)
def read_servico(servico_id: int, db: Session = Depends(get_db)):
    """
    Retorna um serviço específico por ID
    """
    db_servico = crud.get_servico(db, servico_id=servico_id)
    if db_servico is None:
        raise HTTPException(status_code=404, detail="Serviço não encontrado")
    return db_servico


@router.post("/", response_model=schemas.Servico, status_code=status.HTTP_201_CREATED)
def create_servico(servico: schemas.ServicoCreate, db: Session = Depends(get_db)):
    """
    Cria um novo serviço
    """
    # In production, get user_id from authentication token
    user_id = 1
    return crud.create_servico(db=db, servico=servico, user_id=user_id)


@router.put("/{servico_id}", response_model=schemas.Servico)
def update_servico(servico_id: int, servico: schemas.ServicoUpdate, db: Session = Depends(get_db)):
    """
    Atualiza um serviço existente
    """
    # In production, get user_id from authentication token
    user_id = 1
    db_servico = crud.update_servico(db=db, servico_id=servico_id, servico=servico, user_id=user_id)
    if db_servico is None:
        raise HTTPException(status_code=404, detail="Serviço não encontrado")
    return db_servico


@router.delete("/{servico_id}", status_code=status.HTTP_204_NO_CONTENT)
def delete_servico(servico_id: int, db: Session = Depends(get_db)):
    """
    Deleta um serviço
    """
    # In production, get user_id from authentication token
    user_id = 1
    success = crud.delete_servico(db=db, servico_id=servico_id, user_id=user_id)
    if not success:
        raise HTTPException(status_code=404, detail="Serviço não encontrado")
    return None


@router.post("/reorder", status_code=status.HTTP_200_OK)
def reorder_servicos(servico_orders: List[dict], db: Session = Depends(get_db)):
    """
    Reordena os serviços
    Recebe uma lista de objetos {id: int, ordem: int}
    """
    # In production, get user_id from authentication token
    user_id = 1
    success = crud.reorder_servicos(db=db, servico_orders=servico_orders, user_id=user_id)
    if not success:
        raise HTTPException(status_code=400, detail="Erro ao reordenar serviços")
    return {"message": "Serviços reordenados com sucesso"}
