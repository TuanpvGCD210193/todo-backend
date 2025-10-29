from typing import List, Optional

from sqlalchemy.orm import Session

from . import models, schemas


def get_todos(db: Session) -> List[models.Todo]:
    return db.query(models.Todo).all()


def get_todo(db: Session, todo_id: int) -> Optional[models.Todo]:
    return db.query(models.Todo).filter(models.Todo.id == todo_id).first()


def create_todo(db: Session, todo_in: schemas.TodoCreate) -> models.Todo:
    db_todo = models.Todo(title=todo_in.title)
    db.add(db_todo)
    db.commit()
    db.refresh(db_todo)
    return db_todo


def update_todo(db: Session, todo_id: int, todo_update: schemas.TodoUpdate) -> Optional[models.Todo]:
    db_todo = get_todo(db, todo_id)
    if db_todo is None:
        return None

    update_data = todo_update.model_dump(exclude_unset=True)
    for field_name, value in update_data.items():
        setattr(db_todo, field_name, value)

    db.add(db_todo)
    db.commit()
    db.refresh(db_todo)
    return db_todo


def delete_todo(db: Session, todo_id: int) -> bool:
    db_todo = get_todo(db, todo_id)
    if db_todo is None:
        return False
    db.delete(db_todo)
    db.commit()
    return True


