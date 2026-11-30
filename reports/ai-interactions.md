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
