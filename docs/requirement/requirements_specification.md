\# TÀI LIỆU ĐẶC TẢ YÊU CẦU PHẦN MỀM (SRS)

\## Dự án RR6 – Xem hàng và Giao nhận



\*\*Nhóm:\*\* 08  

\*\*Phiên bản:\*\* 1.0  

\*\*Người biên soạn:\*\* Bounsavath Ameena  

\*\*Ngày:\*\* 21/12/2026



\---



\## 1. GIỚI THIỆU



\### 1.1. Mục đích



Tài liệu này mô tả các yêu cầu chức năng và phi chức năng của hệ thống RR6 – Xem hàng và Giao nhận. Tài liệu được sử dụng làm cơ sở cho việc thiết kế, phát triển, kiểm thử và đánh giá hệ thống.



\### 1.2. Phạm vi hệ thống



Hệ thống RR6 hỗ trợ quản lý thông tin hợp đồng thuê phòng và quy trình bàn giao phòng, bao gồm:



\- Xem danh sách hợp đồng và lọc theo trạng thái.

\- Xem chi tiết hợp đồng, thông tin người thuê, phòng và thanh toán.

\- Tạo biên bản bàn giao phòng.

\- Quản lý danh sách thiết bị trong biên bản bàn giao.

\- Cho phép người thuê xem và ký xác nhận biên bản.

\- Cập nhật trạng thái hợp đồng từ On-going sang Delivered và Completed.



\### 1.3. Đối tượng sử dụng tài liệu



\- Nhóm phát triển phần mềm.

\- Nhóm kiểm thử phần mềm.

\- Giảng viên hướng dẫn và đánh giá dự án.

\- Các thành viên tham gia quản lý và vận hành hệ thống.



\### 1.4. Thuật ngữ và viết tắt



| Thuật ngữ | Ý nghĩa |

|---|---|

| SRS | Software Requirements Specification |

| US | User Story |

| BR | Business Rule |

| Admin | Quản trị viên |

| Staff | Nhân viên |

| Renter | Người thuê phòng |

| Contract | Hợp đồng thuê phòng |

| Handover | Biên bản bàn giao |

| Unit Test | Kiểm thử đơn vị |



\---



\## 2. TỔNG QUAN HỆ THỐNG



\### 2.1. Các vai trò người dùng



Hệ thống có ba vai trò chính:



| Vai trò | Mô tả |

|---|---|

| Admin | Quản trị hệ thống, được phép quản lý và theo dõi hợp đồng, biên bản bàn giao. |

| Staff | Nhân viên thực hiện các nghiệp vụ xem hợp đồng, tạo biên bản, quản lý thiết bị và cập nhật trạng thái hợp đồng. |

| Renter | Người thuê phòng, được xem và ký xác nhận biên bản bàn giao thuộc hợp đồng của mình. |



\### 2.2. Phân quyền tổng quát



| Chức năng | Admin | Staff | Renter |

|---|:---:|:---:|:---:|

| Xem danh sách hợp đồng (US01) | ✓ | ✓ | ✗ |

| Xem chi tiết hợp đồng (US02) | ✓ | ✓ | ✗ |

| Chuyển trạng thái Delivered (US03) | ✓ | ✓ | ✗ |

| Hoàn tất hợp đồng (US04) | ✓ | ✓ | ✗ |

| Tạo biên bản bàn giao (US05) | ✓ | ✓ | ✗ |

| Quản lý thiết bị bàn giao (US06) | ✓ | ✓ | ✗ |

| Xem và ký biên bản bàn giao (US07) | ✗ | ✗ | ✓ |



\---



\## 3. YÊU CẦU CHỨC NĂNG



\### 3.1. US01 – Xem danh sách và lọc hợp đồng



\*\*Mô tả:\*\* Admin và Staff có thể xem danh sách hợp đồng và lọc hợp đồng theo trạng thái.



\*\*Yêu cầu chi tiết:\*\*



\- Hệ thống phải hiển thị danh sách hợp đồng.

\- Người dùng có thể lọc theo các trạng thái: `On-going`, `Delivered`, `Completed`.

