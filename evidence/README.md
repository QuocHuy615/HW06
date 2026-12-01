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
