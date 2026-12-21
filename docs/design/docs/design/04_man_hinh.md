# Đặc tả màn hình – RR6 (Nhóm 08)

## 1. Danh sách hợp đồng (`frontend/pages/contracts_list.html` + `contracts_list.js`)[cite: 4]
- Hiển thị mã hợp đồng, trạng thái, thông tin liên quan[cite: 4].
- Cho phép bấm mở sang màn hình chi tiết hợp đồng (kèm `id`)[cite: 4].

## 2. Chi tiết hợp đồng – US02 (`frontend/pages/contract_detail.html` + `contract_detail.js`)[cite: 4]
- **Mục đích:** Xem chi tiết hợp đồng và tình trạng biên bản bàn giao.
- **Thành phần chính:**
  - Khối thông tin hợp đồng (mã, trạng thái hiện tại, các bên liên quan).
  - Khu vực trạng thái biên bản (đã có / chưa có).
  - Nút điều hướng sang form tạo biên bản bàn giao (US05) hoặc xem/ký biên bản (US07)[cite: 4].
- **Trạng thái phản hồi:** `200` (hiển thị chi tiết), `403` (không có quyền), `404` (không tìm thấy hợp đồng).

## 3. Tạo biên bản bàn giao – US05 (`handover_form.js`)[cite: 4]
- **Mục đích:** Tạo biên bản bàn giao cho hợp đồng đủ điều kiện.
- **Thành phần chính:** Form nhập dữ liệu biên bản, nút gửi, vùng hiển thị lỗi/kết quả.
- **Trạng thái phản hồi:** `200/201` (tạo thành công), `400` (dữ liệu không hợp lệ), `403` (không có quyền), `404` (không tìm thấy), `409` (trùng/xung đột trạng thái).

## 4. Ký biên bản bàn giao – US07 (`handover_sign.js`)[cite: 4]
- Thuộc phân hệ US07 (ngoài phạm vi trực tiếp của US02/US05), nhận biên bản từ luồng sau US05 để Renter xem và ký xác nhận[cite: 4].
