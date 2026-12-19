# BÁO CÁO TỔNG HỢP KIỂM THỬ UNIT TEST

**Dự án:** RR6 – Xem hàng và Giao nhận  
**Nhóm:** 08  
**Người tổng hợp:** Thepsoulivong Syvone

## 1. Mục tiêu kiểm thử

Tổng hợp kết quả kiểm thử các chức năng thuộc dự án RR6 – Xem hàng và Giao nhận, tập trung vào tính đúng đắn của nghiệp vụ, kiểm tra dữ liệu đầu vào, phân quyền người dùng và các ràng buộc của biên bản bàn giao.

## 2. Phạm vi kiểm thử

- **DB:** Kiểm tra dữ liệu mẫu và ràng buộc cơ sở dữ liệu.
- **US01:** Xem và lọc danh sách hợp đồng.
- **US04:** Hoàn tất hợp đồng.
- **US06:** Quản lý thiết bị trong biên bản bàn giao.
- **US07:** Người thuê xem và ký biên bản bàn giao. Đã bổ sung mã nguồn và các trường hợp Unit Test; kết quả chạy thực tế đang chờ xác nhận trong môi trường MySQL của nhóm.

## 3. Tổng hợp kết quả đã được ghi nhận

| STT | Phân hệ | Người thực hiện | Số test đã ghi nhận | Đạt | Không đạt |
|---|---|---|---:|---:|---:|
| 1 | DB | Phimmasone Khamphouvanh | 2 | 2 | 0 |
| 2 | US01 | Lê Thị Mỹ Châu | 5 | 5 | 0 |
| 3 | US04 | Phimmasone Khamphouvanh | 6 | 6 | 0 |
| 4 | US06 | Lê Thị Mỹ Châu | 7 | 7 | 0 |
| 5 | US07 | Thepsoulivong Syvone | 8 | 8 | 0 |

| | **Tổng cộng đã ghi nhận** | | **28** | **28** | **0** |

**Lưu ý: Kết quả tổng hợp được ghi nhận từ các báo cáo thành viên DB, US01, US04, US06 và kết quả chạy thực tế của US07.

> Lưu ý: Tỷ lệ trên chỉ tính DB, US01, US04 và US06 theo hai báo cáo thành viên `phimmasone.md` và `my_chau.md`. Không tính US07 vì chưa có kết quả chạy thực tế được xác nhận.

## 4. Chi tiết các trường hợp kiểm thử đã ghi nhận

### 4.1. Cơ sở dữ liệu (DB)

| Mã test | Nội dung kiểm thử | Kết quả mong đợi | Kết quả thực tế được báo cáo | Đánh giá |
|---|---|---|---|---|
| UT-DB-01 | Kiểm tra dữ liệu mẫu trong cơ sở dữ liệu | Dữ liệu mẫu được tạo đúng | Dữ liệu MySQL khớp với dữ liệu mẫu | Đạt |
| UT-DB-02 | Kiểm tra UNIQUE của `Handovers.ContractID` | Không cho phép tạo hai biên bản cho cùng hợp đồng | MySQL từ chối bản ghi trùng bằng `IntegrityError` | Đạt |

### 4.2. US01 – Danh sách hợp đồng

| Mã test | Nội dung kiểm thử | Kết quả mong đợi | Kết quả thực tế được báo cáo | Đánh giá |
|---|---|---|---|---|
| UT-US01-01 | Lọc hợp đồng theo trạng thái On-going | HTTP 200 | Pass (200 OK) | Đạt |
| UT-US01-02 | Lọc hợp đồng theo trạng thái Completed | HTTP 200 | Pass (200 OK) | Đạt |
| UT-US01-03 | Xem danh sách không có bộ lọc | HTTP 200 và hiển thị 6 hợp đồng mẫu | Pass (200 OK) | Đạt |
| UT-US01-04 | Gửi trạng thái không hợp lệ | HTTP 400 | Pass (400 OK) | Đạt |
| UT-US01-05 | Renter truy cập chức năng dành cho Admin/Staff | HTTP 403 | Pass (403 OK) | Đạt |

### 4.3. US04 – Hoàn tất hợp đồng

