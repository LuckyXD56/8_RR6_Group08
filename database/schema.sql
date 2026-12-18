-- ============================================================================
-- MÔ-ĐUN: Xem hàng & Giao nhận (RR6) – Nhóm 08
-- File: database/schema.sql
-- Hệ quản trị CSDL: MySQL 8.0+ / MariaDB (XAMPP)
-- Ghi chú: Các bảng Users, Rooms, Contracts, Payments thuộc nhóm khác (RR2,
-- RR3, RR4); tại đây chỉ tạo các cột cần thiết để mô phỏng và chạy thử.
-- ============================================================================

CREATE DATABASE IF NOT EXISTS rr6_group08
  CHARACTER SET utf8mb4
  COLLATE utf8mb4_unicode_ci;

USE rr6_group08;

-- Xóa bảng theo thứ tự phụ thuộc khóa ngoại nếu khởi tạo lại từ đầu
DROP TABLE IF EXISTS Handover_Items;
DROP TABLE IF EXISTS Handovers;
DROP TABLE IF EXISTS Contract_Status;
DROP TABLE IF EXISTS Payments;
DROP TABLE IF EXISTS Contracts;
DROP TABLE IF EXISTS Rooms;
DROP TABLE IF EXISTS Users;

-- ----------------------------------------------------------------------------
-- 0. BẢNG MÔ PHỎNG CỦA NHÓM KHÁC (RR2, RR3, RR4)
-- ----------------------------------------------------------------------------

-- Bảng Users (RR2): bổ sung cột Role (Admin/Staff/Renter) để mô phỏng phân quyền
CREATE TABLE Users (
    UserID   INT PRIMARY KEY,
    FullName VARCHAR(100) NOT NULL,
    Phone    VARCHAR(20),
    Email    VARCHAR(100),
    Role     ENUM('Admin', 'Staff', 'Renter') NOT NULL -- Dữ liệu mô phỏng vai trò
) ENGINE=InnoDB DEFAULT CHARSET=utf8mb4 COLLATE=utf8mb4_unicode_ci;

-- Bảng Rooms (RR3): thông tin phòng tối giản phục vụ chi tiết hợp đồng (US02)
CREATE TABLE Rooms (
    RoomID      INT PRIMARY KEY,
    RoomName    VARCHAR(50) NOT NULL,
    Address     VARCHAR(255) NOT NULL,
    MonthlyRent DECIMAL(12, 0) NOT NULL,
    Description VARCHAR(255)
) ENGINE=InnoDB DEFAULT CHARSET=utf8mb4 COLLATE=utf8mb4_unicode_ci;

-- Bảng Contracts: liên kết phòng (Rooms) và khách thuê (Users)
CREATE TABLE Contracts (
    ContractID INT PRIMARY KEY,
    RoomID     INT NOT NULL,
    RenterID   INT NOT NULL,
    StartDate  DATE NOT NULL,
    EndDate    DATE NOT NULL,
    FOREIGN KEY (RoomID)   REFERENCES Rooms(RoomID),
    FOREIGN KEY (RenterID) REFERENCES Users(UserID)
) ENGINE=InnoDB DEFAULT CHARSET=utf8mb4 COLLATE=utf8mb4_unicode_ci;

-- Bảng Payments (RR4): thông tin thanh toán theo hợp đồng cho màn hình US02
CREATE TABLE Payments (
    PaymentID     INT AUTO_INCREMENT PRIMARY KEY,
    ContractID    INT NOT NULL,
    Amount        DECIMAL(12, 0) NOT NULL,
    PaymentDate   DATE NOT NULL,
    PaymentStatus ENUM('Paid', 'Pending', 'Overdue') NOT NULL DEFAULT 'Paid',
    PaymentNote   VARCHAR(255),
    FOREIGN KEY (ContractID) REFERENCES Contracts(ContractID)
) ENGINE=InnoDB DEFAULT CHARSET=utf8mb4 COLLATE=utf8mb4_unicode_ci;

-- ----------------------------------------------------------------------------
-- 1. BẢNG CHÍNH CỦA PHÂN HỆ RR6 (XEM HÀNG & GIAO NHẬN)
-- ----------------------------------------------------------------------------

-- Trạng thái hợp đồng (US01, US03, US04; BR01)
CREATE TABLE Contract_Status (
    ContractID INT PRIMARY KEY,
    Status     ENUM('On-going', 'Delivered', 'Completed') NOT NULL DEFAULT 'On-going',
    UpdatedAt  TIMESTAMP DEFAULT CURRENT_TIMESTAMP ON UPDATE CURRENT_TIMESTAMP,
    FOREIGN KEY (ContractID) REFERENCES Contracts(ContractID)
) ENGINE=InnoDB DEFAULT CHARSET=utf8mb4 COLLATE=utf8mb4_unicode_ci;

-- Biên bản bàn giao phòng (US05, US07; BR02: quan hệ 1–1 qua ContractID UNIQUE)
CREATE TABLE Handovers (
    HandoverID     INT AUTO_INCREMENT PRIMARY KEY,
    ContractID     INT NOT NULL UNIQUE,
    StaffID        INT NOT NULL,
    HandoverDate   DATETIME NOT NULL,
    WaterMeter     FLOAT NOT NULL,
    ElectricMeter  FLOAT NOT NULL,
    IsRenterSigned BOOLEAN NOT NULL DEFAULT FALSE,
    HandoverNotes  TEXT,
    CreatedAt      TIMESTAMP DEFAULT CURRENT_TIMESTAMP,
    FOREIGN KEY (ContractID) REFERENCES Contracts(ContractID),
    FOREIGN KEY (StaffID)    REFERENCES Users(UserID)
) ENGINE=InnoDB DEFAULT CHARSET=utf8mb4 COLLATE=utf8mb4_unicode_ci;

-- Chi tiết thiết bị / nội thất khi bàn giao (US06; BR05)
CREATE TABLE Handover_Items (
    ItemID        INT AUTO_INCREMENT PRIMARY KEY,
    HandoverID    INT NOT NULL,
    ItemName      VARCHAR(255) NOT NULL,
    ItemCondition VARCHAR(100) NOT NULL,
    Quantity      INT NOT NULL DEFAULT 1,
    FOREIGN KEY (HandoverID) REFERENCES Handovers(HandoverID) ON DELETE CASCADE
) ENGINE=InnoDB DEFAULT CHARSET=utf8mb4 COLLATE=utf8mb4_unicode_ci;
