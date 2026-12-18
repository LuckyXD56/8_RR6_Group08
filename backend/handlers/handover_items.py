"""
US06: Thêm, sửa, xóa nội thất / trang thiết bị trong biên bản bàn giao
Quy tắc:
  - BR05: Biên bản đã ký (IsRenterSigned = TRUE) thì không thêm, sửa, xóa.
  - BR06: Chỉ Admin/Staff được thao tác.
Phụ trách: Lê Thị Mỹ Châu (MSSV: 3120224016)
"""

from auth import require_roles
from db import get_connection
from server import ConflictError


def _validate_item(payload: dict) -> dict:
    if not isinstance(payload, dict):
        raise ValueError("Dữ liệu gửi lên không hợp lệ.")

    name = str(payload.get("item_name", payload.get("ItemName", ""))).strip()
    condition = str(payload.get("item_condition", payload.get("ItemCondition", ""))).strip()
    raw_qty = payload.get("quantity", payload.get("Quantity"))

    if not name:
        raise ValueError("Tên thiết bị không được để trống.")
    if not condition:
        raise ValueError("Tình trạng thiết bị không được để trống.")
    if isinstance(raw_qty, bool) or raw_qty is None or str(raw_qty).strip() == "":
        raise ValueError("Số lượng phải là số nguyên từ 1 trở lên.")

    try:
        qty = int(raw_qty)
        if not isinstance(raw_qty, int) and str(raw_qty).strip() != str(qty):
            raise ValueError()
    except (ValueError, TypeError) as err:
        raise ValueError("Số lượng phải là số nguyên từ 1 trở lên.") from err

    if qty < 1:
        raise ValueError("Số lượng phải là số nguyên từ 1 trở lên.")

    return {"ItemName": name, "ItemCondition": condition, "Quantity": qty}


def get_handover_items(handover_id: int, user: dict | None = None, conn=None) -> dict:
    require_roles(user, ("Admin", "Staff"))
    own_conn = conn is None
    connection = conn if conn is not None else get_connection()
    try:
        with connection.cursor() as cur:
            cur.execute(
                "SELECT HandoverID, ContractID, IsRenterSigned FROM Handovers WHERE HandoverID = %s",
                (handover_id,),
            )
            handover = cur.fetchone()
            if not handover:
                raise LookupError(f"Không tìm thấy biên bản bàn giao #{handover_id}.")

            cur.execute(
                """
                SELECT ItemID, HandoverID, ItemName, ItemCondition, Quantity
                FROM Handover_Items
                WHERE HandoverID = %s
                ORDER BY ItemID ASC
                """,
                (handover_id,),
            )
            items = list(cur.fetchall())
            return {
                "handover_id": handover["HandoverID"],
                "contract_id": handover["ContractID"],
                "is_renter_signed": bool(handover["IsRenterSigned"]),
                "items": items,
            }
    finally:
        if own_conn:
            connection.close()


def add_handover_item(handover_id: int, payload: dict, user: dict | None = None, conn=None) -> dict:
    require_roles(user, ("Admin", "Staff"))
    data = _validate_item(payload)

    own_conn = conn is None
    connection = conn if conn is not None else get_connection()
    try:
        with connection.cursor() as cur:
            cur.execute(
                "SELECT HandoverID, IsRenterSigned FROM Handovers WHERE HandoverID = %s",
                (handover_id,),
            )
            handover = cur.fetchone()
            if not handover:
                raise LookupError(f"Không tìm thấy biên bản bàn giao #{handover_id}.")
            if handover["IsRenterSigned"]:
                raise ConflictError("Biên bản đã được khách ký, không thể thêm thiết bị (BR05).")

            cur.execute(
                """
                INSERT INTO Handover_Items (HandoverID, ItemName, ItemCondition, Quantity)
                VALUES (%s, %s, %s, %s)
                """,
                (handover_id, data["ItemName"], data["ItemCondition"], data["Quantity"]),
            )
            new_id = cur.lastrowid
        connection.commit()
        return {
            "_created": True,
            "ItemID": new_id,
            "HandoverID": int(handover_id),
            "ItemName": data["ItemName"],
            "ItemCondition": data["ItemCondition"],
            "Quantity": data["Quantity"],
        }
    except Exception:
        connection.rollback()
        raise
    finally:
        if own_conn:
            connection.close()


def update_handover_item(item_id: int, payload: dict, user: dict | None = None, conn=None) -> dict:
    require_roles(user, ("Admin", "Staff"))
    data = _validate_item(payload)

    own_conn = conn is None
    connection = conn if conn is not None else get_connection()
    try:
        with connection.cursor() as cur:
            cur.execute(
                """
                SELECT hi.ItemID, hi.HandoverID, h.IsRenterSigned
                FROM Handover_Items hi
                JOIN Handovers h ON h.HandoverID = hi.HandoverID
                WHERE hi.ItemID = %s
                """,
                (item_id,),
            )
            row = cur.fetchone()
            if not row:
                raise LookupError(f"Không tìm thấy thiết bị #{item_id}.")
            if row["IsRenterSigned"]:
                raise ConflictError("Biên bản đã được khách ký, không thể sửa thiết bị (BR05).")

            cur.execute(
                """
                UPDATE Handover_Items
                SET ItemName = %s, ItemCondition = %s, Quantity = %s
                WHERE ItemID = %s
                """,
                (data["ItemName"], data["ItemCondition"], data["Quantity"], item_id),
            )
        connection.commit()
        return {
            "ItemID": int(item_id),
            "HandoverID": row["HandoverID"],
            "ItemName": data["ItemName"],
            "ItemCondition": data["ItemCondition"],
            "Quantity": data["Quantity"],
        }
    except Exception:
        connection.rollback()
        raise
    finally:
        if own_conn:
            connection.close()


def delete_handover_item(item_id: int, user: dict | None = None, conn=None) -> dict:
    require_roles(user, ("Admin", "Staff"))
    own_conn = conn is None
    connection = conn if conn is not None else get_connection()
    try:
        with connection.cursor() as cur:
            cur.execute(
                """
                SELECT hi.ItemID, hi.HandoverID, h.IsRenterSigned
                FROM Handover_Items hi
                JOIN Handovers h ON h.HandoverID = hi.HandoverID
                WHERE hi.ItemID = %s
                """,
                (item_id,),
            )
            row = cur.fetchone()
            if not row:
                raise LookupError(f"Không tìm thấy thiết bị #{item_id}.")
            if row["IsRenterSigned"]:
                raise ConflictError("Biên bản đã được khách ký, không thể xóa thiết bị (BR05).")

            cur.execute("DELETE FROM Handover_Items WHERE ItemID = %s", (item_id,))
        connection.commit()
        return {"deleted_item_id": int(item_id)}
    except Exception:
        connection.rollback()
        raise
    finally:
        if own_conn:
            connection.close()


def handle_get_items(params, query, body, user, headers):
    return get_handover_items(int(params["hid"]), user=user)


def handle_add_item(params, query, body, user, headers):
    return add_handover_item(int(params["hid"]), body, user=user)


def handle_update_item(params, query, body, user, headers):
    return update_handover_item(int(params["item_id"]), body, user=user)


def handle_delete_item(params, query, body, user, headers):
    return delete_handover_item(int(params["item_id"]), user=user)


ROUTES = [
    ("GET", "/api/handovers/{hid}/items", handle_get_items),
    ("POST", "/api/handovers/{hid}/items", handle_add_item),
    ("PUT", "/api/items/{item_id}", handle_update_item),
    ("DELETE", "/api/items/{item_id}", handle_delete_item),
]