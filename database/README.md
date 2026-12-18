# Hướng dẫn cài đặt CSDL MySQL – Phân hệ RR6 (Nhóm 08)

## 1. Cấu trúc tệp
- `schema.sql`: Tạo database `rr6_group08` và các bảng (`Users`, `Rooms`, `Contracts`, `Payments`, `Contract_Status`, `Handovers`, `Handover_Items`).
  - *Lưu ý:* `Users`, `Rooms`, `Contracts`, `Payments` là bảng mô phỏng dữ liệu của nhóm khác (`RR2`, `RR3`, `RR4`); cột `Users.Role` (`Admin`/`Staff`/`Renter`) được bổ sung để mô phỏng phân quyền.
- `seed.sql`: Nạp dữ liệu mẫu gồm 1 Admin, 1 Staff, 3 Renter, 3 phòng, 6 hợp đồng phủ đủ 6 tình huống (2 On-going chưa có biên bản, 1 On-going biên bản chưa ký, 1 On-going biên bản đã ký, 1 Delivered, 1 Completed).

## 2. Cách chạy trên MySQL CLI (XAMPP / MySQL Server)
```bash
mysql -u root -p < schema.sql
mysql -u root -p rr6_group08 < seed.sql
```
*(Nếu dùng XAMPP mặc định chưa đặt mật khẩu cho `root`, bỏ cờ `-p` hoặc nhấn Enter khi được hỏi mật khẩu).*

## 3. Cách chạy trên MySQL Workbench
1. Mở `schema.sql` và nhấn **Execute (⚡)**.
2. Mở `seed.sql` và nhấn **Execute (⚡)**.
3. Kiểm tra bằng `SELECT * FROM Contract_Status;`.
