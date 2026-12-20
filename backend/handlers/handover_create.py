import json
import os
import re
import sys

BACKEND_DIR = os.path.abspath(os.path.join(os.path.dirname(__file__), ".."))
if BACKEND_DIR not in sys.path:
    sys.path.insert(0, BACKEND_DIR)

import auth  # noqa: E402
import db    # noqa: E402


def create_handover(contract_id: int, staff_id: int, payload: dict, conn=None):
    contract = db.get_contract(contract_id, conn=conn)
    if not contract:
        return None, (404, f"Không tìm thấy hợp đồng mã {contract_id}.")

    if contract.get("Status") != "On-going":
        return None, (409, "Chỉ được lập biên bản cho hợp đồng đang On-going (BR03).")

    if db.get_handover_by_contract(contract_id, conn=conn):
        return None, (409, "Hợp đồng này đã có biên bản bàn giao (BR02).")

    handover_date = str(payload.get("handover_date") or "").strip()
    if not handover_date:
        return None, (400, "Ngày bàn giao không được để trống.")

    try:
        water_meter = float(payload.get("water_meter"))
        electric_meter = float(payload.get("electric_meter"))
    except (TypeError, ValueError):
        return None, (400, "Chỉ số nước và chỉ số điện phải là số hợp lệ.")

    if water_meter < 0 or electric_meter < 0:
        return None, (400, "Chỉ số nước và chỉ số điện không được âm.")

    notes = str(payload.get("handover_notes") or payload.get("notes") or "").strip()

    own_conn = conn is None
    connection = conn if conn is not None else db.get_connection()
    try:
        with connection.cursor() as cur:
            cur.execute(
                """
                INSERT INTO Handovers (
                    ContractID, StaffID, HandoverDate, WaterMeter, ElectricMeter, IsRenterSigned, HandoverNotes
                )
                VALUES (%s, %s, %s, %s, %s, FALSE, %s)
                """,
                (contract_id, staff_id, handover_date, water_meter, electric_meter, notes),
            )
            handover_id = cur.lastrowid
        if own_conn:
            connection.commit()
    except Exception as err:
        if own_conn:
            connection.rollback()
        if getattr(err, "args", [None])[0] == 1062:
            return None, (409, "Hợp đồng này đã có biên bản bàn giao (BR02).")
        raise
    finally:
        if own_conn:
            connection.close()

    return db.get_handover(handover_id, conn=conn), None


def handle_create_handover(handler, conn, contract_id: int):
    user = auth.get_current_user(handler.headers, conn=conn)
    try:
        auth.require_roles(user, ("Admin", "Staff"))
    except auth.AuthError as err:
        return handler.send_json(False, error=str(err), status=401)
    except auth.ForbiddenError as err:
        return handler.send_json(False, error=str(err), status=403)

    try:
        length = int(handler.headers.get("Content-Length", 0))
        raw = handler.rfile.read(length).decode("utf-8") if length > 0 else "{}"
        payload = json.loads(raw)
    except (ValueError, json.JSONDecodeError):
        return handler.send_json(False, error="Dữ liệu JSON không hợp lệ.", status=400)

    if not isinstance(payload, dict):
        return handler.send_json(False, error="Payload phải là đối tượng JSON.", status=400)

    data, err = create_handover(contract_id, user["UserID"], payload, conn=conn)
    if err:
        return handler.send_json(False, error=err[1], status=err[0])

    return handler.send_json(True, data=data, status=200)


def handle_create_handover_from_match(handler, conn, match):
    return handle_create_handover(handler, conn, int(match.group("contract_id")))


ROUTES = [
    ("POST", "/api/contracts/{contract_id}/handover", handle_create_handover),
]
