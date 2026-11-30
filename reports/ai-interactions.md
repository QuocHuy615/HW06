# Nhật ký tương tác AI · HW06

**Công cụ** OpenAI Codex
**Ngày và giờ bắt đầu xử lý ghi nhận** 30/11/2026 21:22 (Asia/Saigon)

**Prompt của người dùng**

> tôi chọn các FR 2, 8, 18 giờ làm phần đầu tiên cho tôi

Codex diễn giải phần đầu tiên là bước sinh ca theo §6. Ba mục dưới đây ghi các bước xử lý trong cùng một lượt tương tác.

## FR-02 · POST /api/login

- **Đầu vào** README EShop FR-02, SEC-01 và đặc tả API §1.2.
- **Các bước sinh ca** Phân hoạch email và password trước. Sau đó dùng ngưỡng 1, 2, 3 lượt và thời gian khóa 30 giây để sinh ca trạng thái. Cuối cùng kiểm tra JSON, JWT, định danh tài khoản và phản hồi lỗi.
- **Đầu ra AI** [35 ca gốc](../test-cases/generated/fr-02.tsv), từ LOGIN-001 đến LOGIN-035.
- **Điểm cần rà soát** Định dạng email HTML5 là ràng buộc giao diện. Không áp dụng tiêu chí độ mạnh của FR-01 như điều kiện backend cho mọi lần login. Mã HTTP lỗi và schema con của user cần chốt khi audit.

## FR-08 · POST /api/checkout

- **Đầu vào** README EShop FR-07, FR-08, FR-10, SEC-02 và đặc tả API §4.3.
- **Các bước sinh ca** Phân hoạch theo giỏ, tổng tiền và địa chỉ. Tiếp theo thêm ca xác thực, hậu điều kiện giỏ và đơn. Cuối cùng kiểm tra mã đơn và schema phản hồi theo phần được mô tả.
- **Đầu ra AI** [35 ca gốc](../test-cases/generated/fr-08.tsv), từ CHK-001 đến CHK-035.
- **Điểm cần rà soát** FR-08 yêu cầu backend tính từ giỏ, nhưng §4.3 có total_amount trong ví dụ. Audit cần phân biệt chính sách từ chối khóa và chính sách bỏ qua khóa. Điều kiện địa chỉ, hợp đồng lỗi và tên khóa trong phản hồi chưa được quy định đầy đủ.
