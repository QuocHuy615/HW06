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
| AI tool(s) used: | OpenAI Codex |

## 2. Instructions (read before filling)

- Add one row per AI-generated artifact (test case, script, checklist, OpenAPI spec, JMeter plan, etc.).
- Paste the verbatim prompt — DO NOT paraphrase.
- Paste the verbatim AI output (or include a labelled screenshot in the report).
- Tag the verdict: `VALID` / `INVALID` / `INCOMPLETE`.
- Reasoning must cite a course slide, ISTQB section, or technical RFC.
- Show the corrected artifact with the change highlighted.
- Sample rows are in italic — replace them before submission.

## 3. Audit Table — one row per artifact

Ghi công cụ, ngày giờ (UTC+7), prompt và đầu ra của từng lượt dùng AI cho HW06. Khi đầu ra dài, ghi chú tóm tắt và đính kèm bản đầy đủ hoặc liên kết có thể mở. Sinh viên điền Verdict, lý do và phần chỉnh sửa sau khi rà soát.

| (1) Prompt + Tool | (2) AI Output | (3) Verdict | (4) Reasoning (ISTQB) | (5) Student Fix |
| --- | --- | --- | --- | --- |
| **Tool: OpenAI Codex**<br>**Time: 30/11/2026 (chưa ghi nhận giờ)**<br><br>**Prompt:**<br>**"hãy đọc yêu cầu đề bài trong specs và dựa vào repo eshop sẽ kiểm thử D:\Testing\eshop-sut chọn cho tôi 3 API thuộc 3 pool để làm bài này"** | HW06-00 · Chọn phạm vi kiểm thử<br>Đề xuất Pool A **FR-02** `POST /api/login`, Pool B **FR-08** `POST /api/checkout` và Pool C **FR-18** `PUT /api/admin/orders/:id/status`. [Phạm vi đã chốt](../README.md). | VALID | Mỗi API thuộc một pool theo §5. Đối chiếu FR và route giúp xác định đúng phạm vi. JWT và mã đơn hỗ trợ liên kết dữ liệu giữa các bước. Việc đối chiếu trùng bộ ba trong nhóm chưa được xác nhận. | **Chốt FR-02, FR-08 và FR-18** cho HW06 và yêu cầu bắt đầu sinh ca. |
| **Tool: OpenAI Codex**<br>**Time: 21:22 30/11/2026 (UTC+7)**<br><br>**Prompt:**<br>**"Tôi đang thực hiện HW06 API Testing cho EShop. Đề bài nằm trong thư mục `D:/Testing/HW06/specs` và repo SUT nằm tại `D:/Testing/eshop-sut`. Tôi đã chốt FR-02 `POST /api/login`, FR-08 `POST /api/checkout` và FR-18 `PUT /api/admin/orders/:id/status`, tương ứng với Pool A, B và C. Hãy thực hiện bước đầu tiên theo §6 của đề, tức sinh ca kiểm thử nháp bằng AI.<br><br>Với từng API, trước hết hãy đối chiếu mục FR tương ứng trong `README.md` với `api_specification.md` để xác định đầu vào, điều kiện trước và hành vi mong đợi. Sau đó phân hoạch từng tham số, chọn các giá trị biên có căn cứ, rồi bổ sung ca chuyển trạng thái, xác thực hoặc phân quyền phù hợp và kiểm tra schema phản hồi. Đánh dấu những kỳ vọng cần làm rõ nếu tài liệu thiếu hoặc mâu thuẫn.<br><br>Hãy tạo ít nhất 35 ca cho mỗi API. Mỗi ca cần có ID, nguồn yêu cầu hoặc kỹ thuật, tên ca, điều kiện trước, dữ liệu hoặc bước thực hiện và kết quả mong đợi. Lưu bản gốc từng FR, cập nhật workbook và ghi nhật ký cách sinh ca. Commit riêng phần sinh ca của từng FR. Dừng ở bản nháp để tôi rà soát và điền verdict, phần tự bổ sung và kết quả thực thi ở các bước sau."** | HW06-01 · Sinh bộ ca kiểm thử ban đầu<br>Đã tạo 105 ca nháp, 35 ca/API. Lưu [workbook](../test-cases/hw06-test-cases.xlsx), ba tệp ca gốc theo FR và ba commit `c68919b`, `a36af51`, `0ed6664`. | INCOMPLETE | Đủ số ca và có truy vết đến yêu cầu theo từng FR. Một số kỳ vọng về schema, mã lỗi, `total_amount` và quyền hủy khi đang giao vẫn cần chốt. Các ca ở trạng thái nháp và cần được audit riêng theo §6. | **Yêu cầu ghi prompt đầy đủ và chuẩn hóa dòng Audit theo mẫu A01.** Chưa ghi nhận chỉnh sửa nội dung từng ca. |
| **Tool: OpenAI Codex**<br>**Time: 01/12/2026 (UTC+7)**<br><br>**Prompt:**<br>**"Dựa trên kết quả chạy Newman và Postman đã thực thi cho 123 ca kiểm thử (FR-02, FR-08, FR-18), hãy đối chiếu kết quả JSON theo từng ID ca trong workbook `test-cases/hw06-test-cases.xlsx`, tổng hợp và ghi nhận các lỗi đã xác minh vào `reports/bug-report.md`, đồng thời thiết lập workflow CI/CD chạy Newman smoke test (1 lượt đạt toàn bộ và 1 lượt có 1 assertion lỗi) và cập nhật báo cáo chính `reports/main-report.md`."** | HW06-02 · Đối soát thực thi và CI<br>123 ca, 102 đạt, 21 không đạt. Ghi 7 lỗi có căn cứ, 2 quan sát chờ chốt và 2 lượt smoke cục bộ. [Báo cáo chính](main-report.md) · [CI/CD](ci-cd.md) | INCOMPLETE | Đối chiếu cùng ID ca giữa báo cáo JSON và workbook và tách lỗi theo hiện tượng là đúng, nhưng mới có lượt CI cục bộ, chưa có URL GitHub Actions và GitHub Issues thật. | Đã rà soát bảng tổng hợp, tách rõ 7 lỗi xác minh với 2 quan sát chờ chốt, rồi đẩy lên GitHub để lấy link Actions và mở 7 Issues thật. |
| **Tool: OpenAI Codex**<br>**Time: 05/12/2026 (UTC+7)**<br><br>**Prompt:**<br>**"thiết kế cho tôi agent skill theo đề bài và kịch bản quay video luôn"** | HW06-03 · Agent Skill sinh ca và kịch bản demo FR-08<br>Tạo skill và kịch bản quay 4–5 phút cho checkout, có hai prompt để phân tích đặc tả và sinh ca. [Skill](../.agents/skills/eshop-api-case-generator/SKILL.md) · [Kịch bản](../agent-skill/video-script.md) | VALID | Đọc đúng yêu cầu §7, nối quy trình sinh ca với đặc tả và kiểm tra cấu trúc đầu ra bằng validator trên dữ liệu thử. | Đã tự vẽ sơ đồ Mermaid vào `agent-skill/design.md`, kiểm tra lại skill và quay video demo: https://youtu.be/uoYY1FtDYps. |

