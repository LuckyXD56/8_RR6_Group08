"""
Stub handler US07: Khách thuê xem và ký xác nhận biên bản bàn giao.
Phụ trách: Thepsoulivong Syvone (nhánh feature/us07-auth).
"""
"""US07: Người thuê xem và ký xác nhận biên bản bàn giao."""
from auth import require_roles, ForbiddenError
from db import get_connection
from server import ConflictError


def _valid_id(value):
    try:
        hid = int(value)
    except (TypeError, ValueError) as err:
        raise ValueError("Mã biên bản bàn giao không hợp lệ.") from err
    if hid <= 0:
        raise ValueError("Mã biên bản bàn giao không hợp lệ.")
    return hid


def get_handover_for_renter(handover_id, user, conn=None):
    renter = require_roles(user, ("Renter",))
    hid = _valid_id(handover_id)
    own_conn = conn is None
    connection = conn if conn is not None else get_connection()
    try:
        with connection.cursor() as cur:
            cur.execute("""SELECT h.HandoverID, h.ContractID, h.StaffID,
                s.FullName AS StaffName, h.HandoverDate, h.WaterMeter,
                h.ElectricMeter, h.IsRenterSigned, h.HandoverNotes, c.RenterID
                FROM Handovers h JOIN Contracts c ON c.ContractID=h.ContractID
                JOIN Users s ON s.UserID=h.StaffID WHERE h.HandoverID=%s""", (hid,))
            row = cur.fetchone()
            if not row:
                raise LookupError(f"Không tìm thấy biên bản bàn giao #{hid}.")
            if int(row["RenterID"]) != int(renter["UserID"]):
                raise ForbiddenError("Bạn không có quyền xem biên bản bàn giao này.")
            cur.execute("""SELECT ItemID, ItemName, ItemCondition, Quantity
                FROM Handover_Items WHERE HandoverID=%s ORDER BY ItemID""", (hid,))
            items = list(cur.fetchall())
            return {
                "handover_id": row["HandoverID"], "contract_id": row["ContractID"],
                "staff_name": row["StaffName"], "handover_date": row["HandoverDate"],
                "water_meter": row["WaterMeter"], "electric_meter": row["ElectricMeter"],
                "is_renter_signed": bool(row["IsRenterSigned"]),
                "handover_notes": row["HandoverNotes"],
                "items": [{"item_id": x["ItemID"], "item_name": x["ItemName"],
                           "item_condition": x["ItemCondition"], "quantity": x["Quantity"]}
                          for x in items],
            }
    finally:
        if own_conn:
            connection.close()


def sign_handover(handover_id, user, conn=None):
    renter = require_roles(user, ("Renter",))
    hid = _valid_id(handover_id)
    own_conn = conn is None
    connection = conn if conn is not None else get_connection()
    try:
        with connection.cursor() as cur:
            cur.execute("""SELECT h.HandoverID, h.IsRenterSigned, c.RenterID
                FROM Handovers h JOIN Contracts c ON c.ContractID=h.ContractID
                WHERE h.HandoverID=%s FOR UPDATE""", (hid,))
            row = cur.fetchone()
            if not row:
                raise LookupError(f"Không tìm thấy biên bản bàn giao #{hid}.")
            if int(row["RenterID"]) != int(renter["UserID"]):
                raise ForbiddenError("Bạn không có quyền ký biên bản bàn giao này.")
            if bool(row["IsRenterSigned"]):
                raise ConflictError("Biên bản bàn giao đã được ký trước đó.")
            cur.execute("UPDATE Handovers SET IsRenterSigned=TRUE WHERE HandoverID=%s AND IsRenterSigned=FALSE", (hid,))
            if cur.rowcount != 1:
                raise ConflictError("Biên bản bàn giao đã được ký trước đó.")
        connection.commit()
        return {"handover_id": hid, "is_renter_signed": True,
                "message": "Ký xác nhận biên bản bàn giao thành công."}
    except Exception:
        connection.rollback()
        raise
    finally:
        if own_conn:
            connection.close()


def handle_get_handover(params, query, body, user, headers):
    return get_handover_for_renter(params["hid"], user)


def handle_sign_handover(params, query, body, user, headers):
    return sign_handover(params["hid"], user)


