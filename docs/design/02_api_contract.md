# API CONTRACT – RR6: XEM HÀNG VÀ GIAO NHẬN

**Dự án:** RR6 – Xem hàng và Giao nhận  
**Nhóm:** 08
**Người tổng hợp:** Bounsavath Ameena
---

## 1. US01 – Danh sách hợp đồng và lọc theo trạng thái

### 1.1. Thông tin API

- **Endpoint:** `/api/contracts`
- **HTTP Method:** `GET`
- **Quyền truy cập:** Admin, Staff
- **Mô tả:** Lấy danh sách hợp đồng và hỗ trợ lọc theo trạng thái hợp đồng.

### 1.2. Query Parameters

| Tham số | Kiểu dữ liệu | Bắt buộc | Mô tả |
|---|---|---|---|
| status | String | Không | Trạng thái hợp đồng cần lọc: `On-going`, `Delivered`, `Completed`. Nếu bỏ trống hoặc truyền `All`/`all` thì lấy tất cả hợp đồng. |

### 1.3. Request Example

Lấy tất cả hợp đồng:

```http
GET /api/contracts
```

Lọc hợp đồng đang thực hiện:

```http
GET /api/contracts?status=On-going
```

### 1.4. Response Example

**HTTP 200 OK**

```json
{
  "ok": true,
  "data": [
    {
      "ContractID": 1,
      "Status": "On-going",
      "RoomID": 101,
      "RenterID": 5
    },
    {
      "ContractID": 2,
      "Status": "Delivered",
      "RoomID": 102,
      "RenterID": 6
    }
  ]
}
```

Nếu không có hợp đồng phù hợp:

```json
{
  "ok": true,
  "data": []
}
```

### 1.5. Error Responses

| HTTP Status | Mô tả |
|---|---|
| 400 | Giá trị status không hợp lệ. |
| 401 | Người dùng chưa đăng nhập. |
| 403 | Người dùng không có quyền Admin hoặc Staff. |
| 500 | Lỗi máy chủ hoặc cơ sở dữ liệu trong quá trình xử lý yêu cầu. |

### 1.6. Business Rules

- Chỉ Admin và Staff được phép xem danh sách hợp đồng.
- Hỗ trợ lọc theo ba trạng thái: `On-going`, `Delivered`, `Completed`.
- Nếu không truyền status, hoặc status là `All`/`all`, hệ thống trả về tất cả hợp đồng.
- Danh sách hợp đồng được sắp xếp tăng dần theo `ContractID`.

### 1.7. Unit Test Result

**Kết quả:** 5/5 test cases PASS.

---

## 2. US03 – Chuyển trạng thái hợp đồng sang Delivered

### 2.1. Thông tin API

- **Endpoint:** `/api/contracts/{id}/deliver`
- **HTTP Method:** `POST`
- **Quyền truy cập:** Admin, Staff
- **Mô tả:** Chuyển trạng thái hợp đồng từ `On-going` sang `Delivered` khi biên bản bàn giao đã được tạo và người thuê đã ký xác nhận.

### 2.2. Path Parameters

| Tham số | Kiểu dữ liệu | Bắt buộc | Mô tả |
|---|---|---|---|
| id | Integer | Có | Mã hợp đồng cần chuyển trạng thái. |

### 2.3. Request Example

```http
POST /api/contracts/1/deliver
```

Không yêu cầu Request Body.

### 2.4. Response Example

**HTTP 200 OK**

```json
{
  "ok": true,
  "data": {
    "ContractID": 1,
    "Status": "Delivered",
    "Message": "Đã chuyển trạng thái hợp đồng sang Delivered."
  }
}
```

### 2.5. Error Responses

| HTTP Status | Mô tả |
|---|---|
| 400 | Mã hợp đồng không hợp lệ: ID phải là số nguyên dương. |
| 401 | Người dùng chưa đăng nhập. |
| 403 | Người dùng không có quyền Admin hoặc Staff. |
| 404 | Không tìm thấy hợp đồng. |
| 409 | Hợp đồng không ở trạng thái On-going, chưa có biên bản bàn giao hoặc người thuê chưa ký xác nhận. |
| 500 | Lỗi máy chủ hoặc cơ sở dữ liệu trong quá trình xử lý yêu cầu. |

### 2.6. Business Rules

