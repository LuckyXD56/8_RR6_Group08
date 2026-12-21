
"""Unit Test Authentication & Authorization – Thepsoulivong Syvone."""

import os
import sys
import unittest
from unittest.mock import patch

# เพิ่ม backend เข้า Python path
PROJECT_ROOT = os.path.abspath(
    os.path.join(os.path.dirname(__file__), "..")
)
BACKEND_DIR = os.path.join(PROJECT_ROOT, "backend")

if BACKEND_DIR not in sys.path:
    sys.path.insert(0, BACKEND_DIR)

import auth


class TestAuthentication(unittest.TestCase):

    def test_ut_auth_01_missing_user_id_returns_none(self):
        """Không có X-User-Id thì không xác định được người dùng."""
        with patch.object(auth, "get_user") as mock_get:
            result = auth.get_current_user({})
            self.assertIsNone(result)
            mock_get.assert_not_called()

    def test_ut_auth_02_valid_user_id_returns_user(self):
        """X-User-Id hợp lệ thì trả về thông tin người dùng."""
        expected_user = {
            "UserID": 103,
            "FullName": "Le Van Cuong",
            "Role": "Renter"
        }

        with patch.object(
            auth, "get_user", return_value=expected_user
        ) as mock_get:
            result = auth.get_current_user({"X-User-Id": "103"})

            self.assertEqual(result, expected_user)
            mock_get.assert_called_once_with("103", conn=None)

    def test_ut_auth_03_passes_database_connection(self):
        """Kết nối CSDL được truyền đúng vào get_user."""
        connection = object()

        with patch.object(auth, "get_user", return_value=None) as mock_get:
            auth.get_current_user(
                {"X-User-Id": "103"},
                conn=connection
            )

            mock_get.assert_called_once_with("103", conn=connection)

    def test_ut_auth_04_missing_login_raises_auth_error(self):
        """Chưa đăng nhập thì bị từ chối."""
        with self.assertRaises(auth.AuthError):
            auth.require_roles(None, ("Admin",))

    def test_ut_auth_05_allowed_role_returns_user(self):
        """Người dùng có vai trò hợp lệ được phép truy cập."""
        user = {"UserID": 1, "Role": "Admin"}

        result = auth.require_roles(user, ("Admin",))

        self.assertEqual(result, user)

    def test_ut_auth_06_forbidden_role_raises_error(self):
        """Người dùng không đúng vai trò bị từ chối."""
        user = {"UserID": 103, "Role": "Renter"}

        with self.assertRaises(auth.ForbiddenError):
            auth.require_roles(user, ("Admin", "Staff"))


if __name__ == "__main__":
    unittest.main(verbosity=2)
