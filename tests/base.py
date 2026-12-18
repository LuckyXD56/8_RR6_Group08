"""
Khung Unit Test cơ sở (tests/base.py) – Phụ trách hoàn thiện: Syvone.
Phimmasone dựng khung nền ban đầu để `test_us04_complete.py` và `test_database.py`
chạy được trên cơ sở dữ liệu MySQL riêng (`rr6_group08_test`).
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

TESTS_DIR = os.path.dirname(os.path.abspath(__file__))
PROJECT_ROOT = os.path.abspath(os.path.join(TESTS_DIR, ".."))
BACKEND_DIR = os.path.join(PROJECT_ROOT, "backend")
DB_DIR = os.path.join(PROJECT_ROOT, "database")

if BACKEND_DIR not in sys.path:
    sys.path.insert(0, BACKEND_DIR)

import db  # noqa: E402
from server import RR6Handler  # noqa: E402

TEST_DB_NAME = os.environ.get("RR6_TEST_MYSQL_DB", "rr6_group08_test")

DEMO_ADMIN = {"UserID": 1, "FullName": "Nguyễn Hoàng Minh", "Role": "Admin"}
DEMO_STAFF = {"UserID": 99, "FullName": "Phạm Minh Đức", "Role": "Staff"}
DEMO_RENTER_101 = {"UserID": 101, "FullName": "Nguyễn Văn An", "Role": "Renter"}
DEMO_RENTER_102 = {"UserID": 102, "FullName": "Trần Thị Bình", "Role": "Renter"}
DEMO_RENTER_103 = {"UserID": 103, "FullName": "Lê Văn Cường", "Role": "Renter"}


def load_sql_for_test_db(filename: str) -> str:
    path = os.path.join(DB_DIR, filename)
    with open(path, "r", encoding="utf-8") as f:
        sql = f.read()
    return sql.replace("rr6_group08", TEST_DB_NAME)


class RR6BaseTestCase(unittest.TestCase):
    """Lớp cha dùng chung cho toàn bộ unit test của phân hệ RR6."""

    @classmethod
    def setUpClass(cls):
        cls._orig_env_db = os.environ.get("RR6_MYSQL_DB")
        os.environ["RR6_MYSQL_DB"] = TEST_DB_NAME
        cfg = db.get_db_config()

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
            cur.execute(load_sql_for_test_db("schema.sql"))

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
            cur.execute(load_sql_for_test_db("seed.sql"))

    def http_request(self, method: str, path: str, body: dict | None = None, user_id: int | None = None):
        data = json.dumps(body).encode("utf-8") if body is not None else None
        headers = {"Content-Type": "application/json"} if body is not None else {}
        if user_id is not None:
            headers["X-User-Id"] = str(user_id)
        req = urllib.request.Request(self.base_url + path, data=data, headers=headers, method=method)
        try:
            with urllib.request.urlopen(req) as resp:
                raw = resp.read()
                return resp.status, json.loads(raw.decode("utf-8")) if raw else {}
        except urllib.error.HTTPError as err:
            with err:
                raw = err.read()
                return err.code, json.loads(raw.decode("utf-8")) if raw else {}
