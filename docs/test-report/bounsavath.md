# BÁO CÁO KIỂM THỬ UNIT TEST

**Dự án:** RR6 – Xem hàng và Giao nhận  
**Nhóm:** 08  
**Người thực hiện kiểm thử:** Bounsavath Ameena  
**Phân hệ kiểm thử:** US07 – Người thuê xem và ký biên bản bàn giao

## 1. Mục tiêu kiểm thử

Kiểm tra chức năng xem và ký biên bản bàn giao của người thuê (Renter), đảm bảo hệ thống xử lý đúng quyền truy cập, kiểm tra quyền sở hữu biên bản và ngăn chặn việc ký xác nhận nhiều lần.

## 2. Phạm vi kiểm thử

- Người thuê xem biên bản bàn giao của chính mình.
- Người thuê không được xem biên bản của người thuê khác.
- Người thuê ký biên bản bàn giao của chính mình.
- Ngăn chặn ký lại biên bản đã ký.
- Admin/Staff không được ký thay người thuê.
- Kiểm tra trường hợp biên bản không tồn tại.
- Kiểm tra trường hợp người dùng chưa đăng nhập.

## 3. Môi trường kiểm thử

- Hệ điều hành: Windows
- Ngôn ngữ lập trình: Python
- Cơ sở dữ liệu: MySQL
- Host: 127.0.0.1
- Port: 3306
- File kiểm thử: `tests/test_us07_handover_sign.py`

## 4. Các trường hợp kiểm thử

| Mã test | Nội dung kiểm thử | Kết quả mong đợi | Kết quả thực tế | Đánh giá |
|---|---|---|---|---|
| UT-US07-01 | Renter xem biên bản của chính mình | HTTP 200 | HTTP 200 | Đạt |
| UT-US07-02 | Renter xem biên bản của người thuê khác | HTTP 403 | HTTP 403 | Đạt |
| UT-US07-03 | Renter ký biên bản chưa ký của mình | HTTP 200 | HTTP 200 | Đạt |
| UT-US07-04 | Ký lại biên bản đã ký | HTTP 409 | HTTP 409 | Đạt |
| UT-US07-05 | Admin/Staff ký thay người thuê | HTTP 403 | HTTP 403 | Đạt |
| UT-US07-06 | Xem biên bản không tồn tại | HTTP 404 | HTTP 404 | Đạt |
| UT-US07-07 | Renter ký biên bản của người thuê khác | HTTP 403 | HTTP 403 | Đạt |
| UT-US07-08 | Gửi yêu cầu khi chưa đăng nhập | HTTP 401 | HTTP 401 | Đạt |

## 5. Lệnh thực hiện kiểm thử

```bash
python -m unittest tests.test_us07_handover_sign -v
```

## 6. Kết quả kiểm thử

Kết quả chạy kiểm thử thực tế:

```text
Ran 8 tests in 7.430s

OK
```

- Tổng số test case: 8
- Số test case đạt: 8
- Số test case không đạt: 0
- Tỷ lệ đạt: 100%

**Kết luận:** Các trường hợp kiểm thử US07 đều đạt kết quả mong đợi. Chức năng xem và ký biên bản bàn giao đáp ứng các yêu cầu về phân quyền, quyền sở hữu biên bản và ngăn chặn việc ký xác nhận nhiều lần.

---

**Người thực hiện kiểm thử:** Bounsavath Ameena  
**Nhóm:** 08
