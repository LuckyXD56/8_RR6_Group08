# Stub unit test US01: Danh sách hợp đồng – Phụ trách: Lê Thị Mỹ Châu
"""
Unit Test cho US01 (Danh sách hợp đồng & lọc theo trạng thái)
Phụ trách: Lê Thị Mỹ Châu (MSSV: 3120224016)
"""

import unittest
from tests.base import DEMO_ADMIN, DEMO_RENTER_101, DEMO_STAFF, RR6BaseTestCase


class TestUS01ContractsList(RR6BaseTestCase):
    def test_ut_us01_01_filter_ongoing(self):
        """UT-US01-01: Lọc On-going chỉ trả hợp đồng On-going."""
        status, body = self.http_request("GET", "/api/contracts?status=On-going", user_id=DEMO_STAFF["UserID"])
        self.assertEqual(status, 200)
        self.assertTrue(body["ok"])
        self.assertGreater(len(body["data"]), 0)
        self.assertTrue(all(row["Status"] == "On-going" for row in body["data"]))

    def test_ut_us01_02_filter_completed(self):
        """UT-US01-02: Lọc Completed chỉ trả hợp đồng Completed."""
        status, body = self.http_request("GET", "/api/contracts?status=Completed", user_id=DEMO_ADMIN["UserID"])
        self.assertEqual(status, 200)
        self.assertTrue(body["ok"])
        self.assertGreater(len(body["data"]), 0)
        self.assertTrue(all(row["Status"] == "Completed" for row in body["data"]))

    def test_ut_us01_03_no_filter_returns_all_six(self):
        """UT-US01-03: Không lọc trả đủ 6 hợp đồng của dữ liệu mẫu."""
        status, body = self.http_request("GET", "/api/contracts", user_id=DEMO_ADMIN["UserID"])
        self.assertEqual(status, 200)
        self.assertTrue(body["ok"])
        self.assertEqual(len(body["data"]), 6)

    def test_ut_us01_04_invalid_status(self):
        """UT-US01-04: Trạng thái không hợp lệ báo lỗi 400."""
        status, body = self.http_request("GET", "/api/contracts?status=Cancelled", user_id=DEMO_STAFF["UserID"])
        self.assertEqual(status, 400)
        self.assertFalse(body["ok"])

    def test_ut_us01_05_renter_denied(self):
        """UT-US01-05: Renter gọi bị từ chối 403."""
        status, body = self.http_request("GET", "/api/contracts", user_id=DEMO_RENTER_101["UserID"])
        self.assertEqual(status, 403)
        self.assertFalse(body["ok"])


if __name__ == "__main__":
    unittest.main(verbosity=2)