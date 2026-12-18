"""
Handler US04: Chuyển trạng thái hợp đồng từ Delivered -> Completed
Phụ trách: Phimmasone Khamphouvanh (chỉ người phụ trách sửa file này)

Quy tắc nghiệp vụ:
  - BR01: Trạng thái đi một chiều On-going -> Delivered -> Completed; không nhảy bước, không quay lại.
  - BR06: Chỉ vai trò Admin hoặc Staff được phép hoàn tất hợp đồng.
  - Kiểm tra trạng thái hiện tại ngay trong câu lệnh UPDATE để tránh bấm hai lần liên tiếp.
"""

from auth import require_roles
from db import get_connection, get_contract


def complete_contract(contract_id: int, user: dict | None, conn=None) -> dict:
    """
    Hàm nghiệp vụ thuần (tách khỏi HTTP để unit test gọi trực tiếp).
    Chuyển hợp đồng từ trạng thái `Delivered` sang `Completed`.
    """
    require_roles(user, ("Admin", "Staff"))

    try:
        cid = int(contract_id)
    except (TypeError, ValueError):
        raise ValueError("Mã hợp đồng không hợp lệ.")

    own_conn = conn is None
    connection = conn if conn is not None else get_connection()
    try:
        contract = get_contract(cid, conn=connection)
        if not contract:
            raise LookupError(f"Không tìm thấy hợp đồng #{cid}.")

        current_status = contract["Status"]
        if current_status == "On-going":
            raise ValueError("Không thể nhảy bước trực tiếp từ On-going sang Completed.")
        if current_status == "Completed":
            raise ValueError("Hợp đồng đã ở trạng thái Completed, không thể hoàn tất lần nữa.")
        if current_status != "Delivered":
            raise ValueError(f"Chỉ hợp đồng đang Delivered mới chuyển được sang Completed (hiện tại: {current_status}).")

        with connection.cursor() as cur:
            cur.execute(
                """
                UPDATE Contract_Status
                SET Status = 'Completed'
                WHERE ContractID = %s AND Status = 'Delivered'
                """,
                (cid,),
            )
            if cur.rowcount == 0:
                raise ValueError("Trạng thái hợp đồng vừa thay đổi, vui lòng tải lại dữ liệu.")

        if own_conn:
            connection.commit()

        return {
            "contract_id": cid,
            "previous_status": "Delivered",
            "status": "Completed",
            "message": f"Đã hoàn tất hợp đồng #{cid} (Delivered → Completed).",
        }
    except Exception:
        if own_conn:
            connection.rollback()
        raise
    finally:
        if own_conn:
            connection.close()


def handle_complete_contract(params: dict, query: dict, body: dict, user: dict | None, headers) -> dict:
    """Bộ chuyển đổi HTTP cho POST /api/contracts/{id}/complete."""
    return complete_contract(params.get("id"), user=user)


ROUTES = [
    ("POST", "/api/contracts/{id}/complete", handle_complete_contract),
]
