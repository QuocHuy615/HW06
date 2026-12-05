# Báo cáo lỗi · HW06

Nguồn quan sát là Newman run-01 trên `http://localhost:3000`, bắt đầu lúc 21:15:11 ngày 01/12/2026 (UTC+7). Mỗi liên kết trong bảng dẫn tới kết quả HTTP và assertion theo ID ca trong bản trích xuất từ JSON gốc.

## Lỗi có căn cứ từ đặc tả hoặc từ kết quả HTTP

| ID | FR và ca | Yêu cầu và kỳ vọng | Quan sát từ Newman | Mức độ đề xuất |
| --- | --- | --- | --- | --- |
| BUG-01 | FR-02 · [LOGIN-027](../evidence/newman/run-01/case-results.html#LOGIN-027) | FR-02 quy định khóa 30 giây | Sau thời gian chờ trong collection, đăng nhập hợp lệ vẫn trả HTTP 403 | Cao |
| BUG-02 | FR-02 · [LOGIN-032](../evidence/newman/run-01/case-results.html#LOGIN-032), [LOGIN-034](../evidence/newman/run-01/case-results.html#LOGIN-034) | API §1.2 mô tả thông tin người dùng, dữ liệu xác thực phải được bảo vệ | Phản hồi HTTP 200 có trường mật khẩu trong object người dùng. Hai assertion cùng phản ánh lỗi này | Cao |
| BUG-03 | FR-02 · [LOGIN-040](../evidence/newman/run-01/case-results.html#LOGIN-040) | API §1.2 nhận JSON, yêu cầu có kiểu nội dung không hỗ trợ cần được xử lý như lỗi phía client | Máy chủ trả HTTP 500 khi gặp kiểu nội dung không hỗ trợ | Trung bình |
| BUG-04 | FR-08 · [CHK-028](../evidence/newman/run-01/case-results.html#CHK-028) | FR-08 yêu cầu giỏ rỗng sau checkout thành công | Bước đọc giỏ sau checkout trả HTTP 200 và assertion giỏ rỗng thất bại | Trung bình |
| BUG-05 | FR-08 · [CHK-036](../evidence/newman/run-01/case-results.html#CHK-036) | FR-08 yêu cầu tổng ghi nhận được tính từ giỏ trên backend | Bước đối chiếu bản ghi đơn cho thấy tổng lưu khác giá trị tính theo giỏ | Cao |
| BUG-08 | FR-18 · [ORD-033](../evidence/newman/run-01/case-results.html#ORD-033), [ORD-036](../evidence/newman/run-01/case-results.html#ORD-036), [ORD-037](../evidence/newman/run-01/case-results.html#ORD-037) | FR-12 và SEC-03 yêu cầu quyền admin trên endpoint quản trị | Hai ca nhận HTTP 200 với vai trò khách hàng. Ca thứ ba nhận lỗi chuyển trạng thái HTTP 400, là bằng chứng hỗ trợ về thứ tự kiểm tra | Cao |
| BUG-09 | FR-10 · [ORD-041](../evidence/newman/run-01/case-results.html#ORD-041) | FR-10 cấm khách hàng hủy đơn đang giao | Endpoint hủy đơn trả HTTP 200. Đây là ca đối chiếu trong nhóm FR-18 | Cao |

## Quan sát cần chốt kỳ vọng

| ID | Ca | Quan sát và câu hỏi đặc tả |
| --- | --- | --- |
| BUG-06 | [CHK-015](../evidence/newman/run-01/case-results.html#CHK-015) đến [CHK-022](../evidence/newman/run-01/case-results.html#CHK-022) | Checkout chấp nhận các giá trị địa chỉ thiếu hoặc không hợp lệ và trả mã đơn. API §4.3 chỉ có ví dụ JSON. Cần chốt trường bắt buộc, các kiểu được chấp nhận và hành vi khi thiếu địa chỉ. |
| BUG-07 | [CHK-027](../evidence/newman/run-01/case-results.html#CHK-027), [CHK-035](../evidence/newman/run-01/case-results.html#CHK-035), [CHK-040](../evidence/newman/run-01/case-results.html#CHK-040) | Checkout tạo đơn trong các ca có giỏ rỗng hoặc gửi lặp. Cần chốt quy tắc khi giỏ rỗng và hợp đồng cho request lặp trước khi tính thành lỗi riêng. |

## GitHub Issues và ảnh

[Ảnh ca đại diện cho bảy lỗi](../evidence/issues/newman-findings.jpg) chụp bản đối chiếu từ JSON Newman.

| ID lỗi | GitHub Issue |
| --- | --- |
| BUG-01 | https://github.com/QuocHuy615/HW06/issues/1 |
| BUG-02 | https://github.com/QuocHuy615/HW06/issues/2 |
| BUG-03 | https://github.com/QuocHuy615/HW06/issues/3 |
| BUG-04 | https://github.com/QuocHuy615/HW06/issues/4 |
| BUG-05 | https://github.com/QuocHuy615/HW06/issues/5 |
| BUG-08 | https://github.com/QuocHuy615/HW06/issues/6 |
| BUG-09 | https://github.com/QuocHuy615/HW06/issues/7 |
