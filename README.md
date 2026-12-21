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
│   │   ├── contracts_list.py      # US01 (Mỹ Châu): Danh sách & lọc hợp đồng (BR06)
│   │   ├── contract_detail.py     # US02 (Thùy Trang): Chi tiết hợp đồng
│   │   ├── deliver.py             # US03 (Bounsavath): On-going -> Delivered
│   │   ├── handover_create.py     # US05 (Thùy Trang): Lập biên bản bàn giao
│   │   ├── handover_items.py      # US06 (Mỹ Châu): Thêm/sửa/xóa thiết bị bàn giao (BR05, BR06)
│   │   └── handover_sign.py       # US07 (Syvone & Mỹ Châu): Xem/ký biên bản & API động /api/renter/my-handover
│   ├── server.py                  # Python http.server phục vụ frontend/ và nạp route tự động
│   ├── db.py                      # Kết nối PyMySQL & hàm đọc dùng chung
│   ├── auth.py                    # Phân quyền (Syvone)
│   ├── config.example.py          # Tệp cấu hình mẫu (sao chép thành backend/config.py)
│   └── requirements.txt           # pymysql>=1.1.0
├── frontend/
│   ├── index.html                 # Khung giao diện chung & chuyển tài khoản mô phỏng
│   ├── css/style.css
│   ├── pages/
│   │   ├── contracts_list.html    # Trang US01 (Mỹ Châu): Danh sách & lọc hợp đồng
│   │   └── contract_detail.html   # Trang chi tiết hợp đồng & biên bản bàn giao (phân tách Admin/Staff & Renter, gọi API động)
│   └── js/
│       ├── common.js              # Hàm fetch dùng chung (gửi header X-User-Id) & bộ chuyển tài khoản (hỗ trợ lọc Renter)
│       ├── contracts_list.js      # US01 (Mỹ Châu): Hiển thị & lọc danh sách hợp đồng
│       ├── complete.js            # US04 (Phimmasone): vùng #complete-area
│       ├── handover_items.js      # US06 (Mỹ Châu): vùng #items-area (BR05, BR06, tự tải qua sự kiện rr6:contractLoaded)
│       └── ...                    # Các tệp JS cho US02, US03, US05, US07
├── tests/
│   ├── base.py                    # Lớp cơ sở nạp schema.sql & seed.sql vào rr6_group08_test
│   ├── test_us01_contracts_list.py # Unit test US01 (Mỹ Châu - 5 ca, pass)
│   ├── test_us04_complete.py      # Unit test US04 (Phimmasone - 6 ca)
│   ├── test_us06_handover_items.py # Unit test US06 (Mỹ Châu - 7 ca, pass)
│   ├── test_database.py           # Unit test dữ liệu mẫu & UNIQUE (Phimmasone - 2 ca)
│   └── test_us*.py                # Các tệp unit test cho thành viên khác
├── docs/
│   ├── requirement/               # Tài liệu Requirement (Bounsavath)
│   ├── design/                    # Design 01 (Phimmasone), 02 (Bounsavath), 03–04 (Thùy Trang)
│   ├── test-report/               # Báo cáo test từng người (vd: my_chau.md) & tổng hợp (Syvone)
│   ├── release-notes/             # Release Notes (Mỹ Châu - RELEASE_NOTES.md)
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
git clone [https://github.com/LuckyXD56/8_RR6_Group08.git](https://github.com/LuckyXD56/8_RR6_Group08.git)
cd 8_RR6_Group08
pip install -r backend/requirements.txt
```

### Bước 2: Cấu hình kết nối CSDL
Sao chép `backend/config.example.py` thành `backend/config.py` và chỉnh thông tin máy chủ MySQL cục bộ:
```bash
copy backend\config.example.py backend\config.py
```
> **Lưu ý:** Không commit `backend/config.py` lên GitHub (đã được loại trừ trong `.gitignore`).

### Bước 3: Tạo cơ sở dữ liệu MySQL & nạp dữ liệu mẫu
- **Cách 1 (Dòng lệnh MySQL):**
```bash
mysql -u root -p < database/schema.sql
mysql -u root -p rr6_group08 < database/seed.sql
```
- **Cách 2 (MySQL Workbench):** Mở lần lượt `database/schema.sql` và `database/seed.sql`, sau đó bấm chạy (biểu tượng tia sét).
- **Cách 3 (Python / PyMySQL trên Windows nếu chưa thêm `mysql` vào PATH):**
```powershell
python -c "import pymysql, pathlib, sys; from pymysql.constants import CLIENT; sys.path.insert(0, 'backend'); import config; c=config.DB_CONFIG; conn=pymysql.connect(host=c['host'], port=c.get('port',3306), user=c['user'], password=c['password'], autocommit=True, client_flag=CLIENT.MULTI_STATEMENTS); cur=conn.cursor(); [cur.execute(pathlib.Path(p).read_text(encoding='utf-8')) or [cur.nextset() for _ in iter(cur.nextset, None)] for p in ('database/schema.sql','database/seed.sql')]; print('OK - da tao xong database rr6_group08!')"
```
> **Lưu ý:** Nếu đọc file SQL bằng Python thì cần bật `CLIENT.MULTI_STATEMENTS` (không dùng `.split(';')`) vì trong `database/schema.sql` có dấu `;` trong dòng chú thích tiếng Việt.

*(Xem thêm chi tiết tại [database/README.md](database/README.md)).*

---

## 3. Cách chạy ứng dụng Web & Unit Test

### Chạy máy chủ Web
```bash
python backend/server.py
```
Truy cập trình duyệt tại:
- **Trang chủ:** `http://127.0.0.1:8000`
- **US01 (Danh sách & lọc hợp đồng):** `http://127.0.0.1:8000/pages/contracts_list.html`
- **US06 (Thiết bị trong biên bản bàn giao):**
  - Biên bản `#1` (Chưa ký – cho phép thêm/sửa/xóa): `http://127.0.0.1:8000/pages/contract_detail.html?id=503&hid=1`
  - Biên bản `#4` (Đã ký – khóa chỉnh sửa/xóa theo BR05): `http://127.0.0.1:8000/pages/contract_detail.html?id=506&hid=4`

### Chạy toàn bộ Unit Test
Bộ test tự động tạo CSDL riêng `rr6_group08_test` và nạp lại `seed.sql` trước mỗi ca kiểm thử:
```bash
python -m unittest discover -s tests -p "test_*.py" -v
```
Chạy riêng bộ test **US01 & US06** (12/12 ca pass):
```bash
python -m unittest tests/test_us01_contracts_list.py tests/test_us06_handover_items.py -v
```

---

## 4. Phân công nhiệm vụ, Tỷ lệ đóng góp & Quy ước nhánh GitHub (Phiên bản v2)

Mỗi thành viên viết **tối thiểu 6 ca unit test** cho phần mình phụ trách (mã `UT-USxx-yy`), làm việc trên nhánh riêng và gửi Pull Request để **Phimmasone** gộp vào `main`.

| Thành viên (MSSV) | Nhánh làm việc | Chức năng & Công việc phụ trách | Sản phẩm chính & Mốc hạn | Tỷ lệ đóng góp |
|:---|:---|:---|:---|:---:|
| **Phimmasone Khamphouvanh**<br>(`3120224192`) | `main`<br>`feature/us04` | • Khởi tạo Repo, `database/` (`schema.sql`, `seed.sql`), `server.py`, `db.py` & các file stub<br>• **US04** (`Delivered → Completed`): `complete.py`, `complete.js`, `test_us04_complete.py`, `test_database.py`<br>• Viết Design 01 (`01_kien_truc_erd.md`), ghép PR, khung slide & chạy thử README | • Nền tảng & CSDL: **11/12**<br>• Design 01: **12/12**<br>• US04 + Test: **16–17/12**<br>• Ghép nhánh & Slide: **19–21/12** | **18%** |
| **Bounsavath Ameena**<br>(`3120224190`) | `feature/us03`<br>`docs/requirement` | • **US03** (`On-going → Delivered` khi khách đã ký biên bản): `deliver.py`, `deliver.js`, `test_us03_deliver.py`<br>• Viết toàn bộ tài liệu **Requirement** (`docs/requirement/`) & **Design 02 – API contract** | • Requirement & API contract: **12/12**<br>• US03 + Test: **16–17/12**<br>• Requirement bản cuối: **19/12** | **16%** |
| **Nguyễn Thị Thùy Trang**<br>(`3120224154`) | `feature/us02-05`<br>`docs/design` | • **US02** (Chi tiết hợp đồng) & **US05** (Lập biên bản bàn giao)<br>• Viết Design 03 (Sequence), Design 04 (Màn hình) & tổng hợp **Design** (`docs/design/`) | • Khung chi tiết & Design 03–04: **12–13/12**<br>• US02, US05 + Test: **16–17/12**<br>• Design bản cuối: **19/12** | **25%** |
| **Thepsoulivong Syvone**<br>(`3120224193`) | `feature/us07-auth` | • **US07** (Khách ký biên bản): `handover_sign.py`, `handover_sign.js`, `test_us07_handover_sign.py`<br>• Giao diện chung (`index.html`, `style.css`, `common.js`), phân quyền (`auth.py`) & khung test (`base.py`)<br>• Tổng hợp báo cáo test (`docs/test-report/tong_hop.md`) & chạy thử toàn hệ thống | • UI chung, `auth.py`, `base.py`: **13/12**<br>• US07 + Test: **16–17/12**<br>• Báo cáo test & Chạy thử: **18–20/12** | **16%** |
| **Lê Thị Mỹ Châu**<br>(`3120224016`) | `feature/us01-06`<br>`docs/release-notes`<br>`main` | • **US01** (Danh sách & lọc hợp đồng) & **US06** (Thiết bị trong biên bản, tự động tải qua `rr6:contractLoaded`)<br>• Tích hợp luồng **Renter/Staff** trên `contract_detail.html`, gỡ bỏ `RENTER_HANDOVER_MAP` gán cứng<br>• Bổ sung API động `GET /api/renter/my-handover` (`backend/handlers/handover_sign.py`) ưu tiên biên bản chưa ký mới nhất; cập nhật bộ chuyển tài khoản ở `index.html`, `common.js`<br>• Viết **Release Notes** (`docs/release-notes/`), cập nhật `README.md` & kiểm tra Requirement với sản phẩm thực tế | • US01, US06 + Test (12/12 pass): **16–17/12**<br>• Kiểm tra Req, tích hợp US06–US07 & Release Notes: **19–21/12** | **25%** |
| **Tổng cộng** | | | | **100%** |

---

## 5. Các cập nhật tích hợp mới nhất (US06 & US07/BR05)

- **Backend (`backend/handlers/handover_sign.py`):** Dọn dẹp phần mã bị trùng lặp và bổ sung endpoint động `GET /api/renter/my-handover` truy vấn trực tiếp từ MySQL theo `RenterID`, sắp xếp `ORDER BY h.IsRenterSigned ASC, h.HandoverID DESC LIMIT 1` để tự động ưu tiên hiển thị biên bản **chưa ký mới nhất** của khách thuê.
- **Frontend (`frontend/pages/contract_detail.html`):** Gỡ bỏ `RENTER_HANDOVER_MAP` gán cứng; chuyển sang gọi API động khi chuyển đổi giữa các tài khoản Renter và đồng bộ URL mượt mà bằng `window.history.replaceState` không tải lại trang.
- **Frontend (`frontend/js/handover_items.js`):** Tự động tải danh sách thiết bị bàn giao (US06) theo ngữ cảnh hợp đồng thông qua lắng nghe sự kiện `rr6:contractLoaded`.
- **Giao diện chung (`frontend/index.html`, `frontend/js/common.js`):** Cập nhật thanh chuyển đổi tài khoản (User Switcher) hỗ trợ lọc theo vai trò `Renter` và gọi callback `onUserPicked` tức thì.