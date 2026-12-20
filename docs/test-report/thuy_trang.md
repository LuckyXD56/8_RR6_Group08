# Báo cáo Unit Test – Thùy Trang (US02 & US05)

| Mã ca | Chức năng | Kỳ vọng | Thực tế |
|---|---|---|---|
| UT-US02-01..05 | US02 | 200 / có biên bản / không biên bản / 404 / 403 | 2/5 pass (02, 03 ok; 01, 04, 05 lệch format/status do wrapper `server.py`) |
| UT-US05-01..07 | US05 | 200 / 409 / 400 / 400 / 409 / 404 / 403 | 5/7 pass (02..06 ok; 01, 07 còn 500 do `handover_create.py` chưa khớp `server.py`) |

- Tổng kết: `Ran 12 tests in 4.115s — FAILED (failures=5)`.
- Môi trường chạy: `D:\CNPM\cki\rr6_local_test` (chạy trực tiếp `8_RR6_Group08-main` bị chặn import do `backend\handlers\handover_sign.py` lỗi cú pháp ở nhánh khác; đã tạm tách `deliver.py` và `handover_sign.py` ở bản local, không commit 2 file tạm này).