- Chỉ Admin và Staff được phép chuyển trạng thái hợp đồng.
- Hợp đồng phải đang ở trạng thái `On-going`.
- Hợp đồng phải có biên bản bàn giao.
- Người thuê phải ký xác nhận biên bản bàn giao trước khi chuyển trạng thái.
- Sau khi chuyển thành công, trạng thái hợp đồng được cập nhật thành `Delivered`.
- Không cho phép chuyển trạng thái lần thứ hai nếu hợp đồng không còn ở trạng thái `On-going`.

### 2.7. Unit Test Result

**Kết quả:** 7/7 test cases PASS.

---

## 3. US04 – Hoàn tất hợp đồng

### 3.1. Thông tin API

- **Endpoint:** `/api/contracts/{id}/complete`
- **HTTP Method:** `POST`
- **Quyền truy cập:** Admin, Staff
- **Mô tả:** Chuyển trạng thái hợp đồng từ `Delivered` sang `Completed` khi quá trình giao nhận và bàn giao đã hoàn tất.

### 3.2. Path Parameters

| Tham số | Kiểu dữ liệu | Bắt buộc | Mô tả |
|---|---|---|---|
| id | Integer | Có | Mã hợp đồng cần hoàn tất. |

### 3.3. Request Example

```http
POST /api/contracts/1/complete
```

Không yêu cầu Request Body.

### 3.4. Response Example

**HTTP 200 OK**

```json
{
  "ok": true,
  "data": {
    "contract_id": 1,
    "previous_status": "Delivered",
    "status": "Completed",
    "message": "Hoàn tất hợp đồng thành công."
  }
}
```

### 3.5. Error Responses

| HTTP Status | Mô tả |
|---|---|
| 400 | Mã hợp đồng không đúng định dạng hoặc trạng thái hợp đồng không hợp lệ để hoàn tất. |
| 401 | Người dùng chưa đăng nhập. |
| 403 | Người dùng không có quyền Admin hoặc Staff. |
| 404 | Không tìm thấy hợp đồng. |
| 500 | Lỗi máy chủ hoặc cơ sở dữ liệu trong quá trình xử lý yêu cầu. |

### 3.6. Business Rules

- Chỉ Admin và Staff được phép hoàn tất hợp đồng.
- Hợp đồng phải ở trạng thái `Delivered` trước khi hoàn tất.
- Không cho phép hoàn tất hợp đồng đang ở trạng thái `On-going`.
- Không cho phép hoàn tất hợp đồng đã ở trạng thái `Completed`.
- Sau khi hoàn tất thành công, trạng thái hợp đồng được cập nhật thành `Completed`.

### 3.7. Unit Test Result

**Kết quả:** 6/6 test cases PASS.

---

## 4. US06 – Quản lý thiết bị trong biên bản bàn giao

### 4.1. Thông tin API

US06 cung cấp các API để Admin và Staff xem, thêm, cập nhật và xóa danh sách thiết bị trong biên bản bàn giao.

### 4.2. API 1 – Lấy danh sách thiết bị

- **Endpoint:** `/api/handovers/{hid}/items`
- **HTTP Method:** `GET`
- **Quyền truy cập:** Admin, Staff
- **Mô tả:** Lấy thông tin biên bản bàn giao và danh sách thiết bị thuộc biên bản đó.

#### Path Parameters

| Tham số | Kiểu dữ liệu | Bắt buộc | Mô tả |
|---|---|---|---|
| hid | Integer | Có | Mã biên bản bàn giao. |

#### Request Example

```http
GET /api/handovers/2/items
```

#### Response Example

**HTTP 200 OK**

```json
{
  "ok": true,
  "data": {
    "handover_id": 2,
    "contract_id": 504,
    "is_renter_signed": false,
    "items": [
      {
        "ItemID": 1,
        "HandoverID": 2,
        "ItemName": "Bàn",
        "ItemCondition": "Tốt",
        "Quantity": 1
      }
    ]
  }
}
```

### 4.3. API 2 – Thêm thiết bị

- **Endpoint:** `/api/handovers/{hid}/items`
- **HTTP Method:** `POST`
- **Quyền truy cập:** Admin, Staff
- **Mô tả:** Thêm thiết bị mới vào biên bản bàn giao chưa được người thuê ký xác nhận.

#### Request Body

```json
{
  "item_name": "Bàn",
  "item_condition": "Tốt",
  "quantity": 1
}
```

