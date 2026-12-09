"""
Tệp cấu hình mẫu kết nối MySQL và máy chủ Web – Phân hệ RR6 (Nhóm 08)
Cách dùng:
  Sao chép tệp này thành `config.py` cùng thư mục `src/` và điền thông tin máy chủ MySQL cục bộ.
  Lưu ý: KHÔNG đưa tệp `config.py` chứa mật khẩu thật lên GitHub (đã được chặn trong .gitignore).
"""

DB_CONFIG = {
    "host": "127.0.0.1",
    "port": 3306,
    "user": "root",
    "password": "",           # Điền mật khẩu MySQL của bạn (XAMPP mặc định để trống "")
    "database": "rr6_group08",
    "charset": "utf8mb4",
}

SERVER_CONFIG = {
    "host": "127.0.0.1",
    "port": 8000,
}
