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
| Reporting date: | 05/12/2026 |
| AI tool(s) used: | OpenAI Codex, Antigravity |

## 2. Audit Table

Ghi công cụ, ngày giờ (UTC+7), prompt và đầu ra của từng lượt dùng AI cho HW06. Khi đầu ra dài, ghi chú tóm tắt và đính kèm bản đầy đủ hoặc liên kết có thể mở. Sinh viên điền Verdict, lý do và phần chỉnh sửa sau khi rà soát.

| (1) Prompt + Tool | (2) AI Output | (3) Verdict | (4) Reasoning (ISTQB) | (5) Student Fix |
| --- | --- | --- | --- | --- |
| **Tool: OpenAI Codex**<br>**Time: 30/11/2026 (chưa ghi nhận giờ)**<br><br>**Prompt:**<br>**"hãy đọc yêu cầu đề bài trong specs và dựa vào repo eshop sẽ kiểm thử D:\Testing\eshop-sut chọn cho tôi 3 API thuộc 3 pool để làm bài này"** | HW06-00 · Chọn phạm vi kiểm thử<br>Đề xuất Pool A **FR-02** `POST /api/login`, Pool B **FR-08** `POST /api/checkout` và Pool C **FR-18** `PUT /api/admin/orders/:id/status`. [Phạm vi đã chốt](../README.md). | VALID | Mỗi API thuộc một pool theo §5. Đối chiếu FR và route giúp xác định đúng phạm vi. JWT và mã đơn hỗ trợ liên kết dữ liệu giữa các bước. Việc đối chiếu trùng bộ ba trong nhóm chưa được xác nhận. | **Chốt FR-02, FR-08 và FR-18** cho HW06 và yêu cầu bắt đầu sinh ca. |
| **Tool: OpenAI Codex**<br>**Time: 21:22 30/11/2026 (UTC+7)**<br><br>**Prompt:**<br>**"Tôi đang thực hiện HW06 API Testing cho EShop. Đề bài nằm trong thư mục `D:/Testing/HW06/specs` và repo SUT nằm tại `D:/Testing/eshop-sut`. Tôi đã chốt FR-02 `POST /api/login`, FR-08 `POST /api/checkout` và FR-18 `PUT /api/admin/orders/:id/status`, tương ứng với Pool A, B và C. Hãy thực hiện bước đầu tiên theo §6 của đề, tức sinh ca kiểm thử nháp bằng AI.<br><br>Với từng API, trước hết hãy đối chiếu mục FR tương ứng trong `README.md` với `api_specification.md` để xác định đầu vào, điều kiện trước và hành vi mong đợi. Sau đó phân hoạch từng tham số, chọn các giá trị biên có căn cứ, rồi bổ sung ca chuyển trạng thái, xác thực hoặc phân quyền phù hợp và kiểm tra schema phản hồi. Đánh dấu những kỳ vọng cần làm rõ nếu tài liệu thiếu hoặc mâu thuẫn.<br><br>Hãy tạo ít nhất 35 ca cho mỗi API. Mỗi ca cần có ID, nguồn yêu cầu hoặc kỹ thuật, tên ca, điều kiện trước, dữ liệu hoặc bước thực hiện và kết quả mong đợi. Lưu bản gốc từng FR, cập nhật workbook và ghi nhật ký cách sinh ca. Commit riêng phần sinh ca của từng FR. Dừng ở bản nháp để tôi rà soát và điền verdict, phần tự bổ sung và kết quả thực thi ở các bước sau."** | HW06-01 · Sinh bộ ca kiểm thử ban đầu<br>Đã tạo 105 ca nháp, 35 ca/API. Lưu [workbook](../test-cases/hw06-test-cases.xlsx), ba tệp ca gốc theo FR và ba commit `c68919b`, `a36af51`, `0ed6664`. | INCOMPLETE | Đủ số ca và có truy vết đến yêu cầu theo từng FR. Một số kỳ vọng về schema, mã lỗi, `total_amount` và quyền hủy khi đang giao vẫn cần chốt. Các ca ở trạng thái nháp và cần được audit riêng theo §6. | **Yêu cầu ghi prompt đầy đủ và chuẩn hóa dòng Audit theo mẫu A01.** Chưa ghi nhận chỉnh sửa nội dung từng ca. |
| **Tool: OpenAI Codex**<br>**Time: 01/12/2026 (UTC+7)**<br><br>**Prompt:**<br>**"làm cho tôi"**<br>Theo ngữ cảnh lượt trước, đối soát Newman và Postman đã chạy, cập nhật Excel, ghi nhận lỗi và thiết lập CI. | HW06-02 · Đối soát thực thi và CI<br>123 ca, 102 đạt, 21 không đạt. Ghi 7 lỗi có căn cứ, 2 quan sát chờ chốt và 2 lượt smoke cục bộ. [Báo cáo chính](main-report.md) · [CI/CD](ci-cd.md) | — | Đối chiếu cùng ID ca giữa báo cáo JSON và workbook. Đếm lỗi theo hiện tượng có căn cứ, tránh cộng trùng các assertion. | Sinh viên đã cung cấp lượt chạy Newman và Postman. Chưa ghi nhận rà soát đối với đầu ra của lượt này. |

