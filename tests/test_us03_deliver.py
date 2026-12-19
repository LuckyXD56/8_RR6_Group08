"""Unit Test cho US03 – Chuyển trạng thái hợp đồng sang Delivered."""
**Người tổng hợp:** Bounsavath Ameena
from base import RR6BaseTestCase
import db


class TestUS03Deliver(RR6BaseTestCase):

    def test_01_deliver_success_when_renter_signed(self):
        """UT-US03-01: On-going + có biên bản + renter đã ký -> 200."""
        status, payload = self.http_request(
            "POST", "/api/contracts/504/deliver", user_id=99
        )

        self.assertEqual(status, 200)
        self.assertTrue(payload["ok"])
        self.assertEqual(payload["data"]["Status"], "Delivered")

        conn = db.get_connection()
        try:
            with conn.cursor() as cur:
                cur.execute(
                    "SELECT Status FROM Contract_Status WHERE ContractID = 504"
                )
                row = cur.fetchone()
            self.assertEqual(row["Status"], "Delivered")
        finally:
            conn.close()

    def test_02_reject_when_handover_missing(self):
        """UT-US03-02: Chưa có biên bản bàn giao -> 409."""
        status, payload = self.http_request(
            "POST", "/api/contracts/501/deliver", user_id=99
        )

        self.assertEqual(status, 409)
        self.assertFalse(payload["ok"])
        self.assertIn("biên bản bàn giao", payload["error"].lower())

    def test_03_reject_when_renter_has_not_signed(self):
        """UT-US03-03: Có biên bản nhưng renter chưa ký -> 409."""
        status, payload = self.http_request(
            "POST", "/api/contracts/503/deliver", user_id=99
        )

        self.assertEqual(status, 409)
        self.assertFalse(payload["ok"])
        self.assertIn("chưa ký", payload["error"].lower())

    def test_04_reject_delivered_and_completed_contracts(self):
        """UT-US03-04: Hợp đồng Delivered hoặc Completed -> 409."""
        for contract_id in (505, 506):
            with self.subTest(contract_id=contract_id):
                status, payload = self.http_request(
                    "POST",
                    f"/api/contracts/{contract_id}/deliver",
                    user_id=99,
                )

                self.assertEqual(status, 409)
                self.assertFalse(payload["ok"])

    def test_05_renter_is_forbidden(self):
        """UT-US03-05: Renter gọi chức năng chuyển trạng thái -> 403."""
        status, payload = self.http_request(
            "POST", "/api/contracts/504/deliver", user_id=101
        )

        self.assertEqual(status, 403)
        self.assertFalse(payload["ok"])

    def test_06_contract_not_found(self):
        """UT-US03-06: Không tồn tại Contract ID -> 404."""
        status, payload = self.http_request(
            "POST", "/api/contracts/999/deliver", user_id=99
        )

        self.assertEqual(status, 404)
        self.assertFalse(payload["ok"])

    def test_07_repeated_delivery_is_rejected(self):
        """UT-US03-07: Gọi chuyển trạng thái hai lần -> lần hai bị từ chối."""
        first_status, first_payload = self.http_request(
            "POST", "/api/contracts/504/deliver", user_id=99
        )

        self.assertEqual(first_status, 200)
        self.assertTrue(first_payload["ok"])

        second_status, second_payload = self.http_request(
            "POST", "/api/contracts/504/deliver", user_id=99
        )

        self.assertEqual(second_status, 409)
        self.assertFalse(second_payload["ok"])

        conn = db.get_connection()
        try:
            with conn.cursor() as cur:
                cur.execute(
                    "SELECT Status FROM Contract_Status WHERE ContractID = 504"
                )
                row = cur.fetchone()
            self.assertEqual(row["Status"], "Delivered")
        finally:
            conn.close()


if __name__ == "__main__":
    import unittest
    unittest.main()
