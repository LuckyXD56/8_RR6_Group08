# BÁO CÁO KIỂM THỬ UNIT TEST

**Dự án:** RR6 – Xem hàng và Giao nhận  
**Nhóm:** 08  
**Người thực hiện kiểm thử:** Bounsavath Ameena  
**Phân hệ kiểm thử:** US03 – Chuyển trạng thái hợp đồng sang Delivered; US07 – Người thuê xem và ký biên bản bàn giao

## 1. Mục tiêu kiểm thử

Kiểm tra tính đúng đắn của hai chức năng trong hệ thống RR6:

- **US03:** Kiểm tra chức năng chuyển trạng thái hợp đồng từ `On-going` sang `Delivered`, đảm bảo chỉ Admin và Staff có quyền thực hiện và hợp đồng đáp ứng đầy đủ điều kiện bàn giao.
- **US07:** Kiểm tra chức năng xem và ký biên bản bàn giao của người thuê (Renter), đảm bảo hệ thống xử lý đúng quyền truy cập, quyền sở hữu biên bản và ngăn chặn việc ký xác nhận nhiều lần.

## 2. Phạm vi kiểm thử

### 2.1. US03 – Chuyển trạng thái hợp đồng sang Delivered

- Chuyển hợp đồng từ On-going sang Delivered thành công.
- Kiểm tra mã hợp đồng không hợp lệ.
- Kiểm tra hợp đồng không tồn tại.
- Kiểm tra hợp đồng không ở trạng thái On-going.
- Kiểm tra hợp đồng chưa có biên bản bàn giao.
- Kiểm tra người thuê chưa ký xác nhận.
- Kiểm tra quyền truy cập của người dùng không được phép.

### 2.2. US07 – Người thuê xem và ký biên bản bàn giao

- Người thuê xem biên bản bàn giao của chính mình.
- Người thuê không được xem biên bản của người thuê khác.
- Người thuê ký biên bản bàn giao của chính mình.
- Ngăn chặn ký lại biên bản đã ký.
- Admin/Staff không được ký thay người thuê.
- Kiểm tra trường hợp biên bản không tồn tại.
- Kiểm tra người thuê ký biên bản của người thuê khác.
- Kiểm tra trường hợp người dùng chưa đăng nhập.

## 3. Môi trường kiểm thử

- Hệ điều hành: Windows
- Ngôn ngữ lập trình: Python
- Cơ sở dữ liệu: MySQL
- Host: 127.0.0.1
- Port: 3306
- Framework kiểm thử: unittest

**Các file kiểm thử:**

- US03: `tests/test_us03_deliver.py`
- US07: `tests/test_us07_handover_sign.py`

## 4. Các trường hợp kiểm thử

### 4.1. Kết quả kiểm thử US03

| Mã test | Nội dung kiểm thử | Kết quả |
|---|---|---|
| UT-US03-01 | Chuyển hợp đồng từ On-going sang Delivered thành công | PASS |
| UT-US03-02 | Kiểm tra mã hợp đồng không hợp lệ | PASS |
| UT-US03-03 | Kiểm tra hợp đồng không tồn tại | PASS |
| UT-US03-04 | Kiểm tra hợp đồng không ở trạng thái On-going | PASS |
| UT-US03-05 | Kiểm tra hợp đồng chưa có biên bản bàn giao | PASS |
| UT-US03-06 | Kiểm tra người thuê chưa ký xác nhận | PASS |
| UT-US03-07 | Kiểm tra quyền truy cập của người dùng | PASS |

**Kết quả US03:**

- Tổng số test case: 7
- Số test case đạt: 7
- Số test case không đạt: 0
- Tỷ lệ đạt: 100%

### 4.2. Kết quả kiểm thử US07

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

**Kết quả US07:**

- Tổng số test case: 8
- Số test case đạt: 8
- Số test case không đạt: 0
- Tỷ lệ đạt: 100%

## 5. Lệnh thực hiện kiểm thử

**Kiểm thử US03:**

```powershell
$env:PYTHONPATH = "$PWD\backend"
py -m unittest discover -s tests -p "test_us03_deliver.py" -v
```

**Kiểm thử US07:**

```powershell
$env:PYTHONPATH = "$PWD\backend"
py -m unittest discover -s tests -p "test_us07_handover_sign.py" -v
```

**Kiểm thử toàn bộ dự án:**

```powershell
$env:PYTHONPATH = "$PWD\backend"
py -m unittest discover -s tests -p "test_*.py" -v
```

## 6. Tổng hợp kết quả kiểm thử

| Phân hệ | Tổng số test case | PASS | FAIL | Tỷ lệ đạt |
|---|---:|---:|---:|---:|
| US03 | 7 | 7 | 0 | 100% |
| US07 | 8 | 8 | 0 | 100% |
| **Tổng cộng** | **15** | **15** | **0** | **100%** |

**Kết quả kiểm thử toàn bộ dự án (lần chạy gần nhất):**

```text
Ran 35 tests in 43.830s

OK
```

Kết quả trên cho thấy toàn bộ 35 test case của các phân hệ được kiểm thử trong lần chạy tổng hợp đều đạt yêu cầu.

## 7. Kết luận

Qua quá trình kiểm thử, hai chức năng US03 và US07 đều đạt kết quả mong đợi.

- **US03:** Chức năng chuyển trạng thái hợp đồng sang Delivered hoạt động đúng theo các điều kiện nghiệp vụ và quy định phân quyền.
- **US07:** Chức năng xem và ký biên bản bàn giao đảm bảo quyền truy cập, quyền sở hữu biên bản và ngăn chặn việc ký xác nhận nhiều lần.

Kết quả kiểm thử riêng hai phân hệ US03 và US07 đạt 15/15 test case (100%). Ngoài ra, lần chạy kiểm thử tổng hợp gần nhất của dự án đạt 35/35 test case (100%).
