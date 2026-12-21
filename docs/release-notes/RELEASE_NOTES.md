# Release Notes – Phiên bản 1.0.0 (Bài cuối kỳ)
**Đề tài:** `8_RR6_Group08` – Mô-đun Xem hàng & Giao nhận (RR6) – Nhóm 08  
**Ngày phát hành:** 21/12/2026  
**Ngày báo cáo:** 22/12/2026  
**Repository:** https://github.com/LuckyXD56/8_RR6_Group08  

## 1. Thông tin nhóm thực hiện & % đóng góp
| TT | Họ và tên | MSSV | Nhiệm vụ chính (theo cấu trúc v2) | Đóng góp (%) |
|---|---|---|---|---|
| 1 | Phimmasone Khamphouvanh | 3120224192 | Nền tảng dự án, CSDL (`database/schema.sql`, `database/seed.sql`), `backend/server.py`, `backend/db.py`, Design 01 (`01_kien_truc_erd.md`), **US04** (`complete.py`), gộp PR (#2, #3, #4) & sửa tích hợp (`handover_sign.py`, `contract_detail.py`, `handover_create.py`), slide | 20% |
| 2 | Bounsavath Ameena | 3120224190 | **US03** (`deliver.py`, `deliver.js`), tài liệu Requirement, Design 02 (`02_api_contract.md`) | 20% |
| 3 | Nguyễn Thị Thùy Trang | 3120224154 | **US02** (`contract_detail.py`, `contract_detail.html/js`), **US05** (`handover_create.py`, `handover_form.js`), Design 03–04 & tổng hợp Design | 20% |
| 4 | Thepsoulivong Syvone | 3120224193 | **US07** (`handover_sign.py`, `handover_sign.js`), giao diện chung (`index.html`, `style.css`, `common.js`), phân quyền (`auth.py`), khung test (`tests/base.py`) & báo cáo test tổng hợp (`tong_hop.md`) | 20% |
| 5 | Lê Thị Mỹ Châu | 3120224016 | **US01** (`contracts_list.py`, `contracts_list.html/js`), **US06** (`handover_items.py`, `handover_items.js`), 12/12 unit test, `my_chau.md`, `RELEASE_NOTES.md`, `README.md` | 20% |

*(Cả nhóm xác nhận lại % đóng góp cuối cùng trước khi nộp.)*

## 2. Chức năng đã hoàn thành (US01–US07)
- **US01 – Danh sách & lọc hợp đồng:** Xem danh sách hợp đồng và lọc theo trạng thái (`Tất cả`, `On-going`, `Delivered`, `Completed`); chỉ cho phép `Admin`/`Staff` (BR06).
- **US02 – Chi tiết hợp đồng:** Xem đầy đủ thông tin khách thuê, phòng, trạng thái, thanh toán và biên bản bàn giao (nếu có).
- **US03 – Chuyển trạng thái giao hàng (`On-going → Delivered`):** Chỉ chuyển khi hợp đồng đã có biên bản và khách thuê đã ký xác nhận (BR04).
- **US04 – Hoàn tất hợp đồng (`Delivered → Completed`):** Chuyển trạng thái một chiều từ `Delivered` sang `Completed` (BR01).
- **US05 – Lập biên bản bàn giao:** Tạo biên bản cho hợp đồng `On-going` (ràng buộc `ContractID UNIQUE` – BR02, BR03).
- **US06 – Quản lý thiết bị bàn giao:** Thêm, sửa, xóa thiết bị trong biên bản; kiểm tra dữ liệu đầu vào, phân quyền `Admin`/`Staff` (BR06) và khóa sửa/xóa khi biên bản đã ký (BR05).
- **US07 – Khách thuê xem và ký biên bản:** Renter xem và ký biên bản của hợp đồng mình; không xem/ký thay người khác và không ký lại khi đã ký (BR05, BR06).

## 3. Kết quả kiểm thử (Unit Test toàn hệ thống)
- Lệnh chạy: `python -m unittest discover -s tests -p "test_*.py" -v`
- Kết quả trên nhánh `main`: **47/47 ca test đạt (`OK`)** (bao gồm `test_database.py` và `test_us01` đến `test_us07`).
- Báo cáo chi tiết từng thành viên và tổng hợp lưu tại `docs/test-report/`.

## 4. Hạn chế và lưu ý
- Các bảng `Users`, `Rooms`, `Contracts`, `Payments` thuộc phân hệ nhóm khác (RR2, RR3, RR4) nên chỉ dùng dữ liệu mẫu để chạy thử.
- Không commit file `backend/config.py` chứa mật khẩu MySQL cục bộ lên GitHub (đã loại trừ trong `.gitignore`).

## 5. Hướng dẫn cài đặt & chạy Source Code
- **Yêu cầu:** Python 3.10+ (`pymysql`) và MySQL 8.0+ / MariaDB (XAMPP).
1. Cài thư viện:
   ```bash
   pip install -r backend/requirements.txt
   ```
2. Sao chép `backend/config.example.py` thành `backend/config.py` và điền thông tin kết nối MySQL cục bộ.

3. Tạo CSDL và nạp dữ liệu mẫu:
   ```bash
   mysql -u root -p < database/schema.sql
   mysql -u root -p rr6_group08 < database/seed.sql
   ```
4. Chạy ứng dụng Web:
   ```bash
   python backend/server.py
   ```
   Truy cập trình duyệt tại `http://127.0.0.1:8000` (hoặc `http://127.0.0.1:8000/pages/contracts_list.html`).
5. Chạy toàn bộ Unit Test:
   ```bash
   python -m unittest discover -s tests -p "test_*.py" -v
   ```