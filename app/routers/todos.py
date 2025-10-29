# Đường dẫn: /todo-backend/app/routers/todos.py

from fastapi import APIRouter, Depends, HTTPException, status
from sqlalchemy.orm import Session
from typing import List

from .. import models, schemas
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
    todos = db.query(models.Todo).all()
    return todos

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
    # Tạo một đối tượng model SQLAlchemy từ dữ liệu schema
    db_todo = models.Todo(title=todo.title) # 'done' mặc định là False
    
    # Thêm vào session và commit (lưu) vào DB
    db.add(db_todo)
    db.commit()
    
    # "Refresh" để lấy 'id' mới được tạo từ DB
    db.refresh(db_todo)
    
    return db_todo

# --- 3. Endpoint: Cập nhật (PATCH) ---
# Nhận vào 'id' trên URL và 'TodoUpdate' trong body
@router.patch("/todos/{id}", response_model=schemas.Todo)
def update_todo(id: int, todo_update: schemas.TodoUpdate, db: Session = Depends(get_db)):
    """
    Cập nhật một 'todo' đã tồn tại.
    """
    # 1. Tìm 'todo' trong DB
    db_todo = db.query(models.Todo).filter(models.Todo.id == id).first()
    
    # 2. Xử lý lỗi 404 (Not Found)
    if db_todo is None:
        raise HTTPException(status_code=404, detail="Todo not found")
        
    # 3. Lấy dữ liệu update (chỉ những trường được gửi lên)
    # exclude_unset=True là mấu chốt của PATCH:
    # Nó chỉ lấy các trường mà client *thực sự* gửi lên