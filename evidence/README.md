# Bằng chứng thực thi

| Đường dẫn | Nội dung lưu sau khi chạy |
| --- | --- |
| `newman/<run-id>/` | Báo cáo Newman HTML, URL đích, thời điểm chạy và commit |
| `postman/` | Ảnh Postman Console có giá trị `X-Student-Id` |
| `ci/` | Ảnh và báo cáo gắn với hai lượt CI/CD mẫu |
| `issues/` | Ảnh bằng chứng và ảnh GitHub Issues của từng lỗi đã xác minh |

Dùng cùng ID ca/lỗi giữa workbook, Newman, Markdown và GitHub Issues. Kiểm tra host trong báo cáo Newman khớp môi trường đã chạy. Khi chụp ảnh console, chỉ để lộ header sinh viên và thông tin cần cho xác minh.

## Newman run-01

[Bản HTML theo ID ca](newman/run-01/case-results.html) và [CSV đối soát](newman/run-01/case-results.csv) được trích từ JSON của lượt chạy thật. HTML và JSON gốc được giữ cục bộ vì báo cáo chứa dữ liệu xác thực. Commit thực thi ban đầu vẫn có các tệp gốc trong lịch sử Git.

## Ảnh đã chụp

| Ảnh | Nội dung và nguồn |
| --- | --- |
| [Hostname của run-01](newman/run-01/02-newman-host.jpg) | Request SETUP-08 tới localhost:3000, HTTP 200. Chụp vùng request trong báo cáo HTML Newman gốc sau khi lọc dữ liệu xác thực. |
| [Bảng tổng kết run-01](newman/run-01/03-newman-summary.jpg) | Dashboard HTML của cùng lượt chạy với 183 request, 222 assertion và 32 assertion lỗi. |
| [Tổng hợp Newman run-01](newman/run-01/summary.jpg) | 123 ca, 102 đạt, 21 không đạt. Chụp bản HTML trích từ JSON gốc. |
| [Postman Console](postman/01-student-id-console.png) | Ảnh gốc do sinh viên chụp. Có log pre-request, header gửi đi và HTTP 200 tại localhost:3000. |
| [Header X-Student-Id trong Newman](newman/run-01/student-id-header.jpg) | Xác minh theo từng phương thức HTTP trên 183 request từ Newman. |
| [Bảy lỗi đã ghi nhận](issues/newman-findings.jpg) | Mã HTTP và assertion lỗi của các ca đại diện, trích từ JSON Newman. |
| [Smoke cục bộ đạt](ci/local-pass/dashboard.jpg) | Dashboard htmlextra của lượt 11/11 assertion đạt. |
| [Smoke cục bộ không đạt](ci/local-fail/dashboard.jpg) | Dashboard htmlextra có một assertion lỗi. |
| [Chi tiết assertion lỗi](ci/local-fail/assertion.jpg) | Assertion minh họa pipeline kiểm tra HTTP ở bước FR-18. |

Ảnh CI ở đây ghi lại các lượt Newman cục bộ. Repo GitHub chưa có lượt Actions hoặc Issues để chụp.
