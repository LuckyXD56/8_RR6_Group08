# Báo cáo Unit Test – Phimmasone Khamphouvanh
**MSSV:** 3120224192  
**Phân hệ:** RR6 – Xem hàng & Giao nhận (Nhóm 08)  
**Phạm vi kiểm thử:** CSDL & dữ liệu mẫu (`database/schema.sql`, `database/seed.sql`) và chức năng US04 (`Delivered → Completed` trong `backend/handlers/complete.py`)

---

## 1. Bảng kết quả chi tiết các ca kiểm thử

| Mã ca | Chức năng | Người viết | Kết quả mong đợi | Kết quả thực tế | Đánh giá |
|:---|:---|:---|:---|:---|:---:|
| `UT-DB-01` | Dữ liệu mẫu (`seed.sql`) | Phimmasone | Đủ 1 Admin, 1 Staff, 3 Renter, 3 phòng, 6 hợp đồng phủ 6 tình huống, mỗi HĐ có ít nhất 1 thanh toán | Khớp 100% dữ liệu mẫu trong MySQL | Đạt |
| `UT-DB-02` | Ràng buộc CSDL (`schema.sql`) | Phimmasone | Thêm biên bản thứ 2 cho cùng `ContractID` (503) bị CSDL từ chối (`UNIQUE`) | Bị chặn với `pymysql.IntegrityError` | Đạt |
| `UT-US04-01` | US04 (`Delivered → Completed`) | Phimmasone | Hợp đồng `Delivered` (#505) chuyển sang `Completed` thành công (`200`) | Chuyển trạng thái thành công, CSDL cập nhật `Completed` | Đạt |
| `UT-US04-02` | US04 (Chặn nhảy bước) | Phimmasone | Hợp đồng `On-going` (#504) chuyển thẳng `Completed` bị từ chối (`400`), trạng thái giữ nguyên | Bị từ chối (`ValueError` / HTTP `400`), giữ nguyên `On-going` | Đạt |
| `UT-US04-03` | US04 (Chặn gọi lại) | Phimmasone | Hợp đồng đã `Completed` (#506) gọi lại bị từ chối (`400`) | Bị từ chối (`ValueError` / HTTP `400`), giữ nguyên `Completed` | Đạt |
| `UT-US04-04` | US04 (Phân quyền BR06) | Phimmasone | Người dùng vai trò `Renter` (#102) gọi chức năng bị từ chối (`403`) | Bị chặn với `ForbiddenError` / HTTP `403`, giữ nguyên `Delivered` | Đạt |
| `UT-US04-05` | US04 (Không tồn tại) | Phimmasone | Mã hợp đồng không tồn tại (#9999) thông báo không tìm thấy (`404`) | Trả về `LookupError` / HTTP `404` kèm thông báo rõ | Đạt |
| `UT-US04-06` | US04 (Gọi 2 lần liên tiếp) | Phimmasone | Lần 1 thành công (`200`), lần 2 bị từ chối (`400`), dữ liệu không đổi | Lần 1 `200 Completed`, lần 2 `400`, dữ liệu giữ nguyên | Đạt |

**Tổng kết:** `8/8` ca kiểm thử đạt (**100%**).

---

## 2. Lệnh chạy và Log kết quả thực tế

```bash
python -m unittest discover -s tests -p "test_*.py" -v
```

```text
test_ut_db_01_seed_has_all_six_contract_scenarios (test_database.TestDatabaseSchemaAndSeed.test_ut_db_01_seed_has_all_six_contract_scenarios)
UT-DB-01: dữ liệu mẫu có đủ 6 tình huống hợp đồng, người dùng và thanh toán như quy định. ... ok
test_ut_db_02_handover_contract_unique_constraint (test_database.TestDatabaseSchemaAndSeed.test_ut_db_02_handover_contract_unique_constraint)
UT-DB-02: thêm biên bản thứ hai cho cùng một hợp đồng bị CSDL từ chối (UNIQUE). ... ok
test_ut_us04_01_delivered_to_completed_success (test_us04_complete.TestUS04CompleteContract.test_ut_us04_01_delivered_to_completed_success)
UT-US04-01: hợp đồng Delivered (505) chuyển sang Completed thành công. ... ok
test_ut_us04_02_ongoing_skip_to_completed_rejected (test_us04_complete.TestUS04CompleteContract.test_ut_us04_02_ongoing_skip_to_completed_rejected)
UT-US04-02: hợp đồng On-going (504) chuyển thẳng Completed bị từ chối, trạng thái giữ nguyên. ... ok
test_ut_us04_03_already_completed_rejected (test_us04_complete.TestUS04CompleteContract.test_ut_us04_03_already_completed_rejected)
UT-US04-03: hợp đồng đã Completed (506) gọi lại bị từ chối. ... ok
test_ut_us04_04_renter_forbidden (test_us04_complete.TestUS04CompleteContract.test_ut_us04_04_renter_forbidden)
UT-US04-04: người dùng vai trò Renter gọi chức năng bị từ chối (403). ... ok
test_ut_us04_05_contract_not_found (test_us04_complete.TestUS04CompleteContract.test_ut_us04_05_contract_not_found)
UT-US04-05: mã hợp đồng không tồn tại (9999) báo không tìm thấy (404). ... ok
test_ut_us04_06_double_call_second_rejected (test_us04_complete.TestUS04CompleteContract.test_ut_us04_06_double_call_second_rejected)
UT-US04-06: gọi hai lần liên tiếp trên HĐ 505: lần hai bị từ chối, dữ liệu không đổi. ... ok

----------------------------------------------------------------------
Ran 8 tests in 2.546s

OK
```
