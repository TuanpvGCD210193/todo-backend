# Đường dẫn: /todo-backend/app/schemas.py

from pydantic import BaseModel, Field
from typing import Optional

# --- Schema cho việc tạo mới (CREATE) ---
# Đây là dữ liệu API sẽ nhận vào khi POST /todos
# Nó phải tuân thủ validation: không rỗng, <= 140 ký tự.
class TodoCreate(BaseModel):
    title: str = Field(..., min_length=1, max_length=140)
    # Field(..., min_length=1, max_length=140) có nghĩa là:
    # ... (ba chấm): Trường này là bắt buộc (required).
    # min_length=1: Không được rỗng.
    # max_length=140: Không quá 140 ký tự.

# --- Schema cho việc cập nhật (UPDATE) ---
# Đây là dữ liệu API sẽ nhận vào khi PATCH /todos/{id}
# Các trường đều là "Optional" (không bắt buộc)
class TodoUpdate(BaseModel):
    title: Optional[str] = Field(None, min_length=1, max_length=140)
    done: Optional[bool] = None
    
    # "None" là giá trị mặc định, cho biết trường này là không bắt buộc.
    # Nhưng NẾU title được cung cấp, nó VẪN PHẢI tuân thủ 
    # validation max_length=140.

# --- Schema cho việc trả về (READ) ---
# Đây là dữ liệu API sẽ trả về cho client.
# Nó bao gồm các trường trong database, đặc biệt là 'id'.
class Todo(BaseModel):
    id: int
    title: str
    done: bool

    # "Config" này rất quan trọng
    class Config:
        # Tên mới trong Pydantic v2
        from_attributes = True
        # Tên cũ (nếu dùng Pydantic v1): orm_mode = True
        
        # Dòng này bảo Pydantic: "Hãy cho phép đọc dữ liệu
        # từ một đối tượng ORM (SQLAlchemy model) 
        # và tự động chuyển nó thành schema Pydantic này."