#### Response Example

**HTTP 201 Created**

```json
{
  "ok": true,
  "data": {
    "ItemID": 1,
    "HandoverID": 2,
    "ItemName": "Bàn",
    "ItemCondition": "Tốt",
    "Quantity": 1
  }
}
```

### 4.4. API 3 – Cập nhật thiết bị

- **Endpoint:** `/api/items/{item_id}`
- **HTTP Method:** `PUT`
- **Quyền truy cập:** Admin, Staff
- **Mô tả:** Cập nhật thông tin thiết bị trong biên bản bàn giao chưa được người thuê ký xác nhận.

#### Path Parameters

| Tham số | Kiểu dữ liệu | Bắt buộc | Mô tả |
|---|---|---|---|
| item_id | Integer | Có | Mã thiết bị cần cập nhật. |

#### Request Body

```json
{
  "item_name": "Bàn học",
  "item_condition": "Tốt",
  "quantity": 2
}
```

#### Response Example

**HTTP 200 OK**

```json
{
  "ok": true,
  "data": {
    "ItemID": 1,
    "HandoverID": 2,
    "ItemName": "Bàn học",
    "ItemCondition": "Tốt",
    "Quantity": 2
  }
}
```

### 4.5. API 4 – Xóa thiết bị

- **Endpoint:** `/api/items/{item_id}`
- **HTTP Method:** `DELETE`
- **Quyền truy cập:** Admin, Staff
- **Mô tả:** Xóa thiết bị khỏi biên bản bàn giao chưa được người thuê ký xác nhận.

#### Path Parameters

| Tham số | Kiểu dữ liệu | Bắt buộc | Mô tả |
|---|---|---|---|
| item_id | Integer | Có | Mã thiết bị cần xóa. |

#### Request Example

```http
DELETE /api/items/1
```

#### Response Example

**HTTP 200 OK**

```json
{
  "ok": true,
  "data": {
    "deleted_item_id": 1
  }
}
```

### 4.6. Error Responses

| HTTP Status | Mô tả |
|---|---|
| 400 | Tham số ID không đúng định dạng số nguyên hoặc dữ liệu đầu vào không hợp lệ, bao gồm tên thiết bị hoặc tình trạng thiết bị bị để trống, số lượng không phải số nguyên hoặc nhỏ hơn 1. |
| 401 | Người dùng chưa đăng nhập. |
| 403 | Người dùng không có quyền Admin hoặc Staff. |
| 404 | Không tìm thấy biên bản bàn giao hoặc thiết bị cần xem, cập nhật hoặc xóa. |
| 409 | Biên bản bàn giao đã được người thuê ký xác nhận, không thể thêm, sửa hoặc xóa thiết bị (BR05). |
| 500 | Lỗi máy chủ hoặc cơ sở dữ liệu trong quá trình xử lý yêu cầu. |

### 4.7. Business Rules

- Chỉ Admin và Staff được phép quản lý thiết bị trong biên bản bàn giao.
- Tên thiết bị không được để trống.
- Tình trạng thiết bị không được để trống.
- Số lượng phải là số nguyên lớn hơn hoặc bằng 1.
- Không cho phép thêm, cập nhật hoặc xóa thiết bị sau khi người thuê đã ký xác nhận biên bản bàn giao.
- Mã biên bản bàn giao và mã thiết bị phải tồn tại trong hệ thống.

**Lưu ý:** Các trường thông tin biên bản sử dụng snake_case, trong khi các trường của từng thiết bị trong danh sách `items` sử dụng tên cột viết hoa theo cấu trúc dữ liệu trả về từ cơ sở dữ liệu.

### 4.8. Unit Test Result

**Kết quả:** 7/7 test cases PASS.

---

## 5. US07 – Người thuê xem và ký xác nhận biên bản bàn giao

### 5.1. Thông tin API

US07 cung cấp các API để người thuê xem biên bản bàn giao của hợp đồng thuộc quyền sở hữu của mình và ký xác nhận biên bản bàn giao.

### 5.2. API 1 – Xem biên bản bàn giao

- **Endpoint:** `/api/handovers/{hid}`
- **HTTP Method:** `GET`
- **Quyền truy cập:** Renter
- **Mô tả:** Người thuê xem thông tin biên bản bàn giao và danh sách thiết bị thuộc hợp đồng của mình.

#### Path Parameters

