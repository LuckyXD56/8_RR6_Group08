from backend.handlers.contract_detail import get_contract_detail
from tests.base import DEMO_ADMIN, DEMO_RENTER_101, RR6BaseTestCase


class TestUS02ContractDetail(RR6BaseTestCase):
    def test_ut_us02_01_detail_full_info(self):
        status, body = self.http_request("GET", "/api/contracts/501", user_id=DEMO_ADMIN["UserID"])
        self.assertEqual(status, 200)
        self.assertTrue(body.get("ok"))
        self.assertIn("contract", body["data"])
        self.assertIn("payments", body["data"])

    def test_ut_us02_02_contract_with_handover(self):
        data, err = get_contract_detail(503)
        self.assertIsNone(err)
        self.assertIsNotNone(data["handover"])

    def test_ut_us02_03_contract_without_handover(self):
        data, err = get_contract_detail(501)
        self.assertIsNone(err)
        self.assertIsNone(data["handover"])

    def test_ut_us02_04_not_found(self):
        status, _ = self.http_request("GET", "/api/contracts/9999", user_id=DEMO_ADMIN["UserID"])
        self.assertEqual(status, 404)

    def test_ut_us02_05_renter_forbidden(self):
        status, _ = self.http_request("GET", "/api/contracts/501", user_id=DEMO_RENTER_101["UserID"])
        self.assertEqual(status, 403)
