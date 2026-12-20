"""Unit Test US07: Người thuê xem và ký biên bản bàn giao – Syvone."""
from tests.base import (DEMO_ADMIN, DEMO_RENTER_101, DEMO_RENTER_103,
                        DEMO_STAFF, RR6BaseTestCase)


class TestUS07HandoverSign(RR6BaseTestCase):
    def test_ut_us07_01_renter_views_own_handover(self):
        status, body = self.http_request("GET", "/api/handovers/1", user_id=103)
        self.assertEqual(status, 200)
        self.assertTrue(body["ok"])
        self.assertEqual(body["data"]["handover_id"], 1)
        self.assertFalse(body["data"]["is_renter_signed"])
        self.assertGreaterEqual(len(body["data"]["items"]), 1)

    def test_ut_us07_02_renter_cannot_view_another_renters_handover(self):
        status, body = self.http_request("GET", "/api/handovers/1", user_id=101)
        self.assertEqual(status, 403)
        self.assertFalse(body["ok"])

    def test_ut_us07_03_renter_signs_own_handover(self):
        status, body = self.http_request("POST", "/api/handovers/1/sign", body={}, user_id=103)
        self.assertEqual(status, 200)
        self.assertTrue(body["ok"])
        self.assertTrue(body["data"]["is_renter_signed"])

    def test_ut_us07_04_already_signed_handover_cannot_be_signed_again(self):
        status, body = self.http_request("POST", "/api/handovers/2/sign", body={}, user_id=101)
        self.assertEqual(status, 409)
        self.assertFalse(body["ok"])

    def test_ut_us07_05_admin_and_staff_cannot_sign_for_renter(self):
        for uid in (DEMO_ADMIN["UserID"], DEMO_STAFF["UserID"]):
            status, body = self.http_request("POST", "/api/handovers/1/sign", body={}, user_id=uid)
            self.assertEqual(status, 403)
            self.assertFalse(body["ok"])

    def test_ut_us07_06_handover_not_found(self):
        status, body = self.http_request("GET", "/api/handovers/999999", user_id=103)
        self.assertEqual(status, 404)
        self.assertFalse(body["ok"])

    def test_ut_us07_07_renter_cannot_sign_another_renters_handover(self):
        status, body = self.http_request("POST", "/api/handovers/1/sign", body={}, user_id=101)
        self.assertEqual(status, 403)
        self.assertFalse(body["ok"])

    def test_ut_us07_08_missing_login_is_rejected(self):
        status, body = self.http_request("GET", "/api/handovers/1")
        self.assertEqual(status, 401)
        self.assertFalse(body["ok"])


if __name__ == "__main__":
    import unittest
    unittest.main(verbosity=2)
"""Unit Test US07: Người thuê xem và ký biên bản bàn giao – Syvone."""
from tests.base import (DEMO_ADMIN, DEMO_RENTER_101, DEMO_RENTER_103,
                        DEMO_STAFF, RR6BaseTestCase)


class TestUS07HandoverSign(RR6BaseTestCase):
    def test_ut_us07_01_renter_views_own_handover(self):
        status, body = self.http_request("GET", "/api/handovers/1", user_id=103)
        self.assertEqual(status, 200)
        self.assertTrue(body["ok"])
        self.assertEqual(body["data"]["handover_id"], 1)
        self.assertFalse(body["data"]["is_renter_signed"])
        self.assertGreaterEqual(len(body["data"]["items"]), 1)

    def test_ut_us07_02_renter_cannot_view_another_renters_handover(self):
        status, body = self.http_request("GET", "/api/handovers/1", user_id=101)
        self.assertEqual(status, 403)
        self.assertFalse(body["ok"])

    def test_ut_us07_03_renter_signs_own_handover(self):
        status, body = self.http_request("POST", "/api/handovers/1/sign", body={}, user_id=103)
        self.assertEqual(status, 200)
        self.assertTrue(body["ok"])
        self.assertTrue(body["data"]["is_renter_signed"])

    def test_ut_us07_04_already_signed_handover_cannot_be_signed_again(self):
        status, body = self.http_request("POST", "/api/handovers/2/sign", body={}, user_id=101)
        self.assertEqual(status, 409)
        self.assertFalse(body["ok"])

    def test_ut_us07_05_admin_and_staff_cannot_sign_for_renter(self):
        for uid in (DEMO_ADMIN["UserID"], DEMO_STAFF["UserID"]):
            status, body = self.http_request("POST", "/api/handovers/1/sign", body={}, user_id=uid)
            self.assertEqual(status, 403)
            self.assertFalse(body["ok"])

    def test_ut_us07_06_handover_not_found(self):
        status, body = self.http_request("GET", "/api/handovers/999999", user_id=103)
        self.assertEqual(status, 404)
        self.assertFalse(body["ok"])

    def test_ut_us07_07_renter_cannot_sign_another_renters_handover(self):
        status, body = self.http_request("POST", "/api/handovers/1/sign", body={}, user_id=101)
        self.assertEqual(status, 403)
        self.assertFalse(body["ok"])

    def test_ut_us07_08_missing_login_is_rejected(self):
        status, body = self.http_request("GET", "/api/handovers/1")
        self.assertEqual(status, 401)
        self.assertFalse(body["ok"])


if __name__ == "__main__":
    import unittest
    unittest.main(verbosity=2)
