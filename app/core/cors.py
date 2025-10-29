# Đường dẫn: /todo-backend/app/core/cors.py

from fastapi.middleware.cors import CORSMiddleware

# Danh sách các "nguồn" (origins) được phép truy cập
# Theo đề bài, chúng ta chỉ cần cho phép React dev server
origins = [
    "http://localhost:5173", # Cổng mặc định của Vite
]

def setup_cors(app):
    """
    Hàm này sẽ được gọi từ main.py để thêm CORS middleware
    vào ứng dụng FastAPI.
    """
    app.add_middleware(
        CORSMiddleware,
        allow_origins=origins,       # Chỉ cho phép các nguồn trong danh sách
        allow_credentials=True,    # Cho phép gửi cookie (nếu có)
        allow_methods=["*"],       # Cho phép tất cả các phương thức (GET, POST, etc.)
        allow_headers=["*"],       # Cho phép tất cả các tiêu đề (headers)
    )