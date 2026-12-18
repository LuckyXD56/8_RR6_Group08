"""
Máy chủ Web & bộ nạp route tự động – Phân hệ RR6: Xem hàng & Giao nhận (Nhóm 08)
Phụ trách: Phimmasone Khamphouvanh

Đặc điểm kiến trúc (Mục V):
  - Tự động quét thư mục `backend/handlers/` và nạp danh sách `ROUTES` từ mỗi tệp handler.
  - Các thành viên khác chỉ cần thêm route vào file handler của mình, không cần sửa `server.py`.
  - Định dạng phản hồi JSON thống nhất:
      {"ok": true, "data": ...}  hoặc  {"ok": false, "error": "..."}
"""

from datetime import date, datetime
from decimal import Decimal
from http.server import BaseHTTPRequestHandler, ThreadingHTTPServer
import importlib
import json
import mimetypes
import os
import re
import sys
from urllib.parse import parse_qs, urlparse

BACKEND_DIR = os.path.dirname(os.path.abspath(__file__))
PROJECT_ROOT = os.path.abspath(os.path.join(BACKEND_DIR, ".."))
FRONTEND_DIR = os.path.join(PROJECT_ROOT, "frontend")
HANDLERS_DIR = os.path.join(BACKEND_DIR, "handlers")

if BACKEND_DIR not in sys.path:
    sys.path.insert(0, BACKEND_DIR)

from auth import AuthError, ForbiddenError, get_current_user  # noqa: E402
from db import get_connection, get_server_config  # noqa: E402


class ConflictError(Exception):
    """Lỗi xung đột / vi phạm quy tắc nghiệp vụ (HTTP 409)."""


def json_default(obj):
    if isinstance(obj, (datetime, date)):
        return obj.isoformat(sep=" ") if isinstance(obj, datetime) else obj.isoformat()
    if isinstance(obj, Decimal):
        return float(obj)
    raise TypeError(f"Object of type {type(obj).__name__} is not JSON serializable")


def _compile_route_pattern(pattern: str) -> re.Pattern:
    """Biên dịch đường dẫn dạng `/api/contracts/{id}/complete` thành regex có named group."""
    regex_str = re.sub(r"\{([a-zA-Z_][a-zA-Z0-9_]*)\}", r"(?P<\1>[^/]+)", pattern)
    return re.compile(f"^{regex_str}$")


def discover_routes() -> list[tuple[str, re.Pattern, callable]]:
    """Tự động quét `backend/handlers/*.py` và gom toàn bộ `ROUTES`."""
    compiled: list[tuple[str, re.Pattern, callable]] = []
    if not os.path.isdir(HANDLERS_DIR):
        return compiled

    for fname in sorted(os.listdir(HANDLERS_DIR)):
        if not fname.endswith(".py") or fname.startswith("_"):
            continue
        mod_name = f"handlers.{fname[:-3]}"
        module = importlib.import_module(mod_name)
        routes = getattr(module, "ROUTES", [])
        for method, pattern, func in routes:
            compiled.append((method.upper(), _compile_route_pattern(pattern), func))
    return compiled


LOADED_ROUTES = discover_routes()


