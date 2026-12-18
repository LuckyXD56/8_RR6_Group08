# Nhóm 08 – Mô-đun Xem hàng & Giao nhận (RR6)

Dự án cuối kỳ môn **Công nghệ phần mềm** – Hệ thống quản lý hợp đồng thuê nhà theo trạng thái `On-going → Delivered → Completed` và biên bản bàn giao phòng (US01–US07).

---

## 1. Cấu trúc thư mục (Phiên bản phân công v2)

```text
8_RR6_Group08/
├── database/                      # Script tạo bảng MySQL & dữ liệu mẫu
│   ├── schema.sql                 # Tạo CSDL rr6_group08 và các bảng (BR02: ContractID UNIQUE)
│   ├── seed.sql                   # 1 Admin, 1 Staff, 3 Renter, 3 phòng, 6 hợp đồng mẫu
│   └── README.md
├── backend/
│   ├── handlers/                  # Các handler nghiệp vụ US01–US07 (tự động nạp ROUTES)
│   │   ├── complete.py            # US04 (Phimmasone): Delivered -> Completed
│   │   ├── contracts_list.py      # Stub US01 (Mỹ Châu)
│   │   ├── contract_detail.py     # Stub US02 (Thùy Trang)
│   │   ├── deliver.py             # Stub US03 (Bounsavath)
│   │   ├── handover_create.py     # Stub US05 (Thùy Trang)
│   │   ├── handover_items.py      # Stub US06 (Mỹ Châu)
│   │   └── handover_sign.py       # Stub US07 (Syvone)
│   ├── server.py                  # Python http.server phục vụ frontend/ và nạp route tự động
│   ├── db.py                      # Kết nối PyMySQL & hàm đọc dùng chung
│   ├── auth.py                    # Stub phân quyền (Syvone hoàn thiện)
│   ├── config.example.py          # Tệp cấu hình mẫu (sao chép thành backend/config.py)
│   └── requirements.txt           # pymysql>=1.1.0
├── frontend/
│   ├── index.html                 # Khung giao diện chung & chuyển tài khoản mô phỏng
│   ├── css/style.css
│   ├── pages/
│   │   ├── contracts_list.html    # Stub trang US01
│   │   └── contract_detail.html   # Khung trang chi tiết chứa vùng #detail-info, #deliver-area, #complete-area, #handover-form-area, #items-area, #sign-area
│   └── js/
│       ├── common.js              # Hàm fetch dùng chung (gửi header X-User-Id)
│       ├── complete.js            # US04 (Phimmasone): vùng #complete-area
│       └── ...                    # Các tệp JS stub cho US01–US03, US05–US07
├── tests/
│   ├── base.py                    # Lớp cơ sở nạp schema.sql & seed.sql vào rr6_group08_test
│   ├── test_us04_complete.py      # Unit test US04 (Phimmasone - 6 ca)
│   ├── test_database.py           # Unit test dữ liệu mẫu & UNIQUE (Phimmasone - 2 ca)
│   └── test_us*.py                # Các tệp unit test stub cho thành viên khác
├── docs/
│   ├── requirement/               # Tài liệu Requirement (Bounsavath)
│   ├── design/                    # Design 01 (Phimmasone), 02 (Bounsavath), 03–04 (Thùy Trang)
│   ├── test-report/               # Báo cáo test từng người & tổng hợp (Syvone)
│   ├── release-notes/             # Release Notes (Mỹ Châu)
│   └── slide/                     # Khung slide & kịch bản demo
├── .gitignore
└── README.md
```

---

## 2. Yêu cầu môi trường & Cài đặt

- **Python:** 3.10+ (thư viện chuẩn `http.server`, `unittest`) + `pymysql`
- **CSDL:** MySQL 8.0+ hoặc MariaDB (XAMPP)

### Bước 1: Tải mã nguồn & cài thư viện
```bash
git clone https://github.com/LuckyXD56/8_RR6_Group08.git
cd 8_RR6_Group08
pip install -r backend/requirements.txt
```

### Bước 2: Tạo cơ sở dữ liệu MySQL & nạp dữ liệu mẫu
```bash
mysql -u root -p < database/schema.sql
mysql -u root -p rr6_group08 < database/seed.sql
```
*(Xem thêm chi tiết tại [database/README.md](database/README.md)).*