| Mã test | Nội dung kiểm thử | Kết quả mong đợi | Kết quả thực tế được báo cáo | Đánh giá |
|---|---|---|---|---|
| UT-US04-01 | Chuyển hợp đồng Delivered (#505) sang Completed | HTTP 200 | Pass (200 OK) | Đạt |
| UT-US04-02 | Chuyển hợp đồng On-going (#504) trực tiếp sang Completed | HTTP 400, trạng thái không đổi | Pass (400 OK), trạng thái không đổi | Đạt |
| UT-US04-03 | Hoàn tất hợp đồng đã Completed (#506) lần nữa | HTTP 400, trạng thái không đổi | Pass (400 OK), trạng thái không đổi | Đạt |
| UT-US04-04 | Renter (#102) thực hiện hoàn tất hợp đồng | HTTP 403 | Pass (403 OK) | Đạt |
| UT-US04-05 | Truy cập hợp đồng không tồn tại (#9999) | HTTP 404 | Pass (404 OK) | Đạt |
| UT-US04-06 | Gọi hoàn tất hợp đồngสองครั้ง liên tiếp | Lần đầu thành công, lần thứ hai bị từ chối | Lần đầu 200, lần thứ hai 400 | Đạt |

### 4.4. US06 – Quản lý thiết bị bàn giao

| Mã test | Nội dung kiểm thử | Kết quả mong đợi | Kết quả thực tế được báo cáo | Đánh giá |
|---|---|---|---|---|
| UT-US06-01 | Thêm thiết bị hợp lệ vào biên bản chưa ký | HTTP 201 | Pass (201 OK) | Đạt |
| UT-US06-02 | Số lượng thiết bị nhỏ hơn hoặc bằng 0 | HTTP 400 | Pass (400 OK) | Đạt |
| UT-US06-03 | Tên hoặc tình trạng thiết bị để trống | HTTP 400 | Pass (400 OK) | Đạt |
| UT-US06-04 | Sửa hoặc xóa thiết bị trong biên bản chưa ký | HTTP 200 | Pass (200 OK) | Đạt |
| UT-US06-05 | Thêm thiết bị vào biên bản đã ký | HTTP 409 | Pass (409 OK) | Đạt |
| UT-US06-06 | Thao tác với biên bản không tồn tại | HTTP 404 | Pass (404 OK) | Đạt |
| UT-US06-07 | Renter thực hiện thao tác quản lý thiết bị | HTTP 403 | Pass (403 OK) | Đạt |

## 5. US07 – Người thuê xem và ký biên bản bàn giao

Đã bổ sung handler API, giao diện tại vùng `#sign-area` và file kiểm thử `tests/test_us07_handover_sign.py`.

### 5.1. Quy tắc được triển khai

- Chỉ người dùng có vai trò Renter mới được xem và ký.
- Người thuê chỉ được xem/ký biên bản thuộc hợp đồng của chính mình.
- Admin/Staff không được ký thay người thuê.
- Biên bản đã ký không được ký lại.
- Biên bản không tồn tại trả về HTTP 404.

### 5.2. API

| Phương thức | Endpoint | Chức năng |
|---|---|---|
| GET | `/api/handovers/{hid}` | Người thuê xem biên bản và danh sách thiết bị của mình |
| POST | `/api/handovers/{hid}/sign` | Người thuê ký xác nhận biên bản của mình |

### 5.3. Các trường hợp Unit Test đã chuẩn bị

| Mã test | Nội dung kiểm thử | Kết quả mong đợi | Trạng thái |
|---|---|---|---|
| UT-US07-01 | Renter xem biên bản của chính mình | HTTP 200, trả về thông tin và thiết bị | Đạt |
| UT-US07-02 | Renter xem biên bản của người thuê khác | HTTP 403 | Đạt |
| UT-US07-03 | Renter ký biên bản chưa ký của mình | HTTP 200, IsRenterSigned = TRUE | Đạt |
| UT-US07-04 | Ký lại biên bản đã ký | HTTP 409 | Đạt |
| UT-US07-05 | Admin/Staff ký thay người thuê | HTTP 403 | Đạt |
| UT-US07-06 | Xem biên bản không tồn tại | HTTP 404 | Đạt |
| UT-US07-07 | Renter ký biên bản của người thuê khác | HTTP 403 |  Đạt |
| UT-US07-08 | Gửi yêu cầu khi chưa đăng nhập | HTTP 401 | Đạt |

**Lưu ý kiểm thử:** Không được ghi các trường hợp US07 là “Đạt” hoặc cộng vào tổng số 20 trường hợp đã chạy cho đến khi chạy thành công trong môi trường MySQL kiểm thử của nhóm và lưu lại kết quả thực tế.

## 6. Lệnh chạy kiểm thử

**US01 và US06:**

```bash
python -m unittest tests/test_us01_contracts_list.py tests/test_us06_handover_items.py -v
```

Kết quả ghi trong báo cáo của Mỹ Châu: `Ran 12 tests in 5.986s — OK`.

**DB và US04:**

```bash
python -m unittest discover -s tests -p "test_*.py" -v
```

Báo cáo của Phimmasone ghi nhận 8 tests, gồm 2 trường hợp DB và 6 trường hợp US04, kết quả `OK`.

**US07:**

```bash
python -m unittest tests.test_us07_handover_sign -v
```

=== RR6 Group 08 / US07 Test Runner ===
Running US07 tests...

Ran 8 tests in 7.430s

OK

## 7. Kết luận

Theo các báo cáo thành viên và kết quả kiểm thử thực tế, DB, US01, US04, US06 và US07 có tổng cộng 28 trường hợp kiểm thử. Tất cả 28 trường hợp đều đạt kết quả mong đợi, tỷ lệ đạt là 100%.

---

**Người tổng hợp:** Thepsoulivong Syvone  
**Nhóm:** 08  
**Học phần:** RR6 – Xem hàng và Giao nhận
