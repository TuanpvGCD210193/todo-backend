# Đường dẫn: /todo-backend/app/main.py

from fastapi import FastAPI
from . import models
from .db import engine
from .routers import todos
from .core.cors import setup_cors

# --- 1. Tạo bảng (Tables) ---
# Dòng này bảo SQLAlchemy hãy "nhìn" vào tất cả các models
# (như model 'Todo') kế thừa từ 'Base' (trong db.py)
# và tạo các bảng tương ứng trong database Postgres.
# Nó chỉ tạo nếu bảng chưa tồn tại.
models.Base.metadata.create_all(bind=engine)

# --- 2. Khởi tạo ứng dụng FastAPI ---
app = FastAPI()

# --- 3. Áp dụng CORS ---
# Gọi hàm setup_cors từ file cors.py
setup_cors(app)

# --- 4. Bao gồm Routers ---
# "Gắn" router 'todos' vào ứng dụng chính.
# Mọi endpoint trong 'todos.router' (như /todos)
# sẽ được thêm vào 'app'.
app.include_router(todos.router)

# --- Endpoint gốc (để kiểm tra) ---
@app.get("/")
def read_root():
    return {"message": "Welcome to the Todo List API!"}