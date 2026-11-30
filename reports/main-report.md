# HW06 · Báo cáo kiểm thử API EShop

| Thông tin | Giá trị |
| --- | --- |
| Sinh viên | Lê Quốc Huy |
| MSSV | 23120272 |
| Lớp | 23-31 |
| Repo bài làm công khai | — |
| Phiên bản SUT (commit) | — |
| Ngày báo cáo | — |

## 1. Phạm vi và cơ sở kiểm thử

| Pool | FR | Endpoint | Nguồn kỳ vọng |
| --- | --- | --- | --- |
| A | FR-02 | `POST /api/login` | README của SUT, FR-02 · Đặc tả API §1.2 |
| B | FR-08 | `POST /api/checkout` | README của SUT, FR-08 · Đặc tả API §4.3 |
| C | FR-18 | `PUT /api/admin/orders/:id/status` | README của SUT, FR-10/FR-12/FR-18 · Đặc tả API §6.2 |

Đề HW06 §5–6 yêu cầu ba API từ ba pool cùng với kiểm thử phân hoạch đầu vào, chuyển trạng thái, bảo mật theo đặc tả và schema phản hồi. Dùng README và `api_specification.md` của SUT để truy vết kỳ vọng. Ghi nhận chênh lệch giữa hai nguồn và cách chốt kỳ vọng trước khi thực thi.

## 2. Môi trường và dữ liệu

| Hạng mục | Giá trị thực tế |
| --- | --- |
| Host, cổng và phiên bản runtime | — |
| Phiên bản Postman/Newman | — |
| Nguồn và cách khởi tạo dữ liệu thử nghiệm | — |
| Biến dùng để liên kết JWT và mã đơn | — |
| Bằng chứng header `X-Student-Id` | — |

## 3. Quy trình cho từng API

| Bước | FR-02 · Login | FR-08 · Checkout | FR-18 · Order status |
| --- | --- | --- | --- |
| Sinh ca với AI từng bước (mục tiêu ≥35/API) | [35 ca](../test-cases/generated/fr-02.tsv) | [35 ca](../test-cases/generated/fr-08.tsv) | [35 ca](../test-cases/generated/fr-18.tsv) |
| Audit từng ca với verdict và lý do | — | — | — |
| Sửa ca INVALID/INCOMPLETE | — | — | — |
| Tự bổ sung ≥5 ca/API và nêu lý do AI bỏ sót | — | — | — |
| Thực thi và ghi lại đối chiếu mong đợi/thực tế | — | — | — |
| Lỗi đã xác minh và bằng chứng | — | — | — |

[Workbook ca kiểm thử](../test-cases/hw06-test-cases.xlsx) là bảng truy vết chi tiết. Ghi ID ca, nguồn yêu cầu, verdict audit, bản chỉnh sửa và kết quả thực thi theo cùng ID.

## 4. Thực thi và kết quả

| Lượt chạy | Host | Commit collection | Báo cáo Newman HTML | Ảnh Postman Console |
| --- | --- | --- | --- | --- |
| — | — | — | — | — |

### Tính năng Postman đã sử dụng

| Tính năng | Cách áp dụng | Bằng chứng |
| --- | --- | --- |
| — | — | — |

### Tổng hợp và báo cáo lỗi

- [Tổng hợp theo API](../README.md#tổng-hợp-kiểm-thử)
- [Báo cáo lỗi](bug-report.md)
- [Báo cáo CI/CD](ci-cd.md)

## 5. Thiết kế trình sinh ca kiểm thử bằng AI

[Thiết kế, sơ đồ tự vẽ và giả mã](../agent-skill/design.md).

## Phụ lục

- A · [AI Audit Report](ai-audit.md) · [Nhật ký sinh ca với AI](ai-interactions.md)
- B · [AI Critique](ai-critique.md)
- C · [Git commit log](git-commit-log.txt)
