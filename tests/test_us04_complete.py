"""
Unit Test cho US04: Chuyển trạng thái hợp đồng Delivered -> Completed
Phụ trách: Phimmasone Khamphouvanh (MSSV: 3120224192)
"""

import unittest

from base import DEMO_RENTER_102, DEMO_STAFF, RR6BaseTestCase
from auth import ForbiddenError
from db import get_contract
from handlers.complete import complete_contract


class TestUS04CompleteContract(RR6BaseTestCase):
    """Kiểm thử chức năng US04 (Delivered -> Completed) trên MySQL."""

    def test_ut_us04_01_delivered_to_completed_success(self):
        """UT-US04-01: hợp đồng Delivered (505) chuyển sang Completed thành công."""
        st, body = self.http_request("POST", "/api/contracts/505/complete", user_id=99)
        self.assertEqual(st, 200)
        self.assertTrue(body["ok"])
        self.assertEqual(body["data"]["status"], "Completed")
        self.assertEqual(get_contract(505)["Status"], "Completed")

    def test_ut_us04_02_ongoing_skip_to_completed_rejected(self):
        """UT-US04-02: hợp đồng On-going (504) chuyển thẳng Completed bị từ chối, trạng thái giữ nguyên."""
        with self.assertRaises(ValueError) as ctx:
            complete_contract(504, DEMO_STAFF)
        self.assertIn("nhảy bước", str(ctx.exception))
        self.assertEqual(get_contract(504)["Status"], "On-going")

        st, body = self.http_request("POST", "/api/contracts/504/complete", user_id=99)
        self.assertEqual(st, 400)
        self.assertFalse(body["ok"])
        self.assertEqual(get_contract(504)["Status"], "On-going")

    def test_ut_us04_03_already_completed_rejected(self):
        """UT-US04-03: hợp đồng đã Completed (506) gọi lại bị từ chối."""
        with self.assertRaises(ValueError):
            complete_contract(506, DEMO_STAFF)
        st, body = self.http_request("POST", "/api/contracts/506/complete", user_id=1)
        self.assertEqual(st, 400)
        self.assertFalse(body["ok"])
        self.assertEqual(get_contract(506)["Status"], "Completed")

    def test_ut_us04_04_renter_forbidden(self):
        """UT-US04-04: người dùng vai trò Renter gọi chức năng bị từ chối (403)."""
        with self.assertRaises(ForbiddenError):
            complete_contract(505, DEMO_RENTER_102)

        st, body = self.http_request("POST", "/api/contracts/505/complete", user_id=102)
        self.assertEqual(st, 403)
        self.assertFalse(body["ok"])
        self.assertEqual(get_contract(505)["Status"], "Delivered")

    def test_ut_us04_05_contract_not_found(self):
        """UT-US04-05: mã hợp đồng không tồn tại (9999) báo không tìm thấy (404)."""
        with self.assertRaises(LookupError):
            complete_contract(9999, DEMO_STAFF)

        st, body = self.http_request("POST", "/api/contracts/9999/complete", user_id=99)
        self.assertEqual(st, 404)
        self.assertFalse(body["ok"])
        self.assertIn("Không tìm thấy", body["error"])

    def test_ut_us04_06_double_call_second_rejected(self):
        """UT-US04-06: gọi hai lần liên tiếp trên HĐ 505: lần hai bị từ chối, dữ liệu không đổi."""
        st1, body1 = self.http_request("POST", "/api/contracts/505/complete", user_id=99)
        self.assertEqual(st1, 200)
        self.assertEqual(body1["data"]["status"], "Completed")

        st2, body2 = self.http_request("POST", "/api/contracts/505/complete", user_id=99)
        self.assertEqual(st2, 400)
        self.assertFalse(body2["ok"])
        self.assertEqual(get_contract(505)["Status"], "Completed")


if __name__ == "__main__":
    unittest.main(verbosity=2)
