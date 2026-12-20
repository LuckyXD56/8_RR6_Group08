import json
import os
import re
import sys

BACKEND_DIR = os.path.abspath(os.path.join(os.path.dirname(__file__), ".."))
if BACKEND_DIR not in sys.path:
    sys.path.insert(0, BACKEND_DIR)

import auth  # noqa: E402
import db    # noqa: E402


def get_contract_detail(contract_id: int, conn=None):
    contract = db.get_contract(contract_id, conn=conn)
    if not contract:
        return None, (404, f"Không tìm thấy hợp đồng mã {contract_id}.")

    handover = db.get_handover_by_contract(contract_id, conn=conn)

    own_conn = conn is None
    connection = conn if conn is not None else db.get_connection()
    try:
        with connection.cursor() as cur:
            cur.execute(
                """
                SELECT PaymentID, ContractID, Amount, PaymentDate, PaymentStatus, PaymentNote
                FROM Payments
                WHERE ContractID = %s
                ORDER BY PaymentID ASC
                """,
                (contract_id,),
            )
            payments = cur.fetchall()
    finally:
        if own_conn:
            connection.close()

    return {
        "contract_id": contract["ContractID"],
        "status": contract["Status"],
        "contract": contract,
        "payments": payments or [],
        "handover": handover,
    }, None


def handle_get_contract_detail(handler, conn, contract_id: int):
    user = auth.get_current_user(handler.headers, conn=conn)
    try:
        auth.require_roles(user, ("Admin", "Staff"))
    except auth.AuthError as err:
        return handler.send_json(False, error=str(err), status=401)
    except auth.ForbiddenError as err:
        return handler.send_json(False, error=str(err), status=403)

    data, err = get_contract_detail(contract_id, conn=conn)
    if err:
        return handler.send_json(False, error=err[1], status=err[0])

    return handler.send_json(True, data=data, status=200)


def handle_get_contract_detail_from_match(handler, conn, match):
    return handle_get_contract_detail(handler, conn, int(match.group("contract_id")))


ROUTES = [
    ("GET", "/api/contracts/{contract_id}", handle_get_contract_detail),
]