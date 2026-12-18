# Stub unit test US06: Thiết bị trong biên bản – Phụ trách: Lê Thị Mỹ Châu
"""
Unit Test cho US06 (Quản lý nội thất, thiết bị trong biên bản bàn giao)
Phụ trách: Lê Thị Mỹ Châu (MSSV: 3120224016)
"""

import unittest
import db
from tests.base import DEMO_ADMIN, DEMO_RENTER_101, DEMO_STAFF, RR6BaseTestCase


class TestUS06HandoverItems(RR6BaseTestCase):
    def _get_handover_id(self, is_signed: bool) -> int | None:
        conn = db.get_connection()
        try:
            with conn.cursor() as cur:
                cur.execute(
                    "SELECT HandoverID FROM Handovers WHERE IsRenterSigned = %s LIMIT 1",
                    (1 if is_signed else 0,),
                )
                row = cur.fetchone()
                return row["HandoverID"] if row else None
        finally:
            conn.close()

    def test_ut_us06_01_add_valid_item_unsigned(self):
        """UT-US06-01: Thêm thiết bị hợp lệ vào biên bản chưa ký thành công."""
        hid = self._get_handover_id(False)
        status, body = self.http_request(
            "POST",
            f"/api/handovers/{hid}/items",
            body={"item_name": "Quạt trần", "item_condition": "Tốt", "quantity": 2},
            user_id=DEMO_STAFF["UserID"],
        )
        self.assertEqual(status, 201)
        self.assertTrue(body["ok"])
        self.assertEqual(body["data"]["ItemName"], "Quạt trần")
        self.assertEqual(body["data"]["Quantity"], 2)

    def test_ut_us06_02_invalid_quantity(self):
        """UT-US06-02: Số lượng bằng 0 hoặc âm bị từ chối."""
        hid = self._get_handover_id(False)
        for qty in (0, -2):
            status, body = self.http_request(
                "POST",
                f"/api/handovers/{hid}/items",
                body={"item_name": "Bàn học", "item_condition": "Mới", "quantity": qty},
                user_id=DEMO_STAFF["UserID"],
            )
            self.assertEqual(status, 400)
            self.assertFalse(body["ok"])

    def test_ut_us06_03_empty_name_or_condition(self):
        """UT-US06-03: Tên hoặc tình trạng để trống bị từ chối."""
        hid = self._get_handover_id(False)
        st1, _ = self.http_request(
            "POST",
            f"/api/handovers/{hid}/items",
            body={"item_name": "   ", "item_condition": "Tốt", "quantity": 1},
            user_id=DEMO_STAFF["UserID"],
        )
        st2, _ = self.http_request(
            "POST",
            f"/api/handovers/{hid}/items",
            body={"item_name": "Ghế gỗ", "item_condition": "", "quantity": 1},
            user_id=DEMO_STAFF["UserID"],
        )
        self.assertEqual(st1, 400)
        self.assertEqual(st2, 400)

    def test_ut_us06_04_update_and_delete_unsigned(self):
        """UT-US06-04: Sửa và xóa thiết bị trên biên bản chưa ký thành công."""
        hid = self._get_handover_id(False)
        _, added = self.http_request(
            "POST",
            f"/api/handovers/{hid}/items",
            body={"item_name": "Đèn ngủ", "item_condition": "Mới", "quantity": 1},
            user_id=DEMO_ADMIN["UserID"],
        )
        item_id = added["data"]["ItemID"]

        up_status, up_body = self.http_request(
            "PUT",
            f"/api/items/{item_id}",
            body={"item_name": "Đèn bàn", "item_condition": "Tốt", "quantity": 2},
            user_id=DEMO_ADMIN["UserID"],
        )
        self.assertEqual(up_status, 200)
        self.assertEqual(up_body["data"]["ItemName"], "Đèn bàn")

        del_status, del_body = self.http_request(
            "DELETE",
            f"/api/items/{item_id}",
            user_id=DEMO_ADMIN["UserID"],
        )
        self.assertEqual(del_status, 200)
        self.assertEqual(del_body["data"]["deleted_item_id"], item_id)

    def test_ut_us06_05_block_when_signed(self):
        """UT-US06-05: Thêm thiết bị trên biên bản đã ký bị từ chối (BR05)."""
        signed_hid = self._get_handover_id(True)
        status, body = self.http_request(
            "POST",
            f"/api/handovers/{signed_hid}/items",
            body={"item_name": "Tủ lạnh", "item_condition": "Tốt", "quantity": 1},
            user_id=DEMO_ADMIN["UserID"],
        )
        self.assertEqual(status, 409)
        self.assertFalse(body["ok"])

    def test_ut_us06_06_handover_not_found(self):
        """UT-US06-06: Biên bản không tồn tại báo 404."""
        status, body = self.http_request(
            "POST",
            "/api/handovers/999999/items",
            body={"item_name": "Tivi", "item_condition": "Tốt", "quantity": 1},
            user_id=DEMO_STAFF["UserID"],
        )
        self.assertEqual(status, 404)
        self.assertFalse(body["ok"])

    def test_ut_us06_07_renter_denied(self):
        """UT-US06-07: Renter thao tác bị từ chối 403."""
        hid = self._get_handover_id(False)
        status, body = self.http_request(
            "POST",
            f"/api/handovers/{hid}/items",
            body={"item_name": "Nệm", "item_condition": "Tốt", "quantity": 1},
            user_id=DEMO_RENTER_101["UserID"],
        )
        self.assertEqual(status, 403)
        self.assertFalse(body["ok"])


if __name__ == "__main__":
    unittest.main(verbosity=2)