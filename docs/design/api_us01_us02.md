# Mô tả hàm & API phần Xem hàng (US01, US02) – Gửi Thùy Trang (Design)

## 1. Các hàm xử lý dùng chung (`src/contract_service.py`)

| Tên hàm | Tham số đầu vào | Đầu ra | Mô tả |
|:---|:---|:---|:---|
| `list_contracts(status=None, conn=None)` | `status`: `'On-going' \| 'Delivered' \| 'Completed' \| None` | `list[dict]` (trả `[]` nếu không có hợp đồng; ném `ValueError` nếu `status` sai) | **US01**: Liệt kê hợp đồng kèm trạng thái, phòng, khách thuê và cờ `HasHandover`. |
| `get_contract_by_id(contract_id, conn=None)` | `contract_id`: `int` | `dict \| None` | **US02 & hàm dùng chung**: Trả chi tiết hợp đồng gồm `renter` (RR2), `room` (RR3), `payments` (RR4), `handover` và `handover_items` (`None` nếu không tìm thấy). |

## 2. REST API (`src/app.py`)

| API Endpoint | Method | Tham số | Phản hồi thành công (`200`) | Lỗi có thể xảy ra |
|:---|:---|:---|:---|:---|
| `/api/contracts` | `GET` | Query `?status=` (tùy chọn) | `{"contracts": [...]}` | `400` (trạng thái lọc sai), `500` (lỗi CSDL) |
| `/api/contracts/<id>` | `GET` | Path `<id>` (số nguyên) | `{"contract": {...}}` | `400` (mã không hợp lệ), `404` (không tìm thấy), `500` (lỗi CSDL) |
