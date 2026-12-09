"""
Tiện ích kết nối cơ sở dữ liệu MySQL cho phân hệ RR6 – Xem hàng & Giao nhận.
Ưu tiên đọc cấu hình từ:
  1. Biến môi trường (RR6_MYSQL_HOST, RR6_MYSQL_PORT, RR6_MYSQL_USER, RR6_MYSQL_PASSWORD, RR6_MYSQL_DB)
  2. Tệp `src/config.py` (tạo từ `src/config.example.py`)
  3. Giá trị mặc định trong `src/config.example.py`
"""

import importlib.util
import os
import pymysql
from pymysql.cursors import DictCursor

SRC_DIR = os.path.dirname(os.path.abspath(__file__))


def _load_config_module():
    config_path = os.path.join(SRC_DIR, "config.py")
    example_path = os.path.join(SRC_DIR, "config.example.py")
    target = config_path if os.path.isfile(config_path) else example_path
    spec = importlib.util.spec_from_file_location("rr6_config", target)
    module = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(module)
    return module


_cfg = _load_config_module()


def get_db_config() -> dict:
    """Trả về từ điển cấu hình kết nối MySQL hiện tại."""
    base = dict(_cfg.DB_CONFIG)
    return {
        "host": os.environ.get("RR6_MYSQL_HOST", base["host"]),
        "port": int(os.environ.get("RR6_MYSQL_PORT", base["port"])),
        "user": os.environ.get("RR6_MYSQL_USER", base["user"]),
        "password": os.environ.get("RR6_MYSQL_PASSWORD", base["password"]),
        "database": os.environ.get("RR6_MYSQL_DB", base["database"]),
        "charset": base.get("charset", "utf8mb4"),
    }


def get_server_config() -> dict:
    """Trả về cấu hình máy chủ HTTP."""
    return dict(_cfg.SERVER_CONFIG)


def get_connection():
    """Mở kết nối MySQL với DictCursor và autocommit=False."""
    cfg = get_db_config()
    return pymysql.connect(
        host=cfg["host"],
        port=cfg["port"],
        user=cfg["user"],
        password=cfg["password"],
        database=cfg["database"],
        charset=cfg["charset"],
        cursorclass=DictCursor,
        autocommit=False,
    )
