# Nhóm 08 – Mô-đun Xem hàng & Giao nhận (RR6)

Dự án cuối kỳ môn **Công nghệ phần mềm** – Hệ thống quản lý hợp đồng thuê nhà theo trạng thái `On-going → Delivered → Completed` và biên bản bàn giao phòng (US01–US07).

---

## 1. Cấu trúc thư mục

```text
08_RR6_Group08/
├── database/                # Script tạo bảng MySQL & dữ liệu mẫu
│   ├── 01_schema.sql
│   ├── 02_seed_data.sql
│   └── README.md
├── docs/
│   ├── requirement/         # Tài liệu Requirement (Bounsavath)
│   ├── design/              # Tài liệu Design + mô tả API (Thùy Trang)
│   ├── release-notes/       # Release Notes (Mỹ Châu)
│   └── test-report/         # Báo cáo Unit Test tổng hợp (Syvone)
├── src/
│   ├── static/              # Giao diện HTML / CSS / JS
│   ├── app.py               # Máy chủ Web (Python http.server)
│   ├── contract_service.py  # Xử lý US01, US02 & hàm dùng chung get_contract_by_id
│   ├── db.py                # Kết nối MySQL qua PyMySQL
│   ├── config.example.py    # Tệp cấu hình mẫu (sao chép thành config.py)
│   └── requirements.txt
├── tests/
│   └── test_us01_us02.py    # Unit Test cho US01 & US02 (dùng CSDL riêng rr6_group08_test)
├── .gitignore
└── README.md
```

---

## 2. Yêu cầu môi trường & Cài đặt

1. **Python 3.10+**
2. **MySQL 8.0+** (hoặc MariaDB trong XAMPP)

### Bước 1: Tải mã nguồn & cài thư viện
```bash
git clone <link-repo-github>
cd 08_RR6_Group08
pip install -r src/requirements.txt
```

### Bước 2: Tạo cơ sở dữ liệu MySQL & nạp dữ liệu mẫu
Chạy lần lượt 2 tệp trong thư mục `database/` (qua MySQL CLI hoặc MySQL Workbench):

```bash
mysql -u root -p < database/01_schema.sql
mysql -u root -p rr6_group08 < database/02_seed_data.sql
```
*(Xem chi tiết thêm tại [database/README.md](database/README.md)).*

### Bước 3: Cấu hình kết nối CSDL
Sao chép tệp mẫu `src/config.example.py` thành `src/config.py` và chỉnh lại `user`, `password`, `port` cho đúng với máy của bạn:

```bash
copy src\config.example.py src\config.py
```
> **Lưu ý:** Không commit `src/config.py` lên GitHub (đã được loại trừ trong `.gitignore`).

---

## 3. Cách chạy ứng dụng Web (US01 & US02)

```bash
cd src
python app.py
```
Mở trình duyệt truy cập: `http://127.0.0.1:8000`

---

## 4. Cách chạy Unit Test

Bộ test tự động tạo và sử dụng CSDL riêng `rr6_group08_test` (không làm hỏng dữ liệu trong `rr6_group08`):

```bash
python -m unittest discover -s tests -p "test_*.py" -v
```

---

## 5. Quy ước nhánh GitHub cho nhóm

| Thành viên | Nhánh làm việc | Phần phụ trách |
|:---|:---|:---|
| Phimmasone | `main` / `feature/us01-02` | Nền tảng, MySQL scripts, US01–US02, ghép PR |
| Bounsavath | `feature/us03-04`, `docs/requirement` | US03–US04 & Requirement |
| Thùy Trang | `feature/us05`, `docs/design` | US05 & Design |
| Syvone | `feature/us06` | US06, giao diện chung, phân quyền, báo cáo Unit Test |
| Mỹ Châu | `feature/us07`, `docs/release-notes` | US07, Release Notes, tích hợp & demo |