ROUTES = [
    ("GET", "/api/handovers/{hid}", handle_get_handover),
    ("POST", "/api/handovers/{hid}/sign", handle_sign_handover),
]

"""US07: Người thuê xem và ký xác nhận biên bản bàn giao."""
from auth import require_roles, ForbiddenError
from db import get_connection
from server import ConflictError


def _valid_id(value):
    try:
        hid = int(value)
    except (TypeError, ValueError) as err:
        raise ValueError("Mã biên bản bàn giao không hợp lệ.") from err
    if hid <= 0:
        raise ValueError("Mã biên bản bàn giao không hợp lệ.")
    return hid


def get_handover_for_renter(handover_id, user, conn=None):
    renter = require_roles(user, ("Renter",))
    hid = _valid_id(handover_id)
    own_conn = conn is None
    connection = conn if conn is not None else get_connection()
    try:
        with connection.cursor() as cur:
            cur.execute("""SELECT h.HandoverID, h.ContractID, h.StaffID,
                s.FullName AS StaffName, h.HandoverDate, h.WaterMeter,
                h.ElectricMeter, h.IsRenterSigned, h.HandoverNotes, c.RenterID
                FROM Handovers h JOIN Contracts c ON c.ContractID=h.ContractID
                JOIN Users s ON s.UserID=h.StaffID WHERE h.HandoverID=%s""", (hid,))
            row = cur.fetchone()
            if not row:
                raise LookupError(f"Không tìm thấy biên bản bàn giao #{hid}.")
            if int(row["RenterID"]) != int(renter["UserID"]):
                raise ForbiddenError("Bạn không có quyền xem biên bản bàn giao này.")
            cur.execute("""SELECT ItemID, ItemName, ItemCondition, Quantity
                FROM Handover_Items WHERE HandoverID=%s ORDER BY ItemID""", (hid,))
            items = list(cur.fetchall())
            return {
                "handover_id": row["HandoverID"], "contract_id": row["ContractID"],
                "staff_name": row["StaffName"], "handover_date": row["HandoverDate"],
                "water_meter": row["WaterMeter"], "electric_meter": row["ElectricMeter"],
                "is_renter_signed": bool(row["IsRenterSigned"]),
                "handover_notes": row["HandoverNotes"],
                "items": [{"item_id": x["ItemID"], "item_name": x["ItemName"],
                           "item_condition": x["ItemCondition"], "quantity": x["Quantity"]}
                          for x in items],
            }
    finally:
        if own_conn:
            connection.close()


def sign_handover(handover_id, user, conn=None):
    renter = require_roles(user, ("Renter",))
    hid = _valid_id(handover_id)
    own_conn = conn is None
    connection = conn if conn is not None else get_connection()
    try:
        with connection.cursor() as cur:
            cur.execute("""SELECT h.HandoverID, h.IsRenterSigned, c.RenterID
                FROM Handovers h JOIN Contracts c ON c.ContractID=h.ContractID
                WHERE h.HandoverID=%s FOR UPDATE""", (hid,))
            row = cur.fetchone()
            if not row:
                raise LookupError(f"Không tìm thấy biên bản bàn giao #{hid}.")
            if int(row["RenterID"]) != int(renter["UserID"]):
                raise ForbiddenError("Bạn không có quyền ký biên bản bàn giao này.")
            if bool(row["IsRenterSigned"]):
                raise ConflictError("Biên bản bàn giao đã được ký trước đó.")
            cur.execute("UPDATE Handovers SET IsRenterSigned=TRUE WHERE HandoverID=%s AND IsRenterSigned=FALSE", (hid,))
            if cur.rowcount != 1:
                raise ConflictError("Biên bản bàn giao đã được ký trước đó.")
        connection.commit()
        return {"handover_id": hid, "is_renter_signed": True,
                "message": "Ký xác nhận biên bản bàn giao thành công."}
    except Exception:
        connection.rollback()
        raise
    finally:
        if own_conn:
            connection.close()


def handle_get_handover(params, query, body, user, headers):
    return get_handover_for_renter(params["hid"], user)


def handle_sign_handover(params, query, body, user, headers):
    return sign_handover(params["hid"], user)


ROUTES = [
    ("GET", "/api/handovers/{hid}", handle_get_handover),
    ("POST", "/api/handovers/{hid}/sign", handle_sign_handover),
]