## 3. Summary of AI Accuracy

Verdict dưới đây là đánh giá sơ bộ của Codex ở cấp lượt tương tác. Bảng tổng hợp tính hai lượt HW06 đã có verdict. Phần audit từng ca do sinh viên thực hiện theo §6.

| Metric | Count | Percentage |
| --- | ---: | ---: |
| Total AI-generated artifacts audited | 2 | 100% |
| VALID (correct for the recorded task scope) | 1 | 50% |
| INVALID (wrong, rejected) | 0 | 0% |
| INCOMPLETE (acceptable after edits) | 1 | 50% |

## 4. Conclusion

Các phiên làm việc với AI giúp rút ngắn thời gian sinh 105 ca nháp và dựng khung collection/CI, nhưng toàn bộ kỳ vọng chưa có căn cứ trong đặc tả (62/105 ca `INCOMPLETE`) đều phải được rà soát, chốt lại theo `README.md` và `api_specification.md` trước khi chạy Newman. Khi thực thi thực tế, sinh viên tự bổ sung 18 ca bảo mật/biên/chuyển trạng thái (`LOGIN-036`–`041`, `CHK-036`–`041`, `ORD-036`–`041`) và phát hiện các lỗi cốt lõi như lộ mật khẩu plaintext (`BUG-02`), tin `total_amount` client (`BUG-05`), thiếu kiểm tra `role=admin` (`BUG-08`) và cho phép user hủy đơn đang giao (`BUG-09`).

## 5. AI Use Disclosure

I use AI tools for the following tasks.

- Hỗ trợ đề xuất phạm vi 3 API thuộc 3 pool (`FR-02`, `FR-08`, `FR-18`) và sinh 105 ca kiểm thử nháp ban đầu.
- Hỗ trợ đối chiếu và cập nhật kết quả audit từng ca, tự động hóa collection Postman, chạy Newman và tổng hợp báo cáo.
- Sinh viên trực tiếp rà soát toàn bộ 105 ca (`VALID`/`INCOMPLETE`), tự thiết kế thêm 18 ca (`Quốc Huy`), tự vẽ sơ đồ Mermaid trình sinh ca trong `agent-skill/design.md`, kiểm chứng kết quả chạy thật trên SUT và chịu trách nhiệm toàn bộ nội dung nộp bài.

## Signature

| Field | Value |
| --- | --- |
| Student name (printed): | LÊ QUỐC HUY |
| Student ID: | 23120272 |
| Class / Cohort: | 23-31 |
| Course: | CS423 / CSC13003 – Software Testing |
| Instructor: | — |
| Date: | 05/12/2026 |
| Signature: | Lê Quốc Huy |

## References

- FIT@HCMUS. *[AI-02] AI Audit Report (English), 2026 v1.0*. Mẫu báo cáo môn Software Testing.
- FIT@HCMUS. *2026 HW06 API Testing (English)*, §9–11 và §14.
