# Hướng dẫn cài đặt CSDL MySQL – Phân hệ RR6 (Nhóm 08)

## 1. Cấu trúc tệp
- `01_schema.sql`: Tạo database `rr6_group08` và các bảng (`Users`, `Rooms`, `Contracts`, `Payments`, `Contract_Status`, `Handovers`, `Handover_Items`).
  - *Lưu ý:* Các bảng `Users`, `Rooms`, `Contracts`, `Payments` là bảng mô phỏng dữ liệu của nhóm khác (RR2, RR3, RR4); cột `Users.Role` (`Admin`/`Staff`/`Renter`) được bổ sung để phục vụ phân quyền chạy thử.
- `02_seed_data.sql`: Nạp dữ liệu mẫu gồm 1 Admin, 1 Staff, 3 Renter, 3 phòng, 6 hợp đồng phủ đủ 6 trạng thái nghiệp vụ cùng thanh toán, biên bản bàn giao và thiết bị.

## 2. Cách chạy trên MySQL CLI (XAMPP / MySQL Server)
Mở Terminal tại thư mục `database/` và chạy lần lượt 2 lệnh sau:

```bash
mysql -u root -p < 01_schema.sql
mysql -u root -p rr6_group08 < 02_seed_data.sql
```
*(Nếu dùng XAMPP mặc định chưa đặt mật khẩu cho `root`, bỏ cờ `-p` hoặc nhấn Enter khi được hỏi mật khẩu).*

## 3. Cách chạy trên MySQL Workbench
1. Mở MySQL Workbench và kết nối tới MySQL Server cục bộ.
2. Mở tệp `01_schema.sql` và nhấn **Execute (⚡)**.
3. Mở tệp `02_seed_data.sql` và nhấn **Execute (⚡)**.
4. Kiểm tra lại dữ liệu bằng `SELECT * FROM Contract_Status;`.
