# Báo cáo Unit Test – Lê Thị Mỹ Châu (MSSV: 3120224016)
- **Phạm vi phụ trách:** US01 (`backend/handlers/contracts_list.py`), US06 (`backend/handlers/handover_items.py`), `RELEASE_NOTES.md`, `README.md`.
- **Lệnh chạy kiểm thử:** `python -m unittest tests/test_us01_contracts_list.py tests/test_us06_handover_items.py -v`
- **Kết quả chạy thực tế:** `Ran 12 tests in 5.986s — OK` (Tỷ lệ đạt: **12/12 = 100%**).
| Mã ca | Chức năng | Người viết | Kết quả mong đợi | Kết quả thực tế | Trạng thái |
|---|---|---|---|---|---|
| UT-US01-01 | US01 – Lọc `On-going` | Mỹ Châu | HTTP 200, chỉ trả hợp đồng On-going | Pass (`200 ok`) | Đạt |
| UT-US01-02 | US01 – Lọc `Completed` | Mỹ Châu | HTTP 200, chỉ trả hợp đồng Completed | Pass (`200 ok`) | Đạt |
| UT-US01-03 | US01 – Không lọc | Mỹ Châu | HTTP 200, trả đủ 6 hợp đồng mẫu | Pass (`200 ok`) | Đạt |
| UT-US01-04 | US01 – Trạng thái sai | Mỹ Châu | HTTP 400, báo lỗi | Pass (`400 ok`) | Đạt |
| UT-US01-05 | US01 – Renter gọi | Mỹ Châu | HTTP 403, từ chối truy cập (BR06) | Pass (`403 ok`) | Đạt |
| UT-US06-01 | US06 – Thêm thiết bị hợp lệ (chưa ký) | Mỹ Châu | HTTP 201, thêm thành công | Pass (`201 ok`) | Đạt |
| UT-US06-02 | US06 – Số lượng `<= 0` | Mỹ Châu | HTTP 400, từ chối | Pass (`400 ok`) | Đạt |
| UT-US06-03 | US06 – Tên/tình trạng trống | Mỹ Châu | HTTP 400, từ chối | Pass (`400 ok`) | Đạt |
| UT-US06-04 | US06 – Sửa & xóa (chưa ký) | Mỹ Châu | HTTP 200, sửa và xóa thành công | Pass (`200 ok`) | Đạt |
| UT-US06-05 | US06 – Thêm trên biên bản đã ký | Mỹ Châu | HTTP 409, chặn theo BR05 | Pass (`409 ok`) | Đạt |
| UT-US06-06 | US06 – Biên bản không tồn tại | Mỹ Châu | HTTP 404, báo không tìm thấy | Pass (`404 ok`) | Đạt |
| UT-US06-07 | US06 – Renter thao tác | Mỹ Châu | HTTP 403, từ chối truy cập (BR06) | Pass (`403 ok`) | Đạt |