### Bước 3: Cấu hình kết nối CSDL
Sao chép `backend/config.example.py` thành `backend/config.py` và chỉnh thông tin máy chủ MySQL cục bộ:
```bash
copy backend\config.example.py backend\config.py
```
> **Lưu ý:** Không commit `backend/config.py` lên GitHub (đã được loại trừ trong `.gitignore`).

---

## 3. Cách chạy ứng dụng Web & Unit Test

### Chạy máy chủ Web
```bash
python backend/server.py
```
Truy cập trình duyệt tại: `http://127.0.0.1:8000`

### Chạy toàn bộ Unit Test
Bộ test tự động tạo CSDL riêng `rr6_group08_test` và nạp lại `seed.sql` trước mỗi ca kiểm thử:
```bash
python -m unittest discover -s tests -p "test_*.py" -v
```

---

## 4. Phân công nhiệm vụ & Quy ước nhánh GitHub (Phiên bản v2)

Mỗi thành viên viết **tối thiểu 6 ca unit test** cho phần mình phụ trách (mã `UT-USxx-yy`), làm việc trên nhánh riêng và gửi Pull Request để **Phimmasone** gộp vào `main`.

| Thành viên (MSSV) | Nhánh làm việc | Chức năng & Công việc phụ trách | Sản phẩm chính & Mốc hạn |
|:---|:---|:---|:---|
| **Phimmasone Khamphouvanh**<br>(`3120224192`) | `main`<br>`feature/us04` | • Khởi tạo Repo, `database/` (`schema.sql`, `seed.sql`), `server.py`, `db.py` & các file stub<br>• **US04** (`Delivered → Completed`): `complete.py`, `complete.js`, `test_us04_complete.py`, `test_database.py`<br>• Viết Design 01 (`01_kien_truc_erd.md`), ghép PR, khung slide & chạy thử README | • Nền tảng & CSDL: **11/12**<br>• Design 01: **12/12**<br>• US04 + Test: **16–17/12**<br>• Ghép nhánh & Slide: **19–21/12** |
| **Bounsavath Ameena**<br>(`3120224190`) | `feature/us03`<br>`docs/requirement` | • **US03** (`On-going → Delivered` khi khách đã ký biên bản): `deliver.py`, `deliver.js`, `test_us03_deliver.py`<br>• Viết toàn bộ tài liệu **Requirement** (`docs/requirement/`) & **Design 02 – API contract** | • Requirement & API contract: **12/12**<br>• US03 + Test: **16–17/12**<br>• Requirement bản cuối: **19/12** |
| **Nguyễn Thị Thùy Trang**<br>(`3120224154`) | `feature/us02-05`<br>`docs/design` | • **US02** (Chi tiết hợp đồng) & **US05** (Lập biên bản bàn giao)<br>• Viết Design 03 (Sequence), Design 04 (Màn hình) & tổng hợp **Design** (`docs/design/`) | • Khung chi tiết & Design 03–04: **12–13/12**<br>• US02, US05 + Test: **16–17/12**<br>• Design bản cuối: **19/12** |
| **Thepsoulivong Syvone**<br>(`3120224193`) | `feature/us07-auth` | • **US07** (Khách ký biên bản): `handover_sign.py`, `handover_sign.js`, `test_us07_handover_sign.py`<br>• Giao diện chung (`index.html`, `style.css`, `common.js`), phân quyền (`auth.py`) & khung test (`base.py`)<br>• Tổng hợp báo cáo test (`docs/test-report/tong_hop.md`) & chạy thử toàn hệ thống | • UI chung, `auth.py`, `base.py`: **13/12**<br>• US07 + Test: **16–17/12**<br>• Báo cáo test & Chạy thử: **18–20/12** |
| **Lê Thị Mỹ Châu**<br>(`3120224016`) | `feature/us01-06`<br>`docs/release-notes` | • **US01** (Danh sách & lọc hợp đồng) & **US06** (Thiết bị trong biên bản)<br>• Viết **Release Notes** (`docs/release-notes/`), cập nhật `README.md` & kiểm tra Requirement với sản phẩm thực tế | • US01, US06 + Test: **16–17/12**<br>• Kiểm tra Req & Release Notes: **19–20/12** |