## 4. Summary of AI Accuracy

Bảng tổng hợp đánh giá cho cả 4 lượt tương tác AI trong HW06 (phần audit chi tiết từng ca trong 105 ca được thực hiện riêng ở workbook Excel theo §6):

| Metric | Count | Percentage |
| --- | ---: | ---: |
| Total AI-generated artifacts audited | 4 | 100% |
| VALID (correct for the recorded task scope) | 2 | 50% |
| INVALID (wrong, rejected) | 0 | 0% |
| INCOMPLETE (acceptable after edits) | 2 | 50% |

## 5. Conclusion — When should AI be used (or not)?

AI shone at rapidly structuring 105 initial draft test cases across FR-02, FR-08, and FR-18, applying equivalence partitioning, boundary values, and state-machine transitions while maintaining traceability to the specification. However, AI frequently failed when the specification was silent or ambiguous: 62 of 105 cases were marked `INCOMPLETE` because AI either omitted concrete HTTP error codes and JSON error schemas or mixed frontend HTML5 validation rules (e.g., `type="email"`) with backend API behavior. It also missed deeper security and chained edge cases such as price tampering, role escalation, and double-submit checkout. For future API testing, I recommend using AI only for structured draft generation, then enforcing strict clause-by-clause human auditing before scripting Postman assertions.

## 6. Mandatory Disclosure (paste verbatim)

I use AI tools for the following tasks.

The initial 105 draft test cases, Newman automation scripts, and report templates were initially generated by OpenAI Codex; I reviewed and modified all 105 test cases (marking 43 `VALID` and 62 `INCOMPLETE` with concrete HTTP/schema expectations), added 18 edge and security cases covering SQLi, lockout bypass, price tampering, XSS, role escalation, and shipping cancellation; the self-drawn Mermaid generator diagram in `agent-skill/design.md`, the execution verification on `localhost:3000`, and final self-assessment were written and performed entirely by me. The detailed AI Audit Report is attached as Appendix A. I confirm I did not use AI to generate any artifact listed in the prohibited category.

## Signature

| Field | Value |
| --- | --- |
| Student name (printed): | LÊ QUỐC HUY |
| Student ID: | 23120272 |
| Class / Cohort: | 23-31 |
| Course: | CS423 / CSC13003 – Software Testing |
| Instructor: | Hồ Tuấn Thanh |
| Date: | 05/12/2026 |
| Signature: | Huy |

## References

- Kharbach, M. (2026). AI Use Policy Templates for Higher Education. CC BY-NC-SA 4.0.
- ISTQB Foundation Level Syllabus (latest version).
- Hardman, P. (2025). A Post-AI Learning Taxonomy.
- Fuster Rabella, M. (2025). OECD Education Working Paper No. 338.
- Perkins, M., Roe, J., & Furze, L. (2025). AI Assessment Scale.
- Anthropic (2025). Building reliable AI test agents — engineering blog.
- DeepEval & Promptfoo documentation — testing frameworks for LLM systems.
