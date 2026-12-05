# HW06 · Báo cáo kiểm thử API EShop

| Thông tin | Giá trị |
| --- | --- |
| Sinh viên | Lê Quốc Huy |
| MSSV | 23120272 |
| Lớp | 23-31 |
| Repo bài làm công khai | https://github.com/QuocHuy615/HW06 |
| Phiên bản SUT (commit) | `85af3ba875c88283615e22cb108f13e2fccaf0e9` |
| Ngày báo cáo | 05/12/2026 |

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
| Host, cổng và phiên bản runtime | localhost:3000. Phiên bản runtime của lượt gốc chưa được ghi trong báo cáo JSON. |
| Phiên bản Postman/Newman | Newman 6.2.3 có trên máy khi đối soát. Phiên bản Postman chưa ghi nhận. |
| Nguồn và cách khởi tạo dữ liệu thử nghiệm | Folder Setup & Fixtures và request chuẩn bị trong từng nhóm FR. |
| Biến dùng để liên kết JWT và mã đơn | Biến collection liên kết bước đăng nhập, checkout và xác minh đơn. |
| Bằng chứng header `X-Student-Id` | [Ảnh Postman Console](../evidence/postman/01-student-id-console.png) ghi log pre-request, header gửi đi và HTTP 200 ở request SETUP-08. [JSON Newman](../evidence/newman/run-01/student-id-header.jpg) xác nhận header đúng ở 183/183 request. |

## 3. Quy trình cho từng API

| Bước | FR-02 · Login | FR-08 · Checkout | FR-18 · Order status |
| --- | --- | --- | --- |
| Sinh ca với AI từng bước (mục tiêu ≥35/API) | [35 ca](../test-cases/generated/fr-02.tsv) | [35 ca](../test-cases/generated/fr-08.tsv) | [35 ca](../test-cases/generated/fr-18.tsv) |
| Audit từng ca với verdict và lý do | `9bb7617` | `c0699e9` | `4282948` |
| Sửa ca INVALID/INCOMPLETE | Xem workbook | Xem workbook | Xem workbook |
| Tự bổ sung ≥5 ca/API và nêu lý do AI bỏ sót | 6 ca · `5d59ae2` | 6 ca · `6cd2d67` | 6 ca · `4980489` |
| Thực thi và ghi lại đối chiếu mong đợi/thực tế | 37/41 đạt | 28/41 đạt | 37/41 đạt |
| Lỗi đã xác minh và bằng chứng | BUG-01 đến BUG-03 | BUG-04, BUG-05 | BUG-08, BUG-09 |

[Workbook ca kiểm thử](../test-cases/hw06-test-cases.xlsx) là bảng truy vết chi tiết. Ghi ID ca, nguồn yêu cầu, verdict audit, bản chỉnh sửa và kết quả thực thi theo cùng ID.

## 4. Thực thi và kết quả

| Lượt chạy | Host | Commit collection | Báo cáo Newman HTML | Ảnh Postman Console |
| --- | --- | --- | --- | --- |
| run-01 · 21:15:11 UTC+7 | `http://localhost:3000` | `5de57fc` | [Bản HTML đã lọc dữ liệu nhạy cảm](../evidence/newman/run-01/case-results.html) · [Ảnh hostname](../evidence/newman/run-01/02-newman-host.jpg) · [Ảnh tổng kết Newman](../evidence/newman/run-01/03-newman-summary.jpg) | [Ảnh Postman Console, lượt kiểm tra riêng](../evidence/postman/01-student-id-console.png) |

Newman ghi nhận **183 request**, **222 assertion** và **32 assertion lỗi**. Gộp request xác minh theo ID ca cho kết quả **123 ca**, gồm **102 đạt**, **21 không đạt** và **0 bị chặn**. Các request chuẩn bị riêng được tính vào tổng request.

### Tính năng Postman đã sử dụng

| Tính năng | Cách áp dụng | Bằng chứng |
| --- | --- | --- |
| Collection và folder | Nhóm setup và ba nhóm FR | [Collection](../postman/hw06.postman_collection.json) |
| Biến và environment | Tham số hóa hostname, MSSV và dữ liệu liên kết các bước | [Environment mẫu](../postman/eshop.example.postman_environment.json) |
| Pre-request và test scripts | Gắn header, kiểm tra HTTP và hậu điều kiện | [Bản trích xuất Newman](../evidence/newman/run-01/case-results.html) |

### Tổng hợp và báo cáo lỗi

- [Tổng hợp theo API](../README.md#tổng-hợp-kiểm-thử)
- [Báo cáo lỗi](bug-report.md)
- [Báo cáo CI/CD](ci-cd.md)

## 5. Thiết kế trình sinh ca kiểm thử bằng AI

- [Thiết kế, sơ đồ tự vẽ và giả mã](../agent-skill/design.md)
- [Agent Skill tái sử dụng](../.agents/skills/eshop-api-case-generator/SKILL.md)
- Video demo (YouTube): https://youtu.be/uoYY1FtDYps [Agent Skill](../.agents/skills/eshop-api-case-generator/SKILL.md) nhận đặc tả FR và hợp đồng API, rồi sinh ca nháp và báo cáo độ phủ. [Kịch bản video demo FR-08](../agent-skill/video-script.md).

## Phụ lục

- A · [AI Audit Report](ai-audit.md)
- B · [AI Critique](ai-critique.md)
- C · [Git commit log](git-commit-log.txt)
