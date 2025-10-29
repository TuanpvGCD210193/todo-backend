# Đường dẫn: /todo-backend/app/db.py

import os
from sqlalchemy import create_engine
from sqlalchemy.ext.declarative import declarative_base
from sqlalchemy.orm import sessionmaker
from dotenv import load_dotenv

# 1. Nạp biến môi trường từ file .env (nếu có)
load_dotenv()

# 2. Chuỗi kết nối (Connection String)
# Ưu tiên đọc từ biến môi trường DATABASE_URL, nếu không có thì dùng mặc định
SQLALCHEMY_DATABASE_URL = os.getenv(
    "DATABASE_URL", "postgresql://myuser:mypassword@localhost:5432/tododb"
)

# 3. Tạo "Cầu nối" (Engine)
# Engine là điểm kết nối trung tâm giữa ứng dụng của bạn
# và database.
engine = create_engine(SQLALCHEMY_DATABASE_URL, pool_pre_ping=True)

# 4. Tạo "Lớp tạo phiên" (SessionLocal)
# Đây là một "nhà máy" (factory) sẽ tạo ra các
# "phiên làm việc" (sessions) riêng lẻ với database.
SessionLocal = sessionmaker(autocommit=False, autoflush=False, bind=engine)

# 5. Tạo "Lớp Cơ sở" (Base)
# Đây là lớp mà các mô hình (model) database của chúng ta
# (ví dụ: model 'Todo') sẽ kế thừa từ nó.
Base = declarative_base()

# 6. Hàm Dependency (Phụ thuộc) cho FastAPI
def get_db():
    """
    Hàm này sẽ được "tiêm" (inject) vào các API endpoint.
    Nó đảm bảo rằng một phiên (session) database được tạo ra
    khi request bắt đầu và được đóng lại khi request kết thúc.
    """
    db = SessionLocal()
    try:
        # "yield" trả về session cho endpoint sử dụng
        yield db
    finally:
        # "finally" đảm bảo session LUÔN LUÔN được đóng
        # (kể cả khi có lỗi xảy ra trong endpoint).
        db.close()