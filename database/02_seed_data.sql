-- ============================================================================
-- MÔ-ĐUN: Xem hàng & Giao nhận (RR6) – Nhóm 08
-- File: 02_seed_data.sql
-- Dữ liệu mẫu phục vụ phát triển và kiểm thử đầy đủ 6 tình huống hợp đồng
-- ============================================================================

USE rr6_group08;

-- Xóa dữ liệu cũ theo đúng thứ tự khóa ngoại (nếu chạy lại seed)
SET FOREIGN_KEY_CHECKS = 0;
TRUNCATE TABLE Handover_Items;
TRUNCATE TABLE Handovers;
TRUNCATE TABLE Contract_Status;
TRUNCATE TABLE Payments;
TRUNCATE TABLE Contracts;
TRUNCATE TABLE Rooms;
TRUNCATE TABLE Users;
SET FOREIGN_KEY_CHECKS = 1;

-- 1. Người dùng mô phỏng (ít nhất 1 Admin, 1 Staff, 3 Renter)
INSERT INTO Users (UserID, FullName, Phone, Email, Role) VALUES
    (1,   'Nguyễn Hoàng Minh', '0901000001', 'admin@homerent.local',   'Admin'),
    (99,  'Phạm Minh Đức',     '0901000099', 'staff@homerent.local',   'Staff'),
    (101, 'Nguyễn Văn An',     '0905101101', 'an.nv@homerent.local',   'Renter'),
    (102, 'Trần Thị Bình',     '0905102102', 'binh.tt@homerent.local', 'Renter'),
    (103, 'Lê Văn Cường',      '0905103103', 'cuong.lv@homerent.local','Renter');

-- 2. Phòng mô phỏng (3 phòng)
INSERT INTO Rooms (RoomID, RoomName, Address, MonthlyRent, Description) VALUES
    (201, 'P201', '459 Tôn Đức Thắng, Liên Chiểu, Đà Nẵng', 2800000, 'Phòng tiêu chuẩn, gần ĐHSP'),
    (202, 'P202', '459 Tôn Đức Thắng, Liên Chiểu, Đà Nẵng', 3200000, 'Phòng có cửa sổ lớn, thoáng mát'),
    (203, 'P203', '120 Ngô Sĩ Liên, Liên Chiểu, Đà Nẵng',   3600000, 'Phòng rộng có ban công riêng');

-- 3. Hợp đồng (6 hợp đồng phủ đủ mọi tình huống kiểm thử US01–US07)
INSERT INTO Contracts (ContractID, RoomID, RenterID, StartDate, EndDate) VALUES
    (501, 201, 101, '2026-12-01', '2027-12-01'), -- On-going, chưa có biên bản
    (502, 202, 102, '2026-12-02', '2027-12-02'), -- On-going, chưa có biên bản
    (503, 203, 103, '2026-12-03', '2027-12-03'), -- On-going, có biên bản chưa ký
    (504, 202, 101, '2026-11-15', '2027-11-15'), -- On-going, có biên bản đã ký
    (505, 203, 102, '2026-10-20', '2027-10-20'), -- Delivered, có biên bản đã ký
    (506, 201, 103, '2026-09-01', '2027-09-01'); -- Completed, có biên bản đã ký

-- 4. Trạng thái hợp đồng
INSERT INTO Contract_Status (ContractID, Status) VALUES
    (501, 'On-going'),
    (502, 'On-going'),
    (503, 'On-going'),
    (504, 'On-going'),
    (505, 'Delivered'),
    (506, 'Completed');

-- 5. Thanh toán mô phỏng (mỗi hợp đồng có ít nhất 1 khoản thanh toán)
INSERT INTO Payments (ContractID, Amount, PaymentDate, PaymentStatus, PaymentNote) VALUES
    (501, 2800000, '2026-12-01', 'Paid',    'Tiền cọc giữ phòng P201'),
    (502, 3200000, '2026-12-02', 'Paid',    'Tiền cọc hợp đồng 502'),
    (502, 3200000, '2026-12-05', 'Pending', 'Tiền thuê tháng 12/2026'),
    (503, 3600000, '2026-12-03', 'Paid',    'Tiền cọc hợp đồng 503'),
    (504, 3200000, '2026-11-15', 'Paid',    'Tiền cọc + tháng đầu P202'),
    (505, 3600000, '2026-10-20', 'Paid',    'Thanh toán tháng 10/2026'),
    (505, 3600000, '2026-11-20', 'Paid',    'Thanh toán tháng 11/2026'),
    (506, 2800000, '2026-09-01', 'Paid',    'Thanh toán trọn gói kỳ 1');

-- 6. Biên bản bàn giao mẫu
--    503: On-going, đã lập biên bản nhưng khách CHƯA ký (IsRenterSigned = FALSE)
--    504: On-going, đã lập biên bản và khách ĐÃ ký (IsRenterSigned = TRUE)
--    505: Delivered, đã lập biên bản và khách ĐÃ ký
--    506: Completed, đã lập biên bản và khách ĐÃ ký
INSERT INTO Handovers (HandoverID, ContractID, StaffID, HandoverDate, WaterMeter, ElectricMeter, IsRenterSigned, HandoverNotes) VALUES
    (1, 503, 99, '2026-12-04 09:00:00', 80.5,  1450.0, FALSE, 'Đã giao 1 chìa khóa phòng P203, chờ khách ký xác nhận'),
    (2, 504, 99, '2026-11-16 14:30:00', 95.0,  1820.0, TRUE,  'Khách đã kiểm tra và ký xác nhận nhận phòng P202'),
    (3, 505, 99, '2026-10-20 09:00:00', 105.5, 2040.0, TRUE,  'Đã giao 2 chìa khóa cổng và 1 thẻ từ'),
    (4, 506, 99, '2026-09-01 08:30:00', 62.0,  1120.0, TRUE,  'Bàn giao đầy đủ chìa khóa và nội thất');

-- 7. Chi tiết thiết bị / nội thất bàn giao
INSERT INTO Handover_Items (HandoverID, ItemName, ItemCondition, Quantity) VALUES
    (1, 'Quạt trần Panasonic', 'Tốt, hoạt động êm',            1),
    (1, 'Bàn học gỗ',          'Mới 100%',                     1),
    (2, 'Máy lạnh Daikin',     'Tốt, hoạt động bình thường',   1),
    (2, 'Giường ngủ 1m6',      'Mới',                          1),
    (3, 'Máy lạnh Daikin',     'Tốt, hoạt động bình thường',   1),
    (3, 'Tủ quần áo gỗ',       'Trầy xước nhẹ ở cánh cửa',     1),
    (4, 'Bình nóng lạnh',      'Hoạt động ổn định',            1),
    (4, 'Giường ngủ 1m4',      'Tốt',                          1);
