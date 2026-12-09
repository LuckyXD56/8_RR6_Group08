"""
Dịch vụ xử lý nghiệp vụ Hợp đồng – Phân hệ RR6: Xem hàng & Giao nhận
Phụ trách: Phimmasone Khamphouvanh (US01, US02 & hàm dùng chung lấy hợp đồng theo mã)
"""

from db import get_connection

ALLOWED_STATUSES = ("On-going", "Delivered", "Completed")


def list_contracts(status: str | None = None, conn=None) -> list[dict]:
    """
    US01: Lấy danh sách hợp đồng theo trạng thái (On-going, Delivered, Completed)
    hoặc toàn bộ hợp đồng nếu `status` là None / rỗng / 'All'.

    Trả về danh sách dict gồm: ContractID, Status, RoomID, RoomName, RenterID,
    RenterName, StartDate, EndDate, HasHandover.
    """
    normalized_status = status.strip() if isinstance(status, str) else None
    if normalized_status in ("", "All", "all"):
        normalized_status = None

    if normalized_status is not None and normalized_status not in ALLOWED_STATUSES:
        raise ValueError(f"Trạng thái hợp đồng không hợp lệ: {normalized_status}")

    own_conn = conn is None
    connection = conn if conn is not None else get_connection()
    try:
        sql = """
            SELECT
                c.ContractID,
                cs.Status,
                c.RoomID,
                r.RoomName,
                c.RenterID,
                u.FullName AS RenterName,
                c.StartDate,
                c.EndDate,
                CASE WHEN h.HandoverID IS NOT NULL THEN 1 ELSE 0 END AS HasHandover
            FROM Contracts c
            JOIN Contract_Status cs ON cs.ContractID = c.ContractID
            JOIN Rooms r            ON r.RoomID      = c.RoomID
            JOIN Users u            ON u.UserID      = c.RenterID
            LEFT JOIN Handovers h   ON h.ContractID  = c.ContractID
        """
        params: list = []
        if normalized_status is not None:
            sql += " WHERE cs.Status = %s"
            params.append(normalized_status)

        sql += " ORDER BY c.ContractID ASC"

        with connection.cursor() as cur:
            cur.execute(sql, params)
            rows = cur.fetchall()
            return list(rows)
    finally:
        if own_conn:
            connection.close()


def get_contract_by_id(contract_id: int, conn=None) -> dict | None:
    """
    Hàm dùng chung & US02: Lấy đầy đủ thông tin chi tiết của một hợp đồng theo mã.
    Bao gồm:
      - Thông tin hợp đồng và trạng thái hiện tại (Contract_Status)
      - Thông tin khách thuê từ RR2 (Users)
      - Thông tin phòng từ RR3 (Rooms)
      - Danh sách thanh toán từ RR4 (Payments)
      - Thông tin biên bản bàn giao (Handovers) và danh sách thiết bị (Handover_Items) nếu có

    Trả về None nếu không tìm thấy mã hợp đồng.
    """
    try:
        cid = int(contract_id)
    except (TypeError, ValueError):
        return None

    own_conn = conn is None
    connection = conn if conn is not None else get_connection()
    try:
        with connection.cursor() as cur:
            # 1. Thông tin hợp đồng + trạng thái + khách thuê (RR2) + phòng (RR3)
            cur.execute(
                """
                SELECT
                    c.ContractID,
                    c.StartDate,
                    c.EndDate,
                    cs.Status,
                    cs.UpdatedAt,
                    u.UserID     AS RenterID,
                    u.FullName   AS RenterName,
                    u.Phone      AS RenterPhone,
                    u.Email      AS RenterEmail,
                    r.RoomID,
                    r.RoomName,
                    r.Address    AS RoomAddress,
                    r.MonthlyRent,
                    r.Description AS RoomDescription
                FROM Contracts c
                JOIN Contract_Status cs ON cs.ContractID = c.ContractID
                JOIN Users u            ON u.UserID      = c.RenterID
                JOIN Rooms r            ON r.RoomID      = c.RoomID
                WHERE c.ContractID = %s
                """,
                (cid,),
            )
            base = cur.fetchone()
            if not base:
                return None

            # 2. Thông tin thanh toán từ RR4 (Payments)
            cur.execute(
                """
                SELECT PaymentID, ContractID, Amount, PaymentDate, PaymentStatus, PaymentNote
                FROM Payments
                WHERE ContractID = %s
                ORDER BY PaymentDate ASC, PaymentID ASC
                """,
                (cid,),
            )
            payments = list(cur.fetchall())

            # 3. Thông tin biên bản bàn giao (nếu hợp đồng đã có biên bản)
            cur.execute(
                """
                SELECT
                    h.HandoverID,
                    h.ContractID,
                    h.StaffID,
                    staff.FullName AS StaffName,
                    h.HandoverDate,
                    h.WaterMeter,
                    h.ElectricMeter,
                    h.IsRenterSigned,
                    h.HandoverNotes,
                    h.CreatedAt
                FROM Handovers h
                JOIN Users staff ON staff.UserID = h.StaffID
                WHERE h.ContractID = %s
                """,
                (cid,),
            )
            handover = cur.fetchone()

            handover_items = []
            if handover:
                handover["IsRenterSigned"] = bool(handover["IsRenterSigned"])
                cur.execute(
                    """
                    SELECT ItemID, HandoverID, ItemName, ItemCondition, Quantity
                    FROM Handover_Items
                    WHERE HandoverID = %s
                    ORDER BY ItemID ASC
                    """,
                    (handover["HandoverID"],),
                )
                handover_items = list(cur.fetchall())

        return {
            "ContractID": base["ContractID"],
            "Status": base["Status"],
            "StartDate": base["StartDate"],
            "EndDate": base["EndDate"],
            "UpdatedAt": base["UpdatedAt"],
            "renter": {
                "UserID": base["RenterID"],
                "FullName": base["RenterName"],
                "Phone": base["RenterPhone"],
                "Email": base["RenterEmail"],
            },
            "room": {
                "RoomID": base["RoomID"],
                "RoomName": base["RoomName"],
                "Address": base["RoomAddress"],
                "MonthlyRent": base["MonthlyRent"],
                "Description": base["RoomDescription"],
            },
            "payments": payments,
            "handover": handover,
            "handover_items": handover_items,
        }
    finally:
        if own_conn:
            connection.close()
