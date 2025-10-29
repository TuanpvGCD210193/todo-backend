# Đường dẫn: /todo-backend/app/models.py

from sqlalchemy import Column, Integer, String, Boolean
from .db import Base  # Import lớp Base từ file db.py

# Đây là mô hình (model) đại diện cho bảng 'todos'
# SQLAlchemy sẽ dùng nó để tạo bảng trong Postgres.
class Todo(Base):
    # __tablename__ bảo SQLAlchemy tên của bảng
    # mà model này sẽ ánh xạ tới
    __tablename__ = "todos"

    # Định nghĩa các cột (columns)
    
    # id: Sẽ là khóa chính (primary key), tự động tăng
    id = Column(Integer, primary_key=True, index=True)
    
    # title: Cột chứa nội dung todo (kiểu String)
    # index=True: Tối ưu hóa cho việc tìm kiếm/truy vấn theo title
    title = Column(String(140), index=True, nullable=False)
    
    # done: Cột chứa trạng thái hoàn thành (kiểu Boolean)
    # default=False: Khi tạo mới, mặc định sẽ là "chưa hoàn thành"
    done = Column(Boolean, default=False, nullable=False)