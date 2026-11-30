Faculty of Information Technology (FIT) – Ho Chi Minh City University of Science (HCMUS)

CS423 / CSC13003 – Software Testing (AI-augmented · 2026)

AI POLICY · TEMPLATES — 2026 v1.0

# AI Audit Report — HW06

Adapted from Med Kharbach, PhD (2026) — AI Use Policy Templates for Higher Education. CC BY-NC-SA 4.0. This adaptation is prepared for FIT@HCMUS – CS423 / CSC15003 Software Testing course.

## 1. Student Information

| Field | Value |
| --- | --- |
| Student name (printed): | LÊ QUỐC HUY |
| Student ID: | 23120272 |
| Class / Cohort: | 23-31 |
| Assignment ID: | HW06 |
| Reporting date: | — |
| AI tool(s) used: | OpenAI Codex |

## 2. Audit Table

Ghi công cụ, ngày giờ (UTC+7), prompt và đầu ra của từng lượt dùng AI cho HW06. Khi đầu ra dài, ghi chú tóm tắt và đính kèm bản đầy đủ hoặc liên kết có thể mở. Sinh viên điền Verdict, lý do và phần chỉnh sửa sau khi rà soát.

Dòng A01 bên dưới lấy từ HW05 để minh họa cách điền. Hãy xóa dòng mẫu khi nhập log thật của HW06. Số liệu ở mục 3 chỉ tính các lượt HW06 đã audit.

| (1) Prompt + Tool | (2) AI Output | (3) Verdict | (4) Reasoning (ISTQB) | (5) Student Fix |
| --- | --- | --- | --- | --- |
| **Tool: OpenAI Codex**<br>**Time: 16:50 21/11/2026**<br><br>**Prompt:**<br>**"bạn hãy đọc yêu cầu đề bài trên cho hw05 và hướng dẫn tôi làm bài từng phần. source e-shop ở D:\Testing\eshop-sut. bước đầu tiên là làm gì"** | A01 · Phân tích yêu cầu và đề xuất quy trình<br>Đề xuất chuẩn bị workflow, thiết kế Load/Stress/Spike cùng một luồng, thu log và bằng chứng; phát hiện backend reset CSDL khi khởi động. Workflow của HW05. | VALID | Nội dung xác định đúng test basis và ba nhóm endpoint trong HW05 §5–6. Workflow ban đầu là ví dụ đề xuất trước khi phạm vi FR được chốt; chưa phải kết quả thực thi hiệu năng. | **Chốt phạm vi FR-02 → FR-05 → FR-08 → FR-11** cho bài làm. |
| **Tool: OpenAI Codex**<br>**Time: 21:22 30/11/2026 (UTC+7)**<br><br>**Prompt:**<br>**"Tôi đang thực hiện HW06 API Testing cho EShop. Đề bài nằm trong thư mục `D:/Testing/HW06/specs` và repo SUT nằm tại `D:/Testing/eshop-sut`. Tôi đã chốt FR-02 `POST /api/login`, FR-08 `POST /api/checkout` và FR-18 `PUT /api/admin/orders/:id/status`, tương ứng với Pool A, B và C. Hãy thực hiện bước đầu tiên theo §6 của đề, tức sinh ca kiểm thử nháp bằng AI.<br><br>Với từng API, trước hết hãy đối chiếu mục FR tương ứng trong `README.md` với `api_specification.md` để xác định đầu vào, điều kiện trước và hành vi mong đợi. Sau đó phân hoạch từng tham số, chọn các giá trị biên có căn cứ, rồi bổ sung ca chuyển trạng thái, xác thực hoặc phân quyền phù hợp và kiểm tra schema phản hồi. Đánh dấu những kỳ vọng cần làm rõ nếu tài liệu thiếu hoặc mâu thuẫn.<br><br>Hãy tạo ít nhất 35 ca cho mỗi API. Mỗi ca cần có ID, nguồn yêu cầu hoặc kỹ thuật, tên ca, điều kiện trước, dữ liệu hoặc bước thực hiện và kết quả mong đợi. Lưu bản gốc từng FR, cập nhật workbook và ghi nhật ký cách sinh ca. Commit riêng phần sinh ca của từng FR. Dừng ở bản nháp để tôi rà soát và điền verdict, phần tự bổ sung và kết quả thực thi ở các bước sau."**<br>Bản biên tập. [Câu đã gửi và nhật ký](ai-interactions.md). | HW06-01 · Sinh bộ ca kiểm thử ban đầu<br>Tạo 105 ca nháp, 35 ca cho mỗi FR. Ghi [workbook](../test-cases/hw06-test-cases.xlsx), tệp ca gốc theo FR và các commit `c68919b`, `a36af51`, `0ed6664`. | — | Ca nháp dùng phân hoạch tương đương, giá trị biên, chuyển trạng thái và kiểm tra schema. Cần đối chiếu các kỳ vọng còn mở với đặc tả trước khi gán verdict. | — |

## 3. Summary of AI Accuracy

| Metric | Count | Percentage |
| --- | ---: | ---: |
| Total AI-generated artifacts audited | — | — |
| VALID (correct for the recorded task scope) | — | — |
| INVALID (wrong, rejected) | — | — |
| INCOMPLETE (acceptable after edits) | — | — |

## 4. Conclusion

<!-- Điền sau khi rà soát các lượt của HW06. -->

## 5. AI Use Disclosure

I use AI tools for the following tasks.

<!-- Liệt kê các tác vụ thực tế, cách rà soát và nội dung sinh viên tự thực hiện. -->

## Signature

| Field | Value |
| --- | --- |
| Student name (printed): | LÊ QUỐC HUY |
| Student ID: | 23120272 |
| Class / Cohort: | 23-31 |
| Course: | CS423 / CSC13003 – Software Testing |
| Instructor: | — |
| Date: | — |
| Signature: | — |

## References

- FIT@HCMUS. *[AI-02] AI Audit Report (English), 2026 v1.0*. Mẫu báo cáo môn Software Testing.
- FIT@HCMUS. *2026 HW06 API Testing (English)*, §9–11 và §14.
