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
| **HW06-01 · OpenAI Codex**<br>30/11/2026 21:22 (UTC+7, bắt đầu xử lý)<br>Sinh ca theo §6 cho FR-02, FR-08 và FR-18. [Prompt gốc và bản biên tập](ai-interactions.md) | 105 ca nháp, 35 ca/API. Đã lưu vào [workbook](../test-cases/hw06-test-cases.xlsx) và ba commit `c68919b`, `a36af51`, `0ed6664`. | — | — | — |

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
