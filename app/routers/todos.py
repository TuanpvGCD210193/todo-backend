# Đường dẫn: /todo-backend/app/routers/todos.py

from fastapi import APIRouter, Depends, HTTPException, status
from sqlalchemy.orm import Session
from typing import List

from .. import models, schemas, crud
from ..db import get_db

# Tạo một "router" mới
# Router giống như một "mini-FastAPI app", 
# giúp bạn tổ chức code tốt hơn
router = APIRouter()

# --- 1. Endpoint: Lấy danh sách (GET) ---
# Trả về một danh sách các 'Todo'
@router.get("/todos", response_model=List[schemas.Todo])
def read_todos(db: Session = Depends(get_db)):
    """
    Lấy tất cả các 'todo' từ database.
    """
    return crud.get_todos(db)

# --- 1b. Endpoint: Lấy theo id (GET) ---
@router.get("/todos/{id}", response_model=schemas.Todo)
def read_todo(id: int, db: Session = Depends(get_db)):
    todo = crud.get_todo(db, id)
    if todo is None:
        raise HTTPException(status_code=404, detail="Todo not found")
    return todo

# --- 2. Endpoint: Tạo mới (POST) ---
# Nhận vào 'TodoCreate', trả về 'Todo' với status 201
@router.post(
    "/todos", 
    response_model=schemas.Todo, 
    status_code=status.HTTP_201_CREATED
)
def create_todo(todo: schemas.TodoCreate, db: Session = Depends(get_db)):
    """
    Tạo một 'todo' mới.
    Validation (1-140 ký tự) đã được tự động xử lý
    bởi Pydantic schema 'TodoCreate'.
    """
    return crud.create_todo(db, todo)

# --- 3. Endpoint: Cập nhật (PATCH) ---
# Nhận vào 'id' trên URL và 'TodoUpdate' trong body
@router.patch("/todos/{id}", response_model=schemas.Todo)
def update_todo(id: int, todo_update: schemas.TodoUpdate, db: Session = Depends(get_db)):
    """
    Cập nhật một 'todo' đã tồn tại.
    """
    updated = crud.update_todo(db, id, todo_update)
    if updated is None:
        raise HTTPException(status_code=404, detail="Todo not found")
    return updated

# --- 4. Endpoint: Xoá (DELETE) ---
@router.delete("/todos/{id}", status_code=status.HTTP_204_NO_CONTENT)
def delete_todo(id: int, db: Session = Depends(get_db)):
    """
    Xoá một 'todo' theo id.
    """
    ok = crud.delete_todo(db, id)
    if not ok:
        raise HTTPException(status_code=404, detail="Todo not found")
    return None