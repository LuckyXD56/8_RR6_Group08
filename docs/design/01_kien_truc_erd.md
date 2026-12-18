# Design 01 – Kiến trúc tổng quan, ERD, Ràng buộc và Trạng thái hợp đồng
**Phân hệ:** RR6 – Xem hàng & Giao nhận (Nhóm 08)  
**Người phụ trách:** Phimmasone Khamphouvanh (MSSV: 3120224192)

---

## 1. Kiến trúc tổng quan hệ thống

Hệ thống được tổ chức theo mô hình **3 lớp (Presentation – Business Logic/Handlers – Data Access/MySQL)**:

```text
+-------------------------------------------------------------------+
|  Tầng Giao diện (frontend/)                                       |
|  - HTML / CSS / JavaScript thuần                                  |
|  - Giao tiếp với Backend qua hàm fetch dùng chung (common.js)     |
|  - Gửi kèm header `X-User-Id` để xác định người dùng hiện tại     |
+---------------------------------+---------------------------------+
                                  | HTTP + JSON
                                  v
+-------------------------------------------------------------------+
|  Tầng Xử lý nghiệp vụ (backend/)                                  |
|  - `server.py`: nạp tự động `ROUTES` trong `backend/handlers/`    |
|  - `auth.py`: kiểm tra vai trò (Admin / Staff / Renter)           |
|  - `handlers/*.py`: tách hàm nghiệp vụ thuần để unit test         |
+---------------------------------+---------------------------------+
                                  | PyMySQL (DictCursor)
                                  v
+-------------------------------------------------------------------+
|  Tầng Dữ liệu (database/ + backend/db.py)                         |
|  - `db.py`: mở kết nối và các hàm đọc dùng chung                  |
|  - MySQL 8.0 / MariaDB (`rr6_group08`)                            |
+-------------------------------------------------------------------+
```

---

## 2. Sơ đồ CSDL quan hệ (ERD)

![Sơ đồ ERD phân hệ RR6](erd_rr6.png)

### Quan hệ giữa các bảng
- **`Contracts` – `Contract_Status` (1 – 1):** mỗi hợp đồng có đúng một trạng thái hiện tại (`On-going`, `Delivered`, hoặc `Completed`).
- **`Contracts` – `Handovers` (1 – 1):** ràng buộc `UNIQUE` trên cột `Handovers.ContractID` đảm bảo mỗi hợp đồng chỉ có tối đa một biên bản bàn giao (BR02).
- **`Handovers` – `Handover_Items` (1 – N):** mỗi biên bản gồm nhiều thiết bị/nội thất; xóa biên bản sẽ tự động xóa thiết bị con (`ON DELETE CASCADE`).
- **`Users` – `Contracts` / `Handovers`:** liên kết khách thuê (`RenterID`) và nhân viên lập biên bản (`StaffID`).
- **`Rooms` – `Contracts` (1 – N)** và **`Contracts` – `Payments` (1 – N):** dữ liệu mô phỏng từ các phân hệ khác (`RR2`, `RR3`, `RR4`).

---

## 3. Mô tả bảng và Ràng buộc nghiệp vụ (BR01–BR06)

| Bảng | Khóa chính / Khóa ngoại / Ràng buộc | Ý nghĩa & Quy tắc liên quan |
|:---|:---|:---|
| `Users` *(mô phỏng RR2)* | `UserID` (PK), `Role` (`Admin`/`Staff`/`Renter`) | Mô phỏng danh sách người dùng và vai trò phân quyền (BR06). |
| `Rooms` *(mô phỏng RR3)* | `RoomID` (PK), `MonthlyRent` | Thông tin phòng hiển thị ở màn hình chi tiết hợp đồng (US02). |
| `Contracts` *(mô phỏng)* | `ContractID` (PK), `RoomID` (FK), `RenterID` (FK) | Hợp đồng thuê liên kết phòng và khách thuê. |
| `Payments` *(mô phỏng RR4)* | `PaymentID` (PK), `ContractID` (FK) | Các khoản thanh toán theo hợp đồng (US02). |
| `Contract_Status` *(RR6)* | `ContractID` (PK, FK), `Status` (`ENUM`) | Lưu trạng thái một chiều của hợp đồng (BR01). |
| `Handovers` *(RR6)* | `HandoverID` (PK), `ContractID` (`FK, UNIQUE`), `StaffID` (FK) | Biên bản bàn giao phòng; `WaterMeter >= 0`, `ElectricMeter >= 0`, `IsRenterSigned` mặc định `FALSE` (BR02, BR03, BR05). |
| `Handover_Items` *(RR6)* | `ItemID` (PK), `HandoverID` (`FK ON DELETE CASCADE`) | Chi tiết nội thất/thiết bị (`Quantity >= 1`); khóa chỉnh sửa khi `IsRenterSigned = TRUE` (BR05). |

---

## 4. Sơ đồ trạng thái hợp đồng (BR01 & BR04)

```text
  [On-going]
      |
      |  Điều kiện chuyển (US03 - BR04):
      |  • Người thực hiện là Admin hoặc Staff (BR06)
      |  • Đã có biên bản bàn giao (Handovers)
      |  • Khách thuê đã ký xác nhận (IsRenterSigned = TRUE)
      v
  [Delivered]
      |
      |  Điều kiện chuyển (US04 - BR01):
      |  • Người thực hiện là Admin hoặc Staff (BR06)
      |  • Hợp đồng đang ở trạng thái Delivered
      |  • Không cho phép nhảy bước On-going -> Completed hoặc quay lui
      v
  [Completed]  (Trạng thái kết thúc - không chuyển tiếp, không quay lại)
```
