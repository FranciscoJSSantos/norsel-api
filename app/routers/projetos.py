from fastapi import APIRouter, Depends, HTTPException, status
from sqlalchemy.orm import Session
from typing import List

from app.core.database import get_db
from app.schemas import projeto as schemas
from app.crud import projeto as crud

router = APIRouter(prefix="/projetos", tags=["projetos"])


@router.get("/", response_model=List[schemas.Projeto])
def read_projetos(
    skip: int = 0,
    limit: int = 100,
    db: Session = Depends(get_db)
):
    """
    Retorna todos os projetos ordenados por ordem e ID descendente
    """
    projetos = crud.get_projetos(db, skip=skip, limit=limit)
    return projetos


@router.get("/{projeto_id}", response_model=schemas.Projeto)
def read_projeto(projeto_id: int, db: Session = Depends(get_db)):
    """
    Retorna um projeto específico por ID
    """
    db_projeto = crud.get_projeto(db, projeto_id=projeto_id)
    if db_projeto is None:
        raise HTTPException(status_code=404, detail="Projeto não encontrado")
    return db_projeto


@router.post("/", response_model=schemas.Projeto, status_code=status.HTTP_201_CREATED)
def create_projeto(projeto: schemas.ProjetoCreate, db: Session = Depends(get_db)):
    """
    Cria um novo projeto
    """
    # In production, get user_id from authentication token
    user_id = 1
    return crud.create_projeto(db=db, projeto=projeto, user_id=user_id)


@router.put("/{projeto_id}", response_model=schemas.Projeto)
def update_projeto(projeto_id: int, projeto: schemas.ProjetoUpdate, db: Session = Depends(get_db)):
    """
    Atualiza um projeto existente
    """
    # In production, get user_id from authentication token
    user_id = 1
    db_projeto = crud.update_projeto(db=db, projeto_id=projeto_id, projeto=projeto, user_id=user_id)
    if db_projeto is None:
        raise HTTPException(status_code=404, detail="Projeto não encontrado")
    return db_projeto


@router.delete("/{projeto_id}", status_code=status.HTTP_204_NO_CONTENT)
def delete_projeto(projeto_id: int, db: Session = Depends(get_db)):
    """
    Deleta um projeto
    """
    # In production, get user_id from authentication token
    user_id = 1
    success = crud.delete_projeto(db=db, projeto_id=projeto_id, user_id=user_id)
    if not success:
        raise HTTPException(status_code=404, detail="Projeto não encontrado")
    return None


@router.post("/reorder", status_code=status.HTTP_200_OK)
def reorder_projetos(projeto_orders: List[dict], db: Session = Depends(get_db)):
    """
    Reordena os projetos
    Recebe uma lista de objetos {id: int, ordem: int}
    """
    # In production, get user_id from authentication token
    user_id = 1
    success = crud.reorder_projetos(db=db, projeto_orders=projeto_orders, user_id=user_id)
    if not success:
        raise HTTPException(status_code=400, detail="Erro ao reordenar projetos")
    return {"message": "Projetos reordenados com sucesso"}
