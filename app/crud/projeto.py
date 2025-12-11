from sqlalchemy.orm import Session
from typing import List
from app.models.projeto import Projeto
from app.models.projeto_log import ProjetoLog
from app.schemas.projeto import ProjetoCreate, ProjetoUpdate


def get_projeto(db: Session, projeto_id: int) -> Projeto | None:
    return db.query(Projeto).filter(Projeto.id == projeto_id).first()


def get_projetos(
    db: Session,
    skip: int = 0,
    limit: int = 100
) -> List[Projeto]:
    return db.query(Projeto).order_by(Projeto.ordem, Projeto.id.desc()).offset(skip).limit(limit).all()


def create_projeto(db: Session, projeto: ProjetoCreate, user_id: int) -> Projeto:
    projeto_data = projeto.model_dump()
    db_projeto = Projeto(**projeto_data)
    db.add(db_projeto)
    db.flush()

    # Create log
    log = ProjetoLog(
        projeto_id=db_projeto.id,
        user_id=user_id,
        action="create",
        changes={"status": "created"}
    )
    db.add(log)

    db.commit()
    db.refresh(db_projeto)
    return db_projeto


def update_projeto(db: Session, projeto_id: int, projeto: ProjetoUpdate, user_id: int) -> Projeto | None:
    db_projeto = db.query(Projeto).filter(Projeto.id == projeto_id).first()
    if not db_projeto:
        return None

    update_data = projeto.model_dump(exclude_unset=True)
    changes = {}

    for key, value in update_data.items():
        if hasattr(db_projeto, key):
            old_value = getattr(db_projeto, key)
            if old_value != value:
                changes[key] = {"old": old_value, "new": value}
                setattr(db_projeto, key, value)

    # Create log
    if changes:
        log = ProjetoLog(
            projeto_id=projeto_id,
            user_id=user_id,
            action="update",
            changes=changes
        )
        db.add(log)

    db.commit()
    db.refresh(db_projeto)
    return db_projeto


def delete_projeto(db: Session, projeto_id: int, user_id: int) -> bool:
    db_projeto = db.query(Projeto).filter(Projeto.id == projeto_id).first()
    if not db_projeto:
        return False

    # Create log before deleting
    log = ProjetoLog(
        projeto_id=projeto_id,
        user_id=user_id,
        action="delete",
        changes={"status": "deleted"}
    )
    db.add(log)
    db.flush()

    db.delete(db_projeto)
    db.commit()
    return True


def reorder_projetos(db: Session, projeto_orders: List[dict], user_id: int) -> bool:
    """
    Reorder projetos based on a list of {id, ordem}
    """
    for item in projeto_orders:
        db_projeto = db.query(Projeto).filter(Projeto.id == item["id"]).first()
        if db_projeto and db_projeto.ordem != item["ordem"]:
            old_ordem = db_projeto.ordem
            db_projeto.ordem = item["ordem"]

            # Create log
            log = ProjetoLog(
                projeto_id=item["id"],
                user_id=user_id,
                action="reorder",
                changes={"ordem": {"old": old_ordem, "new": item["ordem"]}}
            )
            db.add(log)

    db.commit()
    return True
