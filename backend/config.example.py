"""
Tệp cấu hình mẫu kết nối MySQL và máy chủ Web – Phân hệ RR6 (Nhóm 08)
Cách dùng:
  Sao chép tệp này thành `backend/config.py` và điền thông tin MySQL cục bộ.
  Lưu ý: KHÔNG commit `backend/config.py` lên GitHub (đã chặn trong .gitignore).
"""

DB_CONFIG = {
    "host": "127.0.0.1",
    "port": 3306,
    "user": "root",
    "password": "",           # Điền mật khẩu MySQL cục bộ (XAMPP mặc định để trống "")
    "database": "rr6_group08",
    "charset": "utf8mb4",
}

SERVER_CONFIG = {
    "host": "127.0.0.1",
    "port": 8000,
}
