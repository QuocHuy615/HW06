# Postman và Newman

Import [collection](hw06.postman_collection.json) và chọn [environment mẫu](eshop.example.postman_environment.json). Collection có một thư mục cho mỗi API. Thêm request và assertion sau khi audit ca kiểm thử. Dùng ID trong workbook để đặt tên request hoặc assertion.

| Biến | Phạm vi | Giá trị |
| --- | --- | --- |
| `baseUrl` | Environment | URL của backend EShop đang kiểm thử |
| `studentId` | Environment | MSSV dùng cho `X-Student-Id` |
| JWT khách hàng, JWT admin, `orderId` | Trong lượt chạy | Giá trị lấy từ phản hồi của bước chuẩn bị tương ứng |
| Thông tin đăng nhập bộ fixture | Cục bộ hoặc secrets CI | Thông tin được cấp cho môi trường kiểm thử |

Pre-request script ở cấp collection gắn `X-Student-Id` và ghi giá trị header vào Postman Console. Khi chạy thật, chụp màn hình console để làm bằng chứng. Giữ thông tin đăng nhập và JWT ngoài collection, môi trường mẫu, console và ảnh.

Trước khi chạy, kiểm tra URL với backend đích. EShop có bước khởi tạo lại dữ liệu khi khởi động. Dùng dữ liệu thử nghiệm có thể tạo lại cho các ca phụ thuộc khóa tài khoản hoặc trạng thái đơn.

Lưu báo cáo HTML và thông tin lượt chạy theo [quy ước bằng chứng](../evidence/README.md).
