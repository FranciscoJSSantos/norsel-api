from fastapi import APIRouter, Depends, HTTPException, status
from sqlalchemy.orm import Session
from typing import List

from app.core.database import get_db
from app.schemas import cliente as schemas
from app.crud import cliente as crud

router = APIRouter(prefix="/clientes", tags=["clientes"])


@router.get("/", response_model=List[schemas.Cliente])
def read_clientes(
    skip: int = 0,
    limit: int = 100,
    db: Session = Depends(get_db)
):
    """
    Retorna todos os clientes ordenados por ordem e ID
    """
    clientes = crud.get_clientes(db, skip=skip, limit=limit)
    return clientes


@router.get("/{cliente_id}", response_model=schemas.Cliente)
def read_cliente(cliente_id: int, db: Session = Depends(get_db)):
    """
    Retorna um cliente específico por ID
    """
    db_cliente = crud.get_cliente(db, cliente_id=cliente_id)
    if db_cliente is None:
        raise HTTPException(status_code=404, detail="Cliente não encontrado")
    return db_cliente


@router.get("/alt/{alt}", response_model=schemas.Cliente)
def read_cliente_by_alt(alt: str, db: Session = Depends(get_db)):
    """
    Retorna um cliente específico por ALT (nome único)
    """
    db_cliente = crud.get_cliente_by_alt(db, alt=alt)
    if db_cliente is None:
        raise HTTPException(status_code=404, detail="Cliente não encontrado")
    return db_cliente


@router.post("/", response_model=schemas.Cliente, status_code=status.HTTP_201_CREATED)
def create_cliente(cliente: schemas.ClienteCreate, db: Session = Depends(get_db)):
    """
    Cria um novo cliente
    """
    # Check if alt already exists
    existing_cliente = crud.get_cliente_by_alt(db, alt=cliente.alt)
    if existing_cliente:
        raise HTTPException(status_code=400, detail="Cliente com este nome (alt) já existe")

    # In production, get user_id from authentication token
    user_id = 1
    return crud.create_cliente(db=db, cliente=cliente, user_id=user_id)


@router.put("/{cliente_id}", response_model=schemas.Cliente)
def update_cliente(cliente_id: int, cliente: schemas.ClienteUpdate, db: Session = Depends(get_db)):
    """
    Atualiza um cliente existente
    """
    # Check if new alt already exists
    if cliente.alt:
        existing_cliente = crud.get_cliente_by_alt(db, alt=cliente.alt)
        if existing_cliente and existing_cliente.id != cliente_id:
            raise HTTPException(status_code=400, detail="Cliente com este nome (alt) já existe")

    # In production, get user_id from authentication token
    user_id = 1
    db_cliente = crud.update_cliente(db=db, cliente_id=cliente_id, cliente=cliente, user_id=user_id)
    if db_cliente is None:
        raise HTTPException(status_code=404, detail="Cliente não encontrado")
    return db_cliente


@router.delete("/{cliente_id}", status_code=status.HTTP_204_NO_CONTENT)
def delete_cliente(cliente_id: int, db: Session = Depends(get_db)):
    """
    Deleta um cliente
    """
    # In production, get user_id from authentication token
    user_id = 1
    success = crud.delete_cliente(db=db, cliente_id=cliente_id, user_id=user_id)
    if not success:
        raise HTTPException(status_code=404, detail="Cliente não encontrado")
    return None


@router.post("/reorder", status_code=status.HTTP_200_OK)
def reorder_clientes(cliente_orders: List[dict], db: Session = Depends(get_db)):
    """
    Reordena os clientes
    Recebe uma lista de objetos {id: int, ordem: int}
    """
    # In production, get user_id from authentication token
    user_id = 1
    success = crud.reorder_clientes(db=db, cliente_orders=cliente_orders, user_id=user_id)
    if not success:
        raise HTTPException(status_code=400, detail="Erro ao reordenar clientes")
    return {"message": "Clientes reordenados com sucesso"}
