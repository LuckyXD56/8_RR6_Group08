# Biểu đồ trình tự (Sequence Diagram) – RR6 (Nhóm 08)

Phạm vi chính của Thùy Trang: **US02** (xem chi tiết hợp đồng) và **US05** (tạo biên bản bàn giao), có nối luồng sang **US07** (ký biên bản bàn giao).

## 1. US02 – Xem chi tiết hợp đồng

```mermaid
sequenceDiagram
    actor User as Người dùng (Renter/Staff/Admin)
    participant UI as contract_detail.js
    participant API as server.py
    participant Handler as contract_detail.py
    participant DB as Database

    User->>UI: Mở trang chi tiết hợp đồng (ContractID)
    UI->>API: GET /api/contracts/{id} ( kèm token/auth )
    API->>Handler: Dispatch request theo route
    Handler->>DB: Truy vấn hợp đồng & biên bản liên quan
    alt Không tồn tại
        DB-->>Handler: None
        Handler-->>API: 404 Not Found
        API-->>UI: Hiển thị thông báo không tìm thấy
    else Không đủ quyền
        Handler-->>API: 403 Forbidden
        API-->>UI: Chặn truy cập
    else Hợp lệ
        DB-->>Handler: Dữ liệu hợp đồng + trạng thái biên bản
        Handler-->>API: 200 OK (JSON)
        API-->>UI: Render thông tin hợp đồng & nút thao tác
    end
