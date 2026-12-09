"""
Máy chủ Web chính cho Phân hệ RR6: Xem hàng & Giao nhận (Nhóm 08)
Cung cấp giao diện và API cho:
  - US01: Danh sách hợp đồng theo trạng thái (On-going / Delivered / Completed / Tất cả)
  - US02: Chi tiết hợp đồng (khách thuê RR2, phòng RR3, thanh toán RR4, biên bản bàn giao)
(Các thành viên khác có thể mở rộng thêm route cho US03–US07 tại đây.)
"""

from datetime import date, datetime
from decimal import Decimal
import json
import mimetypes
import os
from http.server import BaseHTTPRequestHandler, ThreadingHTTPServer
from urllib.parse import parse_qs, urlparse

from contract_service import get_contract_by_id, list_contracts
from db import get_server_config

STATIC_DIR = os.path.join(os.path.dirname(os.path.abspath(__file__)), "static")

STATIC_ROUTES = {
    "/": "index.html",
    "/index.html": "index.html",
    "/static/styles.css": "styles.css",
    "/static/app.js": "app.js",
}


def json_default(obj):
    if isinstance(obj, (datetime, date)):
        return obj.isoformat(sep=" ") if isinstance(obj, datetime) else obj.isoformat()
    if isinstance(obj, Decimal):
        return float(obj)
    raise TypeError(f"Object of type {type(obj).__name__} is not JSON serializable")


class RR6Handler(BaseHTTPRequestHandler):
    """Xử lý HTTP tĩnh và JSON API cho các chức năng phân hệ RR6."""

    server_version = "RR6Group08/1.0"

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

    def serve_static(self, filename: str) -> None:
        filepath = os.path.join(STATIC_DIR, filename)
        if not os.path.isfile(filepath):
            self.send_json(404, {"error": f"Không tìm thấy tệp {filename}"})
            return

        mime_type, _ = mimetypes.guess_type(filepath)
        if not mime_type:
            mime_type = "application/octet-stream"
        if mime_type.startswith("text/") or mime_type == "application/javascript":
            mime_type = f"{mime_type}; charset=utf-8"

        with open(filepath, "rb") as f:
            content = f.read()

        self.send_response(200)
        self.send_header("Content-Type", mime_type)
        self.send_header("Content-Length", str(len(content)))
        self.end_headers()
        self.wfile.write(content)

    def do_GET(self) -> None:
        parsed = urlparse(self.path)
        path = parsed.path
        query = parse_qs(parsed.query)

        if path in STATIC_ROUTES:
            self.serve_static(STATIC_ROUTES[path])
            return

        # US01: Danh sách hợp đồng (lọc theo ?status=On-going|Delivered|Completed)
        if path == "/api/contracts":
            status = query.get("status", [None])[0]
            try:
                contracts = list_contracts(status=status)
                self.send_json(200, {"contracts": contracts})
            except ValueError as err:
                self.send_json(400, {"error": str(err)})
            except Exception as err:
                self.send_json(500, {"error": f"Lỗi kết nối hoặc truy vấn CSDL: {err}"})
            return

        # US02: Chi tiết hợp đồng theo mã (/api/contracts/<id>)
        if path.startswith("/api/contracts/"):
            raw_id = path[len("/api/contracts/"):].strip("/")
            if not raw_id.isdigit():
                self.send_json(400, {"error": "Mã hợp đồng không hợp lệ."})
                return
            try:
                detail = get_contract_by_id(int(raw_id))
                if not detail:
                    self.send_json(404, {"error": f"Không tìm thấy hợp đồng #{raw_id}."})
                    return
                self.send_json(200, {"contract": detail})
            except Exception as err:
                self.send_json(500, {"error": f"Lỗi kết nối hoặc truy vấn CSDL: {err}"})
            return

        self.send_json(404, {"error": "Không tìm thấy đường dẫn yêu cầu."})


def run_server() -> None:
    cfg = get_server_config()
    host = cfg["host"]
    port = int(cfg["port"])
    server = ThreadingHTTPServer((host, port), RR6Handler)
    print("=" * 64)
    print(" HOME RENT – PHÂN HỆ RR6: XEM HÀNG & GIAO NHẬN (NHÓM 08)")
    print(f" Địa chỉ truy cập: http://{host}:{port}")
    print(" Chức năng hiện có: US01 (Danh sách hợp đồng) & US02 (Chi tiết)")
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
