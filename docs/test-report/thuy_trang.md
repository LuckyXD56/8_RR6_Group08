# Báo cáo Unit Test – Thùy Trang (US02 & US05)

| Mã ca | Chức năng | Kỳ vọng | Thực tế |
|---|---|---|---|
| UT-US02-01..05 | US02 | 200 / có biên bản / không biên bản / 404 / 403 | **5/5 pass (OK)** |
| UT-US05-01..07 | US05 | 200 / 409 / 400 / 400 / 409 / 404 / 403 | **7/7 pass (OK)** |

- Tổng kết: `Ran 12 tests — OK` (12/12 đạt 100% sau khi đồng bộ wrapper `handle_get_contract_detail` và `handle_create_handover` với `backend/server.py`).
- Lệnh chạy kiểm thử:
  `python -m unittest tests/test_us02_contract_detail.py tests/test_us05_handover_create.py -v`
