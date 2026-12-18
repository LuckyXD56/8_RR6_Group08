# Khung Slide & Kịch bản Demo – Báo cáo Cuối kỳ (22/12/2026)
**Đề tài:** Xây dựng mô-đun Xem hàng & Giao nhận (`RR6`) – Nhóm 08  
**Phụ trách khung & ghép slide:** Phimmasone Khamphouvanh  
*(Các thành viên gửi 1–2 slide phần mình trước ngày 20/12 để ghép bản cuối)*

---

## 1. Cấu trúc Slide thuyết trình dự kiến

| Slide | Nội dung chính | Người chuẩn bị |
|:---:|:---|:---|
| 1 | Trang bìa (Tên đề tài, Nhóm 08, GVHD Vũ Thị Trà, danh sách 5 thành viên) | Phimmasone |
| 2 | Mục tiêu, phạm vi mô-đun RR6 & các quy tắc nghiệp vụ BR01–BR06 | Phimmasone + Bounsavath |
| 3–4 | Tài liệu Requirement (US01–US07) & Ma trận truy vết | Bounsavath |
| 5–6 | Kiến trúc hệ thống, Sơ đồ ERD (quan hệ 1–1 Handovers) & API Contract | Phimmasone + Thùy Trang |
| 7 | Phần US01 & US06 (Danh sách hợp đồng, quản lý thiết bị bàn giao) | Mỹ Châu |
| 8 | Phần US02 & US05 (Chi tiết hợp đồng, lập biên bản bàn giao) | Thùy Trang |
| 9 | Phần US03 & US04 (Luồng chuyển trạng thái một chiều On-going → Delivered → Completed) | Bounsavath + Phimmasone |
| 10 | Phần US07, Giao diện chung & Phân quyền (BR06) | Syvone |
| 11 | Kết quả kiểm thử Unit Test toàn nhóm & Chạy thử từ máy sạch | Syvone |
| 12 | Release Notes, Tỷ lệ % đóng góp & Demo trực tiếp hệ thống | Mỹ Châu + Cả nhóm |

---

## 2. Kịch bản Demo trực tiếp trên màn hình (Live Demo Flow)

1. **Bước 1 – Xem danh sách & chi tiết hợp đồng (US01, US02):** Đăng nhập với vai trò `Staff` (`UserID=99`), lọc trạng thái `On-going` và mở chi tiết hợp đồng `#501` (chưa có biên bản).
2. **Bước 2 – Lập biên bản & thêm thiết bị (US05, US06):** Tạo biên bản bàn giao cho hợp đồng `#501` (nhập ngày, chỉ số nước/điện), thêm 1–2 thiết bị vào bảng `Handover_Items`.
3. **Bước 3 – Kiểm tra chặn chuyển trạng thái khi chưa ký (BR04):** Thử chuyển `#501` sang `Delivered` → hệ thống từ chối vì khách chưa ký.
4. **Bước 4 – Khách thuê ký xác nhận (US07):** Đổi tài khoản sang `Renter` (`UserID=101`), mở `#501`, kiểm tra thông tin và bấm **Ký xác nhận** (`IsRenterSigned = TRUE`).
5. **Bước 5 – Chuyển trạng thái On-going → Delivered → Completed (US03, US04):** Quay lại `Staff`, chuyển `#501` sang `Delivered`, sau đó hoàn tất sang `Completed`.
6. **Bước 6 – Chạy Unit Test chứng minh:** Chạy lệnh `python -m unittest discover -s tests -p "test_*.py" -v` hiển thị toàn bộ các ca kiểm thử đạt (`OK`).