class RR6Handler(BaseHTTPRequestHandler):
    """Xử lý phục vụ frontend tĩnh và điều phối JSON API tới các handler."""

    server_version = "RR6Group08/2.0"

    def log_message(self, format: str, *args) -> None:
        print(f"[{self.address_string()}] {format % args}")

    def send_json(self, status_code: int, payload: dict) -> None:
        body = json.dumps(payload, ensure_ascii=False, default=json_default).encode("utf-8")
        self.send_response(status_code)
        self.send_header("Content-Type", "application/json; charset=utf-8")
        self.send_header("Content-Length", str(len(body)))
        self.send_header("Cache-Control", "no-store")
        self.end_headers()
        self.wfile.write(body)

    def send_ok(self, data, status_code: int = 200) -> None:
        self.send_json(status_code, {"ok": True, "data": data})

    def send_err(self, status_code: int, message: str) -> None:
        self.send_json(status_code, {"ok": False, "error": message})

    def read_json_body(self) -> dict:
        length = int(self.headers.get("Content-Length", "0"))
        if length <= 0:
            return {}
        raw = self.rfile.read(length)
        return json.loads(raw.decode("utf-8"))

    def serve_frontend_file(self, rel_path: str) -> None:
        clean_rel = os.path.normpath(rel_path.lstrip("/"))
        if clean_rel.startswith(".."):
            self.send_err(403, "Đường dẫn không hợp lệ.")
            return
        full_path = os.path.join(FRONTEND_DIR, clean_rel)
        if not os.path.isfile(full_path):
            self.send_err(404, f"Không tìm thấy tệp giao diện: {clean_rel}")
            return

        mime_type, _ = mimetypes.guess_type(full_path)
        if not mime_type:
            mime_type = "application/octet-stream"
        if mime_type.startswith("text/") or mime_type == "application/javascript":
            mime_type = f"{mime_type}; charset=utf-8"

        with open(full_path, "rb") as f:
            content = f.read()

        self.send_response(200)
        self.send_header("Content-Type", mime_type)
        self.send_header("Content-Length", str(len(content)))
        self.end_headers()
        self.wfile.write(content)

    def _dispatch(self, method: str) -> None:
        parsed = urlparse(self.path)
        path = parsed.path
        query = {k: v[0] if len(v) == 1 else v for k, v in parse_qs(parsed.query).items()}

        # Phục vụ các tệp tĩnh trong frontend/
        if method == "GET" and not path.startswith("/api/"):
            target = "index.html" if path == "/" else path
            self.serve_frontend_file(target)
            return

        # Endpoint tiện ích đọc danh sách người dùng mô phỏng (giúp đăng nhập nhanh trên UI)
        if method == "GET" and path == "/api/users":
            conn = get_connection()
            try:
                with conn.cursor() as cur:
                    cur.execute("SELECT UserID, FullName, Phone, Email, Role FROM Users ORDER BY UserID ASC")
                    self.send_ok(list(cur.fetchall()))
            except Exception as err:
                self.send_err(500, f"Lỗi truy vấn Users: {err}")
            finally:
                conn.close()
            return

        # Tìm route khớp trong các handler đã nạp
        for route_method, regex, handler_fn in LOADED_ROUTES:
            if route_method != method:
                continue
            match = regex.match(path)
            if not match:
                continue

            try:
                body = self.read_json_body() if method in ("POST", "PUT", "PATCH") else {}
                user = get_current_user(self.headers)
                result = handler_fn(
                    params=match.groupdict(),
                    query=query,
                    body=body,
                    user=user,
                    headers=self.headers,
                )
                status_code = 201 if method == "POST" and isinstance(result, dict) and result.get("_created") else 200
                if isinstance(result, dict) and "_created" in result:
                    result = {k: v for k, v in result.items() if k != "_created"}
                self.send_ok(result, status_code=status_code)
            except AuthError as err:
                self.send_err(401, str(err))
            except ForbiddenError as err:
                self.send_err(403, str(err))
            except LookupError as err:
                self.send_err(404, str(err))
            except ConflictError as err:
                self.send_err(409, str(err))
            except (ValueError, json.JSONDecodeError) as err:
                self.send_err(400, str(err))
            except Exception as err:
                self.send_err(500, f"Lỗi máy chủ: {err}")
            return

        self.send_err(404, f"Không tìm thấy API: {method} {path}")

    def do_GET(self) -> None:
        self._dispatch("GET")

    def do_POST(self) -> None:
        self._dispatch("POST")

    def do_PUT(self) -> None:
        self._dispatch("PUT")

    def do_PATCH(self) -> None:
        self._dispatch("PATCH")

    def do_DELETE(self) -> None:
        self._dispatch("DELETE")


def run_server() -> None:
    cfg = get_server_config()
    host = cfg["host"]
    port = int(cfg["port"])
    server = ThreadingHTTPServer((host, port), RR6Handler)
    print("=" * 64)
    print(" HOME RENT – PHÂN HỆ RR6: XEM HÀNG & GIAO NHẬN (NHÓM 08)")
    print(f" Địa chỉ truy cập: http://{host}:{port}")
    print(f" Số route đã tự động nạp từ handlers/: {len(LOADED_ROUTES)}")
    print(" Nhấn Ctrl+C để dừng máy chủ.")
    print("=" * 64)
    try:
        server.serve_forever()
    except KeyboardInterrupt:
        print("\nĐã dừng máy chủ.")
    finally:
        server.server_close()


if __name__ == "__main__":
    run_server()