\- Nếu không chọn trạng thái hoặc chọn `All`, hệ thống hiển thị tất cả hợp đồng.

\- Danh sách hợp đồng được sắp xếp tăng dần theo ContractID.

\- Chỉ Admin và Staff được phép truy cập chức năng này.



\*\*API:\*\* `GET /api/contracts`



\*\*Tiêu chí chấp nhận:\*\*



\- Trả về HTTP 200 khi truy vấn thành công.

\- Trả về danh sách rỗng nếu không có hợp đồng phù hợp.

\- Trả về HTTP 400 nếu trạng thái lọc không hợp lệ.

\- Trả về HTTP 403 nếu người dùng không có quyền truy cập.



\### 3.2. US02 – Xem chi tiết hợp đồng



\*\*Mô tả:\*\* Admin và Staff có thể xem thông tin chi tiết của một hợp đồng.



\*\*Yêu cầu chi tiết:\*\*



\- Hệ thống phải hiển thị thông tin hợp đồng.

\- Hiển thị thông tin người thuê và phòng thuê.

\- Hiển thị trạng thái hiện tại của hợp đồng.

\- Hiển thị thông tin thanh toán liên quan đến hợp đồng.

\- Hiển thị thông tin biên bản bàn giao nếu hợp đồng đã có biên bản.

\- Nếu chưa có biên bản bàn giao, hệ thống phải thể hiện rằng hợp đồng chưa có biên bản.

\- Chỉ Admin và Staff được phép xem chi tiết hợp đồng.



\*\*API:\*\* `GET /api/contracts/{id}`



\*\*Tiêu chí chấp nhận:\*\*



\- Trả về HTTP 200 khi hợp đồng tồn tại.

\- Dữ liệu trả về phải bao gồm thông tin hợp đồng và thanh toán.

\- Thông tin handover có dữ liệu nếu đã tồn tại; ngược lại có giá trị null.

\- Trả về HTTP 404 nếu không tìm thấy hợp đồng.

\- Trả về HTTP 403 nếu người dùng không có quyền truy cập.



\### 3.3. US03 – Chuyển trạng thái hợp đồng sang Delivered



\*\*Mô tả:\*\* Admin và Staff có thể chuyển trạng thái hợp đồng từ `On-going` sang `Delivered` khi người thuê đã ký xác nhận biên bản bàn giao.



\*\*Yêu cầu chi tiết:\*\*



\- Hợp đồng phải tồn tại trong hệ thống.

\- Hợp đồng phải đang ở trạng thái `On-going`.

\- Hợp đồng phải có biên bản bàn giao.

\- Người thuê phải ký xác nhận biên bản bàn giao.

\- Sau khi đáp ứng các điều kiện, hệ thống cập nhật trạng thái thành `Delivered`.

\- Không cho phép chuyển trạng thái lần thứ hai nếu hợp đồng không còn ở trạng thái `On-going`.



\*\*API:\*\* `POST /api/contracts/{id}/deliver`



\*\*Tiêu chí chấp nhận:\*\*



\- Trả về HTTP 200 khi chuyển trạng thái thành công.

\- Trả về HTTP 404 nếu không tìm thấy hợp đồng.

\- Trả về HTTP 409 nếu hợp đồng không ở trạng thái On-going, chưa có biên bản hoặc người thuê chưa ký.

\- Trả về HTTP 403 nếu người dùng không có quyền Admin hoặc Staff.



\### 3.4. US04 – Hoàn tất hợp đồng



\*\*Mô tả:\*\* Admin và Staff có thể hoàn tất hợp đồng bằng cách chuyển trạng thái từ `Delivered` sang `Completed`.



\*\*Yêu cầu chi tiết:\*\*



\- Hợp đồng phải tồn tại.

\- Hợp đồng phải đang ở trạng thái `Delivered`.

\- Không cho phép hoàn tất hợp đồng đang ở trạng thái `On-going`.

\- Không cho phép hoàn tất hợp đồng đã ở trạng thái `Completed`.

\- Sau khi hoàn tất thành công, hệ thống cập nhật trạng thái thành `Completed`.



\*\*API:\*\* `POST /api/contracts/{id}/complete`



\*\*Tiêu chí chấp nhận:\*\*