| Tham số | Kiểu dữ liệu | Bắt buộc | Mô tả |
|---|---|---|---|
| hid | Integer | Có | Mã biên bản bàn giao. |

#### Request Example

```http
GET /api/handovers/2
```

#### Response Example

**HTTP 200 OK**

```json
{
  "ok": true,
  "data": {
    "handover_id": 2,
    "contract_id": 504,
    "staff_name": "Nguyen Van A",
    "handover_date": "2026-12-19",
    "water_meter": 100,
    "electric_meter": 200,
    "is_renter_signed": false,
    "handover_notes": "Bàn giao phòng đầy đủ thiết bị.",
    "items": [
      {
        "item_id": 1,
        "item_name": "Bàn",
        "item_condition": "Tốt",
        "quantity": 1
      }
    ]
  }
}
```

### 5.3. API 2 – Ký xác nhận biên bản bàn giao

- **Endpoint:** `/api/handovers/{hid}/sign`
- **HTTP Method:** `POST`
- **Quyền truy cập:** Renter
- **Mô tả:** Người thuê ký xác nhận biên bản bàn giao thuộc hợp đồng của mình.

#### Path Parameters

| Tham số | Kiểu dữ liệu | Bắt buộc | Mô tả |
|---|---|---|---|
| hid | Integer | Có | Mã biên bản bàn giao cần ký xác nhận. |

#### Request Example

```http
POST /api/handovers/2/sign
```

Không yêu cầu Request Body.

#### Response Example

**HTTP 200 OK**

```json
{
  "ok": true,
  "data": {
    "handover_id": 2,
    "is_renter_signed": true,
    "message": "Ký xác nhận biên bản bàn giao thành công."
  }
}
```

### 5.4. Error Responses

**Đối với API GET `/api/handovers/{hid}`**

| HTTP Status | Mô tả |
|---|---|
| 400 | Mã biên bản bàn giao không hợp lệ. |
| 401 | Người dùng chưa đăng nhập. |
| 403 | Người dùng không có quyền Renter hoặc biên bản bàn giao không thuộc hợp đồng của người thuê. |
| 404 | Không tìm thấy biên bản bàn giao. |
| 500 | Lỗi máy chủ hoặc cơ sở dữ liệu trong quá trình xử lý yêu cầu. |

**Đối với API POST `/api/handovers/{hid}/sign`**

| HTTP Status | Mô tả |
|---|---|
| 400 | Mã biên bản bàn giao không hợp lệ. |
| 401 | Người dùng chưa đăng nhập. |
| 403 | Người dùng không có quyền Renter hoặc biên bản bàn giao không thuộc hợp đồng của người thuê. |
| 404 | Không tìm thấy biên bản bàn giao. |
| 409 | Biên bản bàn giao đã được người thuê ký xác nhận trước đó. |
| 500 | Lỗi máy chủ hoặc cơ sở dữ liệu trong quá trình xử lý yêu cầu. |

### 5.5. Business Rules

- Chỉ người dùng có quyền `Renter` được xem và ký xác nhận biên bản bàn giao.
- Người thuê chỉ được xem biên bản bàn giao thuộc hợp đồng của chính mình.
- Người thuê không được ký xác nhận biên bản bàn giao thuộc hợp đồng của người khác.
- Không cho phép ký xác nhận nhiều lần trên cùng một biên bản bàn giao.
- Sau khi ký xác nhận thành công, trường `IsRenterSigned` được cập nhật thành `TRUE`.

### 5.6. Unit Test Result

**Kết quả:** 8/8 test cases PASS.

---

## 6. Tổng kết kết quả kiểm thử

| Chức năng | Số lượng Test Cases | Kết quả |
|---|---:|---|
| Database | 2 | PASS |
| US01 – Danh sách hợp đồng | 5 | PASS |
| US03 – Chuyển trạng thái Delivered | 7 | PASS |
| US04 – Hoàn tất hợp đồng | 6 | PASS |
| US06 – Quản lý thiết bị bàn giao | 7 | PASS |
| US07 – Người thuê xem và ký xác nhận | 8 | PASS |
| **Tổng cộng** | **35** | **35/35 PASS** |

**Kết luận:** Các chức năng US01, US03, US04, US06 và US07 đã được kiểm thử theo các trường hợp thành công và trường hợp lỗi. Kết quả tổng hợp ghi nhận 35/35 test cases PASS.
