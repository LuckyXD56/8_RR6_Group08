"""
Stub phân quyền & lấy người dùng hiện tại – Phụ trách chính: Thepsoulivong Syvone.
Phimmasone tạo khung rỗng/tối giản ban đầu để server.py và handler US04 gọi được;
Syvone hoàn thiện logic đầy đủ trên nhánh của mình theo quy tắc BR06.
"""

from db import get_user


class AuthError(Exception):
    """Lỗi chưa đăng nhập hoặc thiếu X-User-Id (HTTP 401)."""


class ForbiddenError(Exception):
    """Lỗi không đủ quyền thực hiện chức năng (HTTP 403)."""


def get_current_user(headers, conn=None) -> dict | None:
    """Đọc mã người dùng từ header `X-User-Id` và trả về bản ghi Users nếu hợp lệ."""
    raw_id = headers.get("X-User-Id") if headers is not None else None
    if not raw_id:
        return None
    return get_user(raw_id, conn=conn)


def require_roles(user: dict | None, allowed_roles: tuple[str, ...]) -> dict:
    """Kiểm tra người dùng đã đăng nhập và có vai trò thuộc `allowed_roles`."""
    if not user:
        raise AuthError("Chưa xác định người dùng (thiếu X-User-Id).")
    if user.get("Role") not in allowed_roles:
        raise ForbiddenError(f"Chức năng chỉ cho phép vai trò: {', '.join(allowed_roles)}.")
    return user
