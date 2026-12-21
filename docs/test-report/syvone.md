
# Báo cáo Unit Test – Thepsoulivong Syvone

**Phân hệ:** RR6 – Authentication & Authorization (Nhóm 08)

**Phạm vi kiểm thử:**
- `backend/auth.py`
- Hàm `get_current_user()`
- Hàm `require_roles()`
- `tests/test_auth.py`

## 1. Mục tiêu kiểm thử

Kiểm tra chức năng xác định người dùng hiện tại thông qua HTTP Header `X-User-Id` và kiểm tra quyền truy cập theo vai trò người dùng.

## 2. Danh sách các ca kiểm thử

| Mã ca | Chức năng kiểm thử | Kết quả mong đợi |
|---|---|---|
| UT-AUTH-01 | Thiếu X-User-Id | Trả về None |
| UT-AUTH-02 | X-User-Id hợp lệ | Trả về thông tin người dùng |
| UT-AUTH-03 | Truyền kết nối CSDL | Kết nối được truyền đúng |
| UT-AUTH-04 | Người dùng chưa đăng nhập | Phát sinh AuthError |
| UT-AUTH-05 | Người dùng có vai trò hợp lệ | Cho phép truy cập |
| UT-AUTH-06 | Người dùng không đủ quyền | Phát sinh ForbiddenError |

## 3. Môi trường kiểm thử

- Ngôn ngữ: Python
- Framework: unittest (Python Standard Library)
- Phương pháp: Unit Testing
- Database: Mock đối tượng get_user, không truy cập CSDL thật.

## 4. Lệnh chạy kiểm thử

```bash
python -m unittest tests.test_auth -v
```

## 5. Kết quả kiểm thử thực tế

Cập nhật phần này sau khi chạy kiểm thử thành công:

- Tổng số ca kiểm thử: 6
- Số ca đạt: Chờ chạy kiểm thử
- Số ca không đạt: Chờ chạy kiểm thử
- Tỷ lệ đạt: Chờ chạy kiểm thử

## 6. Kết luận

Bộ kiểm thử được xây dựng để xác minh chức năng xác định người dùng và kiểm tra phân quyền theo vai trò trong hệ thống RR6.

Kết luận cuối cùng sẽ được cập nhật dựa trên kết quả chạy Unit Test thực tế.
