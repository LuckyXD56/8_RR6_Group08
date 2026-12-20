from backend.handlers.handover_create import create_handover
from tests.base import DEMO_RENTER_101, DEMO_STAFF, RR6BaseTestCase


class TestUS05HandoverCreate(RR6BaseTestCase):
    def _payload(self, **overrides):
        base = {
            "handover_date": "2026-12-20 10:00:00",
            "water_meter": 100.0,
            "electric_meter": 300.0,
            "handover_notes": "Bàn giao đủ",
        }
        base.update(overrides)
        return base

    def test_ut_us05_01_create_success(self):
        status, body = self.http_request("POST", "/api/contracts/501/handover", body=self._payload(), user_id=DEMO_STAFF["UserID"])
        self.assertEqual(status, 200)
        self.assertFalse(body["data"]["IsRenterSigned"])

    def test_ut_us05_02_duplicate_handover(self):
        data, err = create_handover(503, DEMO_STAFF["UserID"], self._payload())
        self.assertIsNone(data)
        self.assertEqual(err[0], 409)

    def test_ut_us05_03_negative_meter(self):
        _, err = create_handover(501, DEMO_STAFF["UserID"], self._payload(water_meter=-1))
        self.assertEqual(err[0], 400)

    def test_ut_us05_04_missing_date(self):
        _, err = create_handover(501, DEMO_STAFF["UserID"], self._payload(handover_date=""))
        self.assertEqual(err[0], 400)

    def test_ut_us05_05_non_ongoing_contract(self):
        _, err = create_handover(505, DEMO_STAFF["UserID"], self._payload())
        self.assertEqual(err[0], 409)

    def test_ut_us05_06_not_found(self):
        _, err = create_handover(9999, DEMO_STAFF["UserID"], self._payload())
        self.assertEqual(err[0], 404)

    def test_ut_us05_07_renter_forbidden(self):
        status, _ = self.http_request("POST", "/api/contracts/501/handover", body=self._payload(), user_id=DEMO_RENTER_101["UserID"])
        self.assertEqual(status, 403)
