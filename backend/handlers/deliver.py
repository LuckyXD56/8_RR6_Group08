
"""
US03 – Chuyển trạng thái hợp đồng từ On-going sang Delivered.
Business Rules: BR01, BR03, BR04, BR06.
"""
**Người tổng hợp:** Bounsavath Ameena

from db import get_connection
from auth import require_roles
from server import ConflictError


def deliver_contract(params, query, body, user, headers):
    # Chỉ Admin và Staff được phép chuyển trạng thái.
    require_roles(user, ("Admin", "Staff"))

    raw_id = params.get("id")
    try:
        contract_id = int(raw_id)
    except (TypeError, ValueError):
        raise ValueError("Mã hợp đồng không hợp lệ.")

    if contract_id <= 0:
        raise ValueError("Mã hợp đồng phải là số nguyên dương.")

    conn = get_connection()
    try:
        with conn.cursor() as cur:
            # Khóa bản ghi trong transaction để tránh hai yêu cầu
            # cùng chuyển trạng thái hợp đồng tại một thời điểm.
            cur.execute(
                """
                SELECT
                    c.ContractID,
                    cs.Status,
                    h.HandoverID,
                    h.IsRenterSigned
                FROM Contracts c
                LEFT JOIN Contract_Status cs
                    ON cs.ContractID = c.ContractID
                LEFT JOIN Handovers h
                    ON h.ContractID = c.ContractID
                WHERE c.ContractID = %s
                FOR UPDATE
                """,
                (contract_id,),
            )
            contract = cur.fetchone()

            if not contract:
                raise LookupError(
                    f"Không tìm thấy hợp đồng có mã {contract_id}."
                )

            if contract["Status"] != "On-going":
                raise ConflictError(
                    "Chỉ hợp đồng ở trạng thái On-going mới được chuyển sang Delivered."
                )

            if not contract["HandoverID"]:
                raise ConflictError(
                    "Không thể chuyển trạng thái vì hợp đồng chưa có biên bản bàn giao."
                )

            if not bool(contract["IsRenterSigned"]):
                raise ConflictError(
                    "Không thể chuyển trạng thái vì người thuê chưa ký biên bản bàn giao."
                )

            cur.execute(
                """
                UPDATE Contract_Status
                SET Status = 'Delivered'
                WHERE ContractID = %s
                  AND Status = 'On-going'
                """,
                (contract_id,),
            )

            if cur.rowcount != 1:
                raise ConflictError(
                    "Không thể cập nhật trạng thái hợp đồng. Vui lòng tải lại dữ liệu."
                )

        conn.commit()

        return {
            "ContractID": contract_id,
            "Status": "Delivered",
            "Message": "Đã chuyển trạng thái hợp đồng sang Delivered."
        }

    except Exception:
        conn.rollback()
        raise
    finally:
        conn.close()


ROUTES = [
    ("POST", "/api/contracts/{id}/deliver", deliver_contract),
]
