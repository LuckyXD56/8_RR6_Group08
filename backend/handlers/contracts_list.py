"""
US01: Danh sách hợp đồng & lọc theo trạng thái (On-going / Delivered / Completed / Tất cả)
Phụ trách: Lê Thị Mỹ Châu (MSSV: 3120224016)
"""

from auth import require_roles
from db import get_connection

VALID_STATUSES = ("On-going", "Delivered", "Completed")


def list_contracts(status: str | None = None, user: dict | None = None, conn=None) -> list[dict]:
    """Lấy danh sách hợp đồng theo trạng thái (chỉ Admin/Staff - BR06)."""
    require_roles(user, ("Admin", "Staff"))

    normalized = status.strip() if isinstance(status, str) else None
    if normalized in ("", "All", "all"):
        normalized = None

    if normalized is not None and normalized not in VALID_STATUSES:
        raise ValueError(
            f"Trạng thái '{normalized}' không hợp lệ. "
            f"Chỉ chấp nhận: {', '.join(VALID_STATUSES)} hoặc để trống."
        )

    own_conn = conn is None
    connection = conn if conn is not None else get_connection()
    try:
        sql = """
            SELECT
                c.ContractID,
                cs.Status,
                c.RoomID,
                c.RenterID
            FROM Contracts c
            JOIN Contract_Status cs ON cs.ContractID = c.ContractID
        """
        params: list = []
        if normalized is not None:
            sql += " WHERE cs.Status = %s"
            params.append(normalized)
        sql += " ORDER BY c.ContractID ASC"

        with connection.cursor() as cur:
            cur.execute(sql, params)
            return list(cur.fetchall())
    finally:
        if own_conn:
            connection.close()


def handle_list_contracts(params, query, body, user, headers):
    status = query.get("status")
    return list_contracts(status=status, user=user)


ROUTES = [
    ("GET", "/api/contracts", handle_list_contracts),
]