\- Trả về HTTP 200 khi hoàn tất thành công.

\- Trả về HTTP 404 nếu không tìm thấy hợp đồng.

\- Từ chối yêu cầu nếu trạng thái hợp đồng không phù hợp.

\- Trả về HTTP 403 nếu người dùng không có quyền Admin hoặc Staff.



\### 3.5. US05 – Tạo biên bản bàn giao



\*\*Mô tả:\*\* Admin và Staff có thể tạo biên bản bàn giao cho hợp đồng thuê phòng đang ở trạng thái `On-going`.



\*\*Yêu cầu chi tiết:\*\*



\- Hợp đồng phải tồn tại trong hệ thống.

\- Hợp đồng phải ở trạng thái `On-going`.

\- Mỗi hợp đồng chỉ được có một biên bản bàn giao.

\- Người tạo biên bản phải là Admin hoặc Staff.

\- Thông tin biên bản bao gồm:

&#x20; - Ngày bàn giao (`handover\_date`).

&#x20; - Chỉ số đồng hồ nước (`water\_meter`).

&#x20; - Chỉ số đồng hồ điện (`electric\_meter`).

&#x20; - Ghi chú bàn giao (`handover\_notes`).

\- Ngày bàn giao không được để trống.

\- Chỉ số nước và điện không được là số âm.

\- Biên bản mới tạo có trạng thái chưa được người thuê ký xác nhận (`IsRenterSigned = FALSE`).



\*\*API:\*\* `POST /api/contracts/{id}/handover`



\*\*Tiêu chí chấp nhận:\*\*



\- Trả về HTTP 200 khi tạo biên bản thành công.

\- Trả về HTTP 409 nếu hợp đồng đã có biên bản hoặc không ở trạng thái On-going.

\- Trả về HTTP 400 nếu dữ liệu đầu vào không hợp lệ.

\- Trả về HTTP 404 nếu không tìm thấy hợp đồng.

\- Trả về HTTP 403 nếu người dùng không có quyền Admin hoặc Staff.



\### 3.6. US06 – Quản lý thiết bị trong biên bản bàn giao



\*\*Mô tả:\*\* Admin và Staff có thể xem, thêm, cập nhật và xóa thiết bị trong biên bản bàn giao.



\*\*Yêu cầu chi tiết:\*\*



\- Xem danh sách thiết bị thuộc một biên bản bàn giao.

\- Thêm thiết bị mới vào biên bản.

\- Cập nhật tên, tình trạng và số lượng thiết bị.

\- Xóa thiết bị khỏi biên bản.

\- Tên thiết bị và tình trạng thiết bị không được để trống.

\- Số lượng thiết bị phải là số nguyên lớn hơn hoặc bằng 1.

\- Không được thêm, cập nhật hoặc xóa thiết bị khi người thuê đã ký xác nhận biên bản.



\*\*Các API:\*\*



| Phương thức | Endpoint | Chức năng |

|---|---|---|

| GET | `/api/handovers/{hid}/items` | Xem danh sách thiết bị |

| POST | `/api/handovers/{hid}/items` | Thêm thiết bị |

| PUT | `/api/items/{item\_id}` | Cập nhật thiết bị |

| DELETE | `/api/items/{item\_id}` | Xóa thiết bị |



\*\*Tiêu chí chấp nhận:\*\*



\- Trả về HTTP 200 khi xem, cập nhật hoặc xóa thành công.

\- Trả về HTTP 201 khi thêm thiết bị thành công.

\- Trả về HTTP 400 nếu dữ liệu đầu vào không hợp lệ.

\- Trả về HTTP 404 nếu không tìm thấy biên bản hoặc thiết bị.

\- Trả về HTTP 409 nếu biên bản đã được người thuê ký xác nhận.

\- Trả về HTTP 403 nếu người dùng không có quyền Admin hoặc Staff.



\### 3.7. US07 – Người thuê xem và ký xác nhận biên bản bàn giao



\*\*Mô tả:\*\* Người thuê có thể xem và ký xác nhận biên bản bàn giao thuộc hợp đồng của chính mình.



\*\*Yêu cầu chi tiết:\*\*



\- Người thuê được xem thông tin biên bản bàn giao.

\- Hiển thị ngày bàn giao, chỉ số điện, chỉ số nước và ghi chú.

\- Hiển thị danh sách thiết bị cùng tình trạng và số lượng.

\- Người thuê chỉ được xem biên bản thuộc hợp đồng của mình.

\- Người thuê có thể ký xác nhận biên bản.

\- Sau khi ký, trường `IsRenterSigned` được cập nhật thành `TRUE`.

\- Không cho phép ký xác nhận nhiều lần trên cùng một biên bản.



\*\*Các API:\*\*



| Phương thức | Endpoint | Chức năng |

|---|---|---|

| GET | `/api/handovers/{hid}` | Xem biên bản bàn giao |

| POST | `/api/handovers/{hid}/sign` | Ký xác nhận biên bản |



\*\*Tiêu chí chấp nhận:\*\*



\- Trả về HTTP 200 khi xem hoặc ký thành công.

\- Trả về HTTP 404 nếu không tìm thấy biên bản.

\- Trả về HTTP 403 nếu biên bản không thuộc hợp đồng của người thuê.

\- Trả về HTTP 409 nếu biên bản đã được ký trước đó.

\- Sau khi ký thành công, hệ thống phải lưu trạng thái đã ký.



\---



\## 4. QUY TẮC NGHIỆP VỤ (BUSINESS RULES)



| Mã | Quy tắc nghiệp vụ |

|---|---|

| BR01 | Trạng thái hợp đồng chỉ được chuyển theo một chiều: `On-going → Delivered → Completed`. |

| BR02 | Mỗi hợp đồng chỉ được tạo tối đa một biên bản bàn giao. Trường ContractID trong bảng Handovers phải đảm bảo tính duy nhất. |

| BR03 | Chỉ được tạo biên bản bàn giao cho hợp đồng đang ở trạng thái `On-going`. |

| BR04 | Chỉ được chuyển hợp đồng sang `Delivered` khi hợp đồng có biên bản bàn giao và người thuê đã ký xác nhận. |

| BR05 | Sau khi người thuê ký xác nhận biên bản, không được thêm, sửa hoặc xóa thiết bị; không được ký xác nhận lại. |

| BR06 | Admin và Staff được quản lý hợp đồng và biên bản bàn giao; Renter chỉ được xem và ký biên bản thuộc hợp đồng của chính mình. |



\### 4.1. Luồng chuyển trạng thái hợp đồng



```text

On-going

&#x20;  |

&#x20;  | Có biên bản bàn giao

&#x20;  | Người thuê đã ký xác nhận

&#x20;  v

Delivered

&#x20;  |

&#x20;  | Nhân viên hoàn tất hợp đồng

&#x20;  v

Completed

```



Không cho phép chuyển trạng thái ngược lại hoặc bỏ qua bước theo quy tắc BR01.



\---



\## 5. YÊU CẦU PHI CHỨC NĂNG



| Mã | Nhóm yêu cầu | Mô tả |

|---|---|---|

| NFR01 | Bảo mật | Hệ thống phải kiểm tra quyền truy cập trước khi thực hiện các chức năng theo vai trò người dùng. |

| NFR02 | Toàn vẹn dữ liệu | Dữ liệu hợp đồng, biên bản và thiết bị phải tuân thủ các ràng buộc trong cơ sở dữ liệu. |

| NFR03 | Tính nhất quán | Trạng thái hợp đồng phải tuân thủ quy tắc chuyển trạng thái BR01. |

| NFR04 | Kiểm tra dữ liệu | Hệ thống phải kiểm tra dữ liệu đầu vào trước khi ghi vào cơ sở dữ liệu. |

| NFR05 | Xử lý lỗi | Hệ thống phải trả về mã HTTP phù hợp khi yêu cầu không hợp lệ hoặc xảy ra lỗi. |

| NFR06 | Khả năng bảo trì | Mã nguồn được tổ chức theo các thành phần backend, frontend, database và tests. |

| NFR07 | Khả năng kiểm thử | Các chức năng chính phải có Unit Test để kiểm tra trường hợp thành công và thất bại. |

| NFR08 | Giao tiếp dữ liệu | API sử dụng JSON để trao đổi dữ liệu và trả về cấu trúc phản hồi thống nhất. |



\---



\## 6. YÊU CẦU VỀ DỮ LIỆU



\### 6.1. Các thực thể chính



| Thực thể | Mô tả |

|---|---|

| Users | Lưu thông tin người dùng và vai trò Admin, Staff, Renter. |

| Rooms | Lưu thông tin phòng thuê. |

| Contracts | Lưu thông tin hợp đồng, phòng và người thuê. |

| Payments | Lưu thông tin thanh toán liên quan đến hợp đồng. |

| Handovers | Lưu thông tin biên bản bàn giao và trạng thái ký xác nhận. |

| Handover\_Items | Lưu danh sách thiết bị trong biên bản bàn giao. |



\### 6.2. Ràng buộc dữ liệu quan trọng



\- ContractID là khóa liên kết giữa hợp đồng và biên bản bàn giao.

\- ContractID trong bảng Handovers phải là duy nhất.

\- WaterMeter và ElectricMeter không được nhỏ hơn 0.

\- Quantity của thiết bị phải lớn hơn hoặc bằng 1.

\- IsRenterSigned mặc định là FALSE khi tạo biên bản mới.



\---



\## 7. MA TRẬN TRUY VẾT YÊU CẦU VÀ KIỂM THỬ



| Mã yêu cầu | Chức năng | Tệp kiểm thử |

|---|---|---|

| US01 | Danh sách và lọc hợp đồng | `tests/test\_us01\_contracts\_list.py` |

| US02 | Chi tiết hợp đồng | `tests/test\_us02\_contract\_detail.py` |

| US03 | Chuyển trạng thái Delivered | `tests/test\_us03\_deliver.py` |

| US04 | Hoàn tất hợp đồng | `tests/test\_us04\_complete.py` |

| US05 | Tạo biên bản bàn giao | `tests/test\_us05\_handover\_create.py` |

| US06 | Quản lý thiết bị bàn giao | `tests/test\_us06\_handover\_items.py` |

| US07 | Người thuê xem và ký biên bản | `tests/test\_us07\_handover\_sign.py` |

| Database | Kiểm tra cấu trúc và ràng buộc dữ liệu | `tests/test\_database.py` |



Các trường hợp kiểm thử cần bao gồm:



\- Trường hợp xử lý thành công.

\- Trường hợp dữ liệu đầu vào không hợp lệ.

\- Trường hợp không tìm thấy dữ liệu.

\- Trường hợp người dùng không đủ quyền.

\- Trường hợp vi phạm quy tắc nghiệp vụ.

\- Trường hợp dữ liệu đã được cập nhật hoặc xác nhận trước đó.



\---



\## 8. TIÊU CHÍ NGHIỆM THU HỆ THỐNG



Hệ thống được xem là đáp ứng yêu cầu khi:



1\. Các chức năng US01–US07 được triển khai theo phạm vi mô tả.

2\. Phân quyền Admin, Staff và Renter được kiểm tra đúng.

3\. Trạng thái hợp đồng tuân thủ BR01.

4\. Mỗi hợp đồng không có nhiều hơn một biên bản bàn giao.

5\. Không thể chuyển hợp đồng sang Delivered khi người thuê chưa ký xác nhận.

6\. Không thể chỉnh sửa thiết bị sau khi biên bản đã được ký.

7\. Người thuê không thể xem hoặc ký biên bản thuộc hợp đồng của người khác.

8\. Các trường hợp lỗi được xử lý bằng mã HTTP phù hợp.

9\. Các chức năng có Unit Test tương ứng và kết quả kiểm thử được ghi nhận trong thư mục `docs/test-report/`.



\---



\## 9. TÀI LIỆU THAM CHIẾU



\- `docs/design/01\_kien\_truc\_erd.md`

\- `docs/design/02\_api\_contract.md`

\- `docs/release-notes/RELEASE\_NOTES.md`

\- `docs/test-report/`

\- `database/schema.sql`

\- `database/seed.sql`



\*\*Kết thúc tài liệu.\*\*

