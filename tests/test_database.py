"""
Unit Test cho CSDL & dữ liệu mẫu (database/schema.sql, database/seed.sql)
Phụ trách: Phimmasone Khamphouvanh (MSSV: 3120224192)
"""

import unittest
import pymysql

from base import RR6BaseTestCase
from db import get_connection


class TestDatabaseSchemaAndSeed(RR6BaseTestCase):
    """Kiểm tra dữ liệu mẫu 6 tình huống và các ràng buộc khóa/UNIQUE trên MySQL."""

    def test_ut_db_01_seed_has_all_six_contract_scenarios(self):
        """UT-DB-01: dữ liệu mẫu có đủ 6 tình huống hợp đồng, người dùng và thanh toán như quy định."""
        conn = get_connection()
        try:
            with conn.cursor() as cur:
                # 1. Ít nhất 1 Admin, 1 Staff, 3 Renter
                cur.execute("SELECT Role, COUNT(*) AS cnt FROM Users GROUP BY Role;")
                role_counts = {r["Role"]: r["cnt"] for r in cur.fetchall()}
                self.assertGreaterEqual(role_counts.get("Admin", 0), 1)
                self.assertGreaterEqual(role_counts.get("Staff", 0), 1)
                self.assertGreaterEqual(role_counts.get("Renter", 0), 3)

                # 2. Ít nhất 3 phòng
                cur.execute("SELECT COUNT(*) AS cnt FROM Rooms;")
                self.assertGreaterEqual(cur.fetchone()["cnt"], 3)

                # 3. Đủ 6 tình huống hợp đồng:
                #    2 On-going chưa có biên bản, 1 On-going biên bản chưa ký,
                #    1 On-going biên bản đã ký, 1 Delivered đã ký, 1 Completed đã ký
                cur.execute(
                    """
                    SELECT cs.Status, h.HandoverID, h.IsRenterSigned
                    FROM Contracts c
                    JOIN Contract_Status cs ON cs.ContractID = c.ContractID
                    LEFT JOIN Handovers h   ON h.ContractID  = c.ContractID
                    ORDER BY c.ContractID ASC;
                    """
                )
                rows = cur.fetchall()
                self.assertEqual(len(rows), 6)

                ongoing_no_ho = [r for r in rows if r["Status"] == "On-going" and r["HandoverID"] is None]
                ongoing_unsigned = [
                    r for r in rows if r["Status"] == "On-going" and r["HandoverID"] is not None and not r["IsRenterSigned"]
                ]
                ongoing_signed = [
                    r for r in rows if r["Status"] == "On-going" and r["HandoverID"] is not None and r["IsRenterSigned"]
                ]
                delivered_signed = [
                    r for r in rows if r["Status"] == "Delivered" and r["HandoverID"] is not None and r["IsRenterSigned"]
                ]
                completed_signed = [
                    r for r in rows if r["Status"] == "Completed" and r["HandoverID"] is not None and r["IsRenterSigned"]
                ]

                self.assertEqual(len(ongoing_no_ho), 2)
                self.assertEqual(len(ongoing_unsigned), 1)
                self.assertEqual(len(ongoing_signed), 1)
                self.assertEqual(len(delivered_signed), 1)
                self.assertEqual(len(completed_signed), 1)

                # 4. Mỗi hợp đồng có ít nhất 1 khoản thanh toán
                cur.execute(
                    """
                    SELECT c.ContractID, COUNT(p.PaymentID) AS pay_cnt
                    FROM Contracts c
                    LEFT JOIN Payments p ON p.ContractID = c.ContractID
                    GROUP BY c.ContractID;
                    """
                )
                for row in cur.fetchall():
                    self.assertGreaterEqual(row["pay_cnt"], 1)
        finally:
            conn.close()

    def test_ut_db_02_handover_contract_unique_constraint(self):
        """UT-DB-02: thêm biên bản thứ hai cho cùng một hợp đồng bị CSDL từ chối (UNIQUE)."""
        conn = get_connection()
        try:
            with conn.cursor() as cur:
                # Hợp đồng 503 đã có biên bản #1 trong seed.sql
                with self.assertRaises(pymysql.IntegrityError):
                    cur.execute(
                        """
                        INSERT INTO Handovers
                            (ContractID, StaffID, HandoverDate, WaterMeter, ElectricMeter, IsRenterSigned, HandoverNotes)
                        VALUES (503, 99, '2026-12-05 10:00:00', 90.0, 1500.0, FALSE, 'Biên bản trùng');
                        """
                    )
        finally:
            conn.rollback()
            conn.close()


if __name__ == "__main__":
    unittest.main(verbosity=2)
