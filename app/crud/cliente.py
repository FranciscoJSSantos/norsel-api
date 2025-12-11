from sqlalchemy.orm import Session
from typing import List
from app.models.cliente import Cliente
from app.models.cliente_log import ClienteLog
from app.schemas.cliente import ClienteCreate, ClienteUpdate


def get_cliente(db: Session, cliente_id: int) -> Cliente | None:
    return db.query(Cliente).filter(Cliente.id == cliente_id).first()


def get_cliente_by_alt(db: Session, alt: str) -> Cliente | None:
    return db.query(Cliente).filter(Cliente.alt == alt).first()


def get_clientes(
    db: Session,
    skip: int = 0,
    limit: int = 100
) -> List[Cliente]:
    return db.query(Cliente).order_by(Cliente.ordem, Cliente.id).offset(skip).limit(limit).all()


def create_cliente(db: Session, cliente: ClienteCreate, user_id: int) -> Cliente:
    cliente_data = cliente.model_dump()
    db_cliente = Cliente(**cliente_data)
    db.add(db_cliente)
    db.flush()

    # Create log
    log = ClienteLog(
        cliente_id=db_cliente.id,
        user_id=user_id,
        action="create",
        changes={"status": "created"}
    )
    db.add(log)

    db.commit()
    db.refresh(db_cliente)
    return db_cliente


def update_cliente(db: Session, cliente_id: int, cliente: ClienteUpdate, user_id: int) -> Cliente | None:
    db_cliente = db.query(Cliente).filter(Cliente.id == cliente_id).first()
    if not db_cliente:
        return None

    update_data = cliente.model_dump(exclude_unset=True)
    changes = {}

    for key, value in update_data.items():
        if hasattr(db_cliente, key):
            old_value = getattr(db_cliente, key)
            if old_value != value:
                changes[key] = {"old": old_value, "new": value}
                setattr(db_cliente, key, value)

    # Create log
    if changes:
        log = ClienteLog(
            cliente_id=cliente_id,
            user_id=user_id,
            action="update",
            changes=changes
        )
        db.add(log)

    db.commit()
    db.refresh(db_cliente)
    return db_cliente


def delete_cliente(db: Session, cliente_id: int, user_id: int) -> bool:
    db_cliente = db.query(Cliente).filter(Cliente.id == cliente_id).first()
    if not db_cliente:
        return False

    # Create log before deleting
    log = ClienteLog(
        cliente_id=cliente_id,
        user_id=user_id,
        action="delete",
        changes={"status": "deleted"}
    )
    db.add(log)
    db.flush()

    db.delete(db_cliente)
    db.commit()
    return True


def reorder_clientes(db: Session, cliente_orders: List[dict], user_id: int) -> bool:
    """
    Reorder clientes based on a list of {id, ordem}
    """
    for item in cliente_orders:
        db_cliente = db.query(Cliente).filter(Cliente.id == item["id"]).first()
        if db_cliente and db_cliente.ordem != item["ordem"]:
            old_ordem = db_cliente.ordem
            db_cliente.ordem = item["ordem"]

            # Create log
            log = ClienteLog(
                cliente_id=item["id"],
                user_id=user_id,
                action="reorder",
                changes={"ordem": {"old": old_ordem, "new": item["ordem"]}}
            )
            db.add(log)

    db.commit()
    return True
