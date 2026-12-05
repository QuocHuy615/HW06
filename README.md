# HW06 · API Testing cho EShop

Bài làm cá nhân. SUT là EShop tại `D:/Testing/eshop-sut`. Đề gốc nằm trong thư mục `specs/` cục bộ. Bộ ba API cần được đối chiếu với các thành viên trong nhóm theo §5.

| Pool | FR | API |
| --- | --- | --- |
| A | FR-02 | `POST /api/login` |
| B | FR-08 | `POST /api/checkout` |
| C | FR-18 | `PUT /api/admin/orders/:id/status` |

Dùng đăng nhập để lấy JWT của khách hàng và admin. Checkout trả về `orderId` để dùng ở API cập nhật trạng thái. Các thao tác chuẩn bị fixture hoặc xác minh kết quả chỉ hỗ trợ ba API trong phạm vi trên.

## Tệp làm việc

| Vị trí | Nội dung |
| --- | --- |
| [reports/main-report.md](reports/main-report.md) | Báo cáo chính, phạm vi, quy trình cho từng API và phụ lục |
| [reports/ai-audit.md](reports/ai-audit.md) · [reports/ai-critique.md](reports/ai-critique.md) | Mẫu Appendix AI Audit và AI Critique từ HW05 |
| [test-cases/hw06-test-cases.xlsx](test-cases/hw06-test-cases.xlsx) | Ca kiểm thử, audit từng ca và tổng hợp |
| [postman/](postman/) | Collection và environment mẫu cho ba API |
| [reports/ci-cd.md](reports/ci-cd.md) | Cấu hình và hai lượt CI/CD có bằng chứng |
| [reports/bug-report.md](reports/bug-report.md) | Lỗi đã xác minh, liên kết GitHub Issues và ảnh |
| [evidence/README.md](evidence/README.md) | Vị trí lưu kết quả Newman, ảnh console và ảnh CI/Issues |
| [Thiết kế và giả mã](agent-skill/design.md) · [Agent Skill](.agents/skills/eshop-api-case-generator/SKILL.md) · [Kịch bản video](agent-skill/video-script.md) | Trình sinh ca kiểm thử và hướng dẫn demo FR-08 |
| [reports/git-commit-log.txt](reports/git-commit-log.txt) | Bản xuất lịch sử commit |

## Các mốc commit theo §12

Dùng các mốc sau **cho từng API**, thay `<api>` bằng `login`, `checkout` hoặc `order-status`. Mỗi commit ghi phần thay đổi đã thực hiện.

| Bước | Nội dung cần lưu | Thông điệp commit gợi ý |
| --- | --- | --- |
| Sinh ca | Prompt theo từng bước, đầu ra AI và ca gốc, mục tiêu từ 35 ca/API | `test(<api>): generate initial cases` |
| Audit | Verdict VALID/INVALID/INCOMPLETE, lập luận và chỉnh sửa từng ca | `test(<api>): audit generated cases` |
| Bổ sung | Ít nhất 5 ca tự thêm và lý do AI bỏ sót | `test(<api>): add student-designed cases` |
| Thực thi | Collection, kết quả thực tế, liên kết Newman và lỗi đã xác minh | `test(<api>): execute and record results` |

Sau ba API, lưu cấu hình và bằng chứng CI/CD, hoàn thiện báo cáo và xuất lịch sử Git ở định dạng văn bản. Tạo riêng hai commit chạy CI mẫu để ghi nhận một lượt toàn bộ ca đạt và một lượt có một ca không đạt.

## Tổng hợp kiểm thử

Số liệu theo ID ca đã đối chiếu giữa workbook và [Newman run-01](evidence/newman/run-01/case-results.html). Hai quan sát checkout đang chờ chốt yêu cầu. [Báo cáo lỗi](reports/bug-report.md)

| API | AI sinh | Tự bổ sung | Đã chạy | Đạt | Không đạt | Lỗi xác minh |
| --- | ---: | ---: | ---: | ---: | ---: | ---: |
| FR-02 · Đăng nhập | 35 | 6 | 41 | 37 | 4 | 3 |
| FR-08 · Đặt hàng | 35 | 6 | 41 | 28 | 13 | 2 |
| FR-18 · Cập nhật trạng thái đơn | 35 | 6 | 41 | 37 | 4 | 2 |
| **Tổng · 3 API** | 105 | 18 | 123 | 102 | 21 | 7 |

## Tự chấm

| STT | Tiêu chí | Điểm tối đa | Tự chấm |
| --- | --- | ---: | ---: |
| 1 | API 1 · Sinh ca, audit, bổ sung, thực thi và báo lỗi | 30 | 28 |
| 2 | API 2 · Sinh ca, audit, bổ sung, thực thi và báo lỗi | 30 | 28 |
| 3 | API 3 · Sinh ca, audit, bổ sung, thực thi và báo lỗi | 30 | 28 |
| 4 | Thiết kế trình sinh ca kiểm thử bằng AI | 10 | 10 |
| | **Tổng** | **100** | **94** |

## Kiểm tra gói nộp theo §14

- [x] Báo cáo chính Markdown và PDF có phụ lục AI Audit.
- [x] Liên kết GitHub công khai chứa collection, script và báo cáo.
- [x] Postman collection JSON, Newman HTML và danh sách tính năng Postman đã dùng.
- [x] Báo cáo CI/CD có cấu hình, hai commit/lượt chạy mẫu, ảnh và liên kết.
- [x] Workbook Excel ca kiểm thử và tổng hợp.
- [x] Sơ đồ trình sinh ca do sinh viên tự vẽ (PNG hoặc Mermaid) và giả mã (.md hoặc .py).
- [x] Báo cáo lỗi Markdown, liên kết GitHub Issues và ảnh cho từng lỗi xác minh được.
- [x] AI Audit và AI Critique ở cả Markdown và PDF. AI Critique dài 200–300 từ.
- [x] Nhật ký Git dạng văn bản. Ảnh console có `X-Student-Id` và bằng chứng chạy thật.
- [x] Gói nộp Moodle theo tên `<StudentID>_HW06_AI_API_<SelfAssessedGrade>.zip`. Điểm tự chấm có ba chữ số từ `000` đến `100`.

Có thể nộp thêm đặc tả OpenAPI đã audit nếu có chuyển đổi từ đặc tả gốc.
