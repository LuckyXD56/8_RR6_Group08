"""
Bộ Unit Test cho US01 & US02 – Phân hệ RR6: Xem hàng & Giao nhận (Nhóm 08)
Phụ trách: Phimmasone Khamphouvanh (MSSV: 3120224192)

Chạy kiểm thử trên cơ sở dữ liệu MySQL riêng (`rr6_group08_test`) bằng cách nạp
trực tiếp từ `database/01_schema.sql` và `database/02_seed_data.sql`.
"""

import json
import os
import sys
import threading
import unittest
import urllib.error
import urllib.request
from http.server import ThreadingHTTPServer

import pymysql
from pymysql.constants import CLIENT

CURRENT_DIR = os.path.dirname(os.path.abspath(__file__))
PROJECT_ROOT = os.path.abspath(os.path.join(CURRENT_DIR, ".."))
SRC_DIR = os.path.join(PROJECT_ROOT, "src")
DB_DIR = os.path.join(PROJECT_ROOT, "database")

if SRC_DIR not in sys.path:
    sys.path.insert(0, SRC_DIR)

import db  # noqa: E402
from app import RR6Handler  # noqa: E402
from contract_service import get_contract_by_id, list_contracts  # noqa: E402

TEST_DB_NAME = os.environ.get("RR6_TEST_MYSQL_DB", "rr6_group08_test")


def _load_sql_for_test_db(filename: str) -> str:
    path = os.path.join(DB_DIR, filename)
    with open(path, "r", encoding="utf-8") as f:
        sql = f.read()
    return sql.replace("rr6_group08", TEST_DB_NAME)


