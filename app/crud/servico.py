from sqlalchemy.orm import Session
from typing import List
from app.models.servico import Servico
from app.models.servico_log import ServicoLog
from app.schemas.servico import ServicoCreate, ServicoUpdate


def get_servico(db: Session, servico_id: int) -> Servico | None:
    return db.query(Servico).filter(Servico.id == servico_id).first()


def get_servicos(
    db: Session,
    skip: int = 0,
    limit: int = 100
) -> List[Servico]:
    return db.query(Servico).order_by(Servico.ordem, Servico.id).offset(skip).limit(limit).all()


def create_servico(db: Session, servico: ServicoCreate, user_id: int) -> Servico:
    servico_data = servico.model_dump()
    db_servico = Servico(**servico_data)
    db.add(db_servico)
    db.flush()

    # Create log
    log = ServicoLog(
        servico_id=db_servico.id,
        user_id=user_id,
        action="create",
        changes={"status": "created"}
    )
    db.add(log)

    db.commit()
    db.refresh(db_servico)
    return db_servico


def update_servico(db: Session, servico_id: int, servico: ServicoUpdate, user_id: int) -> Servico | None:
    db_servico = db.query(Servico).filter(Servico.id == servico_id).first()
    if not db_servico:
        return None

    update_data = servico.model_dump(exclude_unset=True)
    changes = {}

    for key, value in update_data.items():
        if hasattr(db_servico, key):
            old_value = getattr(db_servico, key)
            if old_value != value:
                changes[key] = {"old": old_value, "new": value}
                setattr(db_servico, key, value)

    # Create log
    if changes:
        log = ServicoLog(
            servico_id=servico_id,
            user_id=user_id,
            action="update",
            changes=changes
        )
        db.add(log)

    db.commit()
    db.refresh(db_servico)
    return db_servico


def delete_servico(db: Session, servico_id: int, user_id: int) -> bool:
    db_servico = db.query(Servico).filter(Servico.id == servico_id).first()
    if not db_servico:
        return False

    # Create log before deleting
    log = ServicoLog(
        servico_id=servico_id,
        user_id=user_id,
        action="delete",
        changes={"status": "deleted"}
    )
    db.add(log)
    db.flush()

    db.delete(db_servico)
    db.commit()
    return True


def reorder_servicos(db: Session, servico_orders: List[dict], user_id: int) -> bool:
    """
    Reorder servicos based on a list of {id, ordem}
    """
    for item in servico_orders:
        db_servico = db.query(Servico).filter(Servico.id == item["id"]).first()
        if db_servico and db_servico.ordem != item["ordem"]:
            old_ordem = db_servico.ordem
            db_servico.ordem = item["ordem"]

            # Create log
            log = ServicoLog(
                servico_id=item["id"],
                user_id=user_id,
                action="reorder",
                changes={"ordem": {"old": old_ordem, "new": item["ordem"]}}
            )
            db.add(log)

    db.commit()
    return True
