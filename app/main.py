# Đường dẫn: /todo-backend/app/main.py

from fastapi import FastAPI
from . import models
from .db import engine
import time
from sqlalchemy.exc import OperationalError
from .routers import todos
from .core.cors import setup_cors

# --- 1. Tạo bảng (Tables) ---
# Dòng này bảo SQLAlchemy hãy "nhìn" vào tất cả các models
# (như model 'Todo') kế thừa từ 'Base' (trong db.py)
# và tạo các bảng tương ứng trong database Postgres.
# Nó chỉ tạo nếu bảng chưa tồn tại.
# Việc tạo bảng sẽ được thực hiện trong sự kiện startup với cơ chế retry

# --- 2. Khởi tạo ứng dụng FastAPI ---
app = FastAPI()

# --- 3. Tạo bảng (có retry) khi ứng dụng khởi động ---
@app.on_event("startup")
def on_startup_create_tables():
    attempts = 0
    while True:
        try:
            models.Base.metadata.create_all(bind=engine)
            break
        except OperationalError:
            attempts += 1
            if attempts >= 20:
                raise
            time.sleep(1)

# --- 4. Áp dụng CORS ---
# Gọi hàm setup_cors từ file cors.py
setup_cors(app)

# --- 5. Bao gồm Routers ---
# "Gắn" router 'todos' vào ứng dụng chính.
# Mọi endpoint trong 'todos.router' (như /todos)
# sẽ được thêm vào 'app'.
app.include_router(todos.router)

# --- Endpoint gốc (để kiểm tra) ---
@app.get("/")
def read_root():
    return {"message": "Welcome to the Todo List API!"}