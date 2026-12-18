"""
Tiện ích kết nối cơ sở dữ liệu MySQL & các hàm đọc dữ liệu dùng chung (backend/db.py)
Phụ trách: Phimmasone Khamphouvanh
Ưu tiên đọc cấu hình từ:
  1. Biến môi trường (RR6_MYSQL_HOST, RR6_MYSQL_PORT, RR6_MYSQL_USER, RR6_MYSQL_PASSWORD, RR6_MYSQL_DB)
  2. Tệp `backend/config.py` (tạo từ `backend/config.example.py`)
  3. Giá trị mặc định trong `backend/config.example.py`
"""

import importlib.util
import os
import pymysql
from pymysql.cursors import DictCursor

BACKEND_DIR = os.path.dirname(os.path.abspath(__file__))


def _load_config_module():
    config_path = os.path.join(BACKEND_DIR, "config.py")
    example_path = os.path.join(BACKEND_DIR, "config.example.py")
    target = config_path if os.path.isfile(config_path) else example_path
    spec = importlib.util.spec_from_file_location("rr6_backend_config", target)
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


# ----------------------------------------------------------------------------
# Các hàm đọc dữ liệu dùng chung cho các handler (US01–US07)
# ----------------------------------------------------------------------------
def get_user(user_id: int, conn=None) -> dict | None:
    """Lấy thông tin người dùng theo UserID (bao gồm Role mô phỏng Admin/Staff/Renter)."""
    try:
        uid = int(user_id)
    except (TypeError, ValueError):
        return None

    own_conn = conn is None
    connection = conn if conn is not None else get_connection()
    try:
        with connection.cursor() as cur:
            cur.execute(
                "SELECT UserID, FullName, Phone, Email, Role FROM Users WHERE UserID = %s",
                (uid,),
            )
            return cur.fetchone()
    finally:
        if own_conn:
            connection.close()


def get_contract(contract_id: int, conn=None) -> dict | None:
    """Lấy thông tin cơ bản của hợp đồng kèm trạng thái hiện tại, phòng và khách thuê."""
    try:
        cid = int(contract_id)
    except (TypeError, ValueError):
        return None

    own_conn = conn is None
    connection = conn if conn is not None else get_connection()
    try:
        with connection.cursor() as cur:
            cur.execute(
                """
                SELECT
                    c.ContractID,
                    c.RoomID,
                    c.RenterID,
                    c.StartDate,
                    c.EndDate,
                    cs.Status,
                    cs.UpdatedAt,
                    r.RoomName,
                    r.Address AS RoomAddress,
                    r.MonthlyRent,
                    u.FullName AS RenterName,
                    u.Phone AS RenterPhone,
                    u.Email AS RenterEmail
                FROM Contracts c
                JOIN Contract_Status cs ON cs.ContractID = c.ContractID
                JOIN Rooms r            ON r.RoomID      = c.RoomID
                JOIN Users u            ON u.UserID      = c.RenterID
                WHERE c.ContractID = %s
                """,
                (cid,),
            )
            return cur.fetchone()
    finally:
        if own_conn:
            connection.close()


def get_handover_by_contract(contract_id: int, conn=None) -> dict | None:
    """Lấy biên bản bàn giao theo mã hợp đồng (nếu có)."""
    try:
        cid = int(contract_id)
    except (TypeError, ValueError):
        return None

    own_conn = conn is None
    connection = conn if conn is not None else get_connection()
    try:
        with connection.cursor() as cur:
            cur.execute(
                """
                SELECT
                    h.HandoverID,
                    h.ContractID,
                    h.StaffID,
                    s.FullName AS StaffName,
                    h.HandoverDate,
                    h.WaterMeter,
                    h.ElectricMeter,
                    h.IsRenterSigned,
                    h.HandoverNotes,
                    h.CreatedAt
                FROM Handovers h
                JOIN Users s ON s.UserID = h.StaffID
                WHERE h.ContractID = %s
                """,
                (cid,),
            )
            row = cur.fetchone()
            if row:
                row["IsRenterSigned"] = bool(row["IsRenterSigned"])
            return row
    finally:
        if own_conn:
            connection.close()


def get_handover(handover_id: int, conn=None) -> dict | None:
    """Lấy biên bản bàn giao theo HandoverID (kèm RenterID từ Contracts)."""
    try:
        hid = int(handover_id)
    except (TypeError, ValueError):
        return None

    own_conn = conn is None
    connection = conn if conn is not None else get_connection()
    try:
        with connection.cursor() as cur:
            cur.execute(
                """
                SELECT
                    h.HandoverID,
                    h.ContractID,
                    h.StaffID,
                    s.FullName AS StaffName,
                    h.HandoverDate,
                    h.WaterMeter,
                    h.ElectricMeter,
                    h.IsRenterSigned,
                    h.HandoverNotes,
                    h.CreatedAt,
                    c.RenterID
                FROM Handovers h
                JOIN Contracts c ON c.ContractID = h.ContractID
                JOIN Users s     ON s.UserID     = h.StaffID
                WHERE h.HandoverID = %s
                """,
                (hid,),
            )
            row = cur.fetchone()
            if row:
                row["IsRenterSigned"] = bool(row["IsRenterSigned"])
            return row
    finally:
        if own_conn:
            connection.close()