class TestUS01US02Contracts(unittest.TestCase):
    """Kiểm thử đơn vị chức năng Xem hàng (US01, US02) trên MySQL."""

    @classmethod
    def setUpClass(cls):
        cls._orig_env_db = os.environ.get("RR6_MYSQL_DB")
        os.environ["RR6_MYSQL_DB"] = TEST_DB_NAME
        cfg = db.get_db_config()

        # Tạo CSDL test riêng và nạp schema + dữ liệu mẫu từ SQL script
        cls._admin_conn = pymysql.connect(
            host=cfg["host"],
            port=cfg["port"],
            user=cfg["user"],
            password=cfg["password"],
            charset=cfg["charset"],
            client_flag=CLIENT.MULTI_STATEMENTS,
            autocommit=True,
        )
        with cls._admin_conn.cursor() as cur:
            cur.execute(_load_sql_for_test_db("01_schema.sql"))

        # Khởi chạy HTTP server test cục bộ
        cls.server = ThreadingHTTPServer(("127.0.0.1", 0), RR6Handler)
        cls.port = cls.server.server_address[1]
        cls.base_url = f"http://127.0.0.1:{cls.port}"
        cls.thread = threading.Thread(target=cls.server.serve_forever, daemon=True)
        cls.thread.start()

    @classmethod
    def tearDownClass(cls):
        cls.server.shutdown()
        cls.server.server_close()
        with cls._admin_conn.cursor() as cur:
            cur.execute(f"DROP DATABASE IF EXISTS {TEST_DB_NAME};")
        cls._admin_conn.close()
        if cls._orig_env_db is None:
            os.environ.pop("RR6_MYSQL_DB", None)
        else:
            os.environ["RR6_MYSQL_DB"] = cls._orig_env_db

    def setUp(self):
        with self._admin_conn.cursor() as cur:
            cur.execute(_load_sql_for_test_db("02_seed_data.sql"))

    def _http_get(self, path: str):
        req = urllib.request.Request(self.base_url + path, method="GET")
        try:
            with urllib.request.urlopen(req) as resp:
                return resp.status, json.loads(resp.read().decode("utf-8"))
        except urllib.error.HTTPError as err:
            with err:
                return err.code, json.loads(err.read().decode("utf-8"))

    # ---------------------------------------------------------------
    # US01: Danh sách hợp đồng & lọc theo trạng thái
    # ---------------------------------------------------------------
    def test_ut_us01_01_filter_by_status(self):
        """UT-US01-01: Lọc On-going chỉ trả On-going; Delivered/Completed tương ứng."""
        ongoing = list_contracts("On-going")
        self.assertEqual([c["ContractID"] for c in ongoing], [501, 502, 503, 504])
        self.assertTrue(all(c["Status"] == "On-going" for c in ongoing))

        delivered = list_contracts("Delivered")
        self.assertEqual([c["ContractID"] for c in delivered], [505])
        self.assertTrue(all(c["Status"] == "Delivered" for c in delivered))

        completed = list_contracts("Completed")
        self.assertEqual([c["ContractID"] for c in completed], [506])
        self.assertTrue(all(c["Status"] == "Completed" for c in completed))

    def test_ut_us01_02_no_filter_returns_all(self):
        """UT-US01-02: Không lọc trả về đầy đủ cả 6 hợp đồng mẫu."""
        all_contracts = list_contracts(None)
        self.assertEqual(len(all_contracts), 6)
        self.assertEqual([c["ContractID"] for c in all_contracts], [501, 502, 503, 504, 505, 506])

    def test_ut_us01_03_empty_status_returns_empty_list(self):
        """UT-US01-03: Trạng thái không có hợp đồng nào trả danh sách rỗng [], không lỗi."""
        conn = db.get_connection()
        try:
            with conn.cursor() as cur:
                cur.execute("DELETE FROM Handover_Items WHERE HandoverID = 3;")
                cur.execute("DELETE FROM Handovers WHERE ContractID = 505;")
                cur.execute("DELETE FROM Contract_Status WHERE ContractID = 505;")
                cur.execute("DELETE FROM Payments WHERE ContractID = 505;")
                cur.execute("DELETE FROM Contracts WHERE ContractID = 505;")
            conn.commit()
        finally:
            conn.close()

        delivered = list_contracts("Delivered")
        self.assertEqual(delivered, [])

    def test_ut_us01_04_invalid_status_raises_error(self):
        """UT-US01-04: Truyền trạng thái không hợp lệ bị từ chối bằng ValueError."""
        with self.assertRaises(ValueError):
            list_contracts("InvalidStatus")

    # ---------------------------------------------------------------
    # US02: Chi tiết hợp đồng & hàm dùng chung get_contract_by_id
    # ---------------------------------------------------------------
    def test_ut_us02_01_valid_contract_detail(self):
        """UT-US02-01: Chi tiết hợp đồng 504 đủ tên khách thuê, phòng, trạng thái, thanh toán, biên bản."""
        detail = get_contract_by_id(504)
        self.assertIsNotNone(detail)
        self.assertEqual(detail["ContractID"], 504)
        self.assertEqual(detail["Status"], "On-going")
        self.assertEqual(detail["renter"]["FullName"], "Nguyễn Văn An")
        self.assertEqual(detail["room"]["RoomName"], "P202")
        self.assertGreaterEqual(len(detail["payments"]), 1)
        self.assertIsNotNone(detail["handover"])
        self.assertTrue(detail["handover"]["IsRenterSigned"])
        self.assertGreaterEqual(len(detail["handover_items"]), 1)

    def test_ut_us02_02_contract_not_found(self):
        """UT-US02-02: Mã hợp đồng không tồn tại trả None và HTTP 404 thông báo không tìm thấy."""
        self.assertIsNone(get_contract_by_id(9999))
        status_code, body = self._http_get("/api/contracts/9999")
        self.assertEqual(status_code, 404)
        self.assertIn("Không tìm thấy", body["error"])

    def test_ut_us02_03_contract_without_handover(self):
        """UT-US02-03: Hợp đồng 501 chưa có biên bản vẫn trả đủ chi tiết, phần biên bản để trống (None)."""
        detail = get_contract_by_id(501)
        self.assertIsNotNone(detail)
        self.assertEqual(detail["renter"]["FullName"], "Nguyễn Văn An")
        self.assertEqual(detail["room"]["RoomName"], "P201")
        self.assertGreaterEqual(len(detail["payments"]), 1)
        self.assertIsNone(detail["handover"])
        self.assertEqual(detail["handover_items"], [])

    def test_ut_us02_04_http_api_list_and_detail(self):
        """UT-US02-04: Kiểm tra API HTTP GET /api/contracts và /api/contracts/505."""
        st1, body1 = self._http_get("/api/contracts?status=Delivered")
        self.assertEqual(st1, 200)
        self.assertEqual(len(body1["contracts"]), 1)
        self.assertEqual(body1["contracts"][0]["ContractID"], 505)

        st2, body2 = self._http_get("/api/contracts/505")
        self.assertEqual(st2, 200)
        self.assertEqual(body2["contract"]["renter"]["FullName"], "Trần Thị Bình")
        self.assertEqual(len(body2["contract"]["payments"]), 2)


if __name__ == "__main__":
    unittest.main(verbosity=2)
