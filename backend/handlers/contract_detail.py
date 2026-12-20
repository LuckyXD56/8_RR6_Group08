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


def handle_get_contract_detail(params, query, body, user, headers):
    auth.require_roles(user, ("Admin", "Staff"))

    raw_id = params.get("contract_id")
    try:
        contract_id = int(raw_id)
    except (TypeError, ValueError) as err:
        raise ValueError("Mã hợp đồng không hợp lệ.") from err

    data, err = get_contract_detail(contract_id)
    if err:
        status_code, message = err
        if status_code == 404:
            raise LookupError(message)
        raise ValueError(message)

    return data


ROUTES = [
    ("GET", "/api/contracts/{contract_id}", handle_get_contract_detail),
]