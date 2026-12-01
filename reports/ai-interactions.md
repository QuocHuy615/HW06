# Nhật ký tương tác AI · HW06

## HW06-00 · Chọn ba API

**Công cụ** OpenAI Codex
**Ngày** 30/11/2026 (UTC+7, chưa ghi nhận giờ)

**Câu đã gửi ban đầu**

> hãy đọc yêu cầu đề bài trong specs và dựa vào repo eshop sẽ kiểm thử D:\Testing\eshop-sut chọn cho tôi 3 API để làm bài này

**Câu ghi trong bảng AI Audit do sinh viên cung cấp khi cập nhật log**

> hãy đọc yêu cầu đề bài trong specs và dựa vào repo eshop sẽ kiểm thử D:\Testing\eshop-sut chọn cho tôi 3 API thuộc 3 pool để làm bài này

**Đầu ra AI** Chọn một API từ mỗi Pool A, B và C. Sinh viên xác nhận FR-02, FR-08 và FR-18 ở lượt sau. [Phạm vi](../README.md).

## HW06-01 · Sinh ca kiểm thử

**Công cụ** OpenAI Codex
**Ngày và giờ bắt đầu xử lý ghi nhận** 30/11/2026 21:22 (Asia/Saigon)

**Prompt của người dùng**

> tôi chọn các FR 2, 8, 18 giờ làm phần đầu tiên cho tôi

Codex diễn giải phần đầu tiên là bước sinh ca theo §6. Ba mục dưới đây ghi các bước xử lý trong cùng một lượt tương tác.

## Prompt biên tập

Bản dưới đây diễn đạt đầy đủ yêu cầu của lượt trên để đưa vào hồ sơ. Câu đã gửi được ghi nguyên văn ở trên.

> Tôi đang thực hiện HW06 API Testing cho EShop. Đề bài nằm trong thư mục `D:/Testing/HW06/specs` và repo SUT nằm tại `D:/Testing/eshop-sut`. Tôi đã chốt FR-02 `POST /api/login`, FR-08 `POST /api/checkout` và FR-18 `PUT /api/admin/orders/:id/status`, tương ứng với Pool A, B và C. Hãy thực hiện bước đầu tiên theo §6 của đề, tức sinh ca kiểm thử nháp bằng AI.
>
> Với từng API, trước hết hãy đối chiếu mục FR tương ứng trong `README.md` với `api_specification.md` để xác định đầu vào, điều kiện trước và hành vi mong đợi. Sau đó phân hoạch từng tham số, chọn các giá trị biên có căn cứ, rồi bổ sung ca chuyển trạng thái, xác thực hoặc phân quyền phù hợp và kiểm tra schema phản hồi. Đánh dấu những kỳ vọng cần làm rõ nếu tài liệu thiếu hoặc mâu thuẫn.
>
> Hãy tạo ít nhất 35 ca cho mỗi API. Mỗi ca cần có ID, nguồn yêu cầu hoặc kỹ thuật, tên ca, điều kiện trước, dữ liệu hoặc bước thực hiện và kết quả mong đợi. Lưu bản gốc từng FR, cập nhật workbook và ghi nhật ký cách sinh ca. Commit riêng phần sinh ca của từng FR. Dừng ở bản nháp để tôi rà soát và điền verdict, phần tự bổ sung và kết quả thực thi ở các bước sau.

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

## FR-18 · PUT /api/admin/orders/:id/status

- **Đầu vào** README EShop FR-10, FR-12, FR-18, SEC-02, SEC-03 và đặc tả API §6.2.
- **Các bước sinh ca** Liệt kê ca cho các bước chuyển hợp lệ và các trạng thái đích không cho phép. Phân hoạch id và status. Sau đó bổ sung điều kiện xác thực, hợp đồng phân quyền và schema.
- **Đầu ra AI** [35 ca gốc](../test-cases/generated/fr-18.tsv), từ ORD-001 đến ORD-035.
- **Điểm cần rà soát** Việc admin hủy đơn đang giao cần chốt giữa sơ đồ FR-10 và ghi chú. Ca SEC-03 mô tả kiểm chứng hợp đồng vai trò trên mock hoặc lớp phân quyền. Schema phản hồi chính xác cần làm rõ.

## HW06-02 · Đối soát kết quả Newman và CI

**Công cụ** OpenAI Codex
**Ngày** 01/12/2026 (UTC+7)

**Câu đã gửi**

> làm cho tôi

Yêu cầu tiếp nối hướng dẫn đối soát kết quả, báo cáo lỗi và cấu hình CI/CD sau khi sinh viên đã chạy Newman và Postman.

**Đầu ra AI** Đối chiếu 123 ca giữa workbook và báo cáo gốc, phân loại 21 ca không đạt, cập nhật tài liệu và workbook. Thêm workflow smoke và chạy hai mẫu Newman cục bộ trên EShop riêng. Hỗ trợ bản nháp AI Critique và giả mã. [Bằng chứng thực thi](../evidence/newman/run-01/case-results.html) · [Báo cáo CI/CD](ci-cd.md)
