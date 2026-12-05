# Báo cáo CI/CD · HW06

## Cấu hình pipeline

| Hạng mục | Cấu hình |
| --- | --- |
| Workflow | [EShop API smoke](../.github/workflows/api-smoke.yml) |
| Sự kiện kích hoạt | Push khi workflow, collection smoke hoặc script fixture thay đổi. Có thể kích hoạt thủ công. |
| Runner | Ubuntu, Node.js 22, Newman 6.2.3 và htmlextra 1.23.1. |
| Backend | Checkout EShop commit `85af3ba875c88283615e22cb108f13e2fccaf0e9` vào thư mục riêng, cài theo lockfile rồi chạy trên loopback. |
| Dữ liệu | [Script fixture](../scripts/prepare-ci-env.py) tạo hai danh tính ngẫu nhiên trong SQLite của bản chạy riêng và ghi environment tạm. |
| Phạm vi | [Collection smoke](../postman/hw06-smoke.postman_collection.json) có 6 request và 11 assertion, kiểm tra luồng đăng nhập, đặt đơn, admin xác nhận và đối chiếu trạng thái. |
| Bằng chứng | Newman sinh HTML đã ẩn header và body. Workflow giữ mã thoát của Newman và tải HTML lên cả lượt đạt và lượt lỗi. |

## Hai mẫu đã chạy cục bộ

| Kịch bản | Commit | Kết quả Newman | Báo cáo |
| --- | --- | --- | --- |
| Smoke đạt toàn bộ | `56fcb12` | 11/11 assertion đạt, exit 0 | [HTML lượt đạt](../evidence/ci/local-pass/newman.html) · [Ảnh](../evidence/ci/local-pass/dashboard.jpg) |
| Smoke có đúng một assertion không đạt | `a8f3219` · `feature/ci-one-failure` | 10/11 đạt, exit 1. Assertion HTTP của bước FR-18 được đổi từ 200 sang 201 để minh họa pipeline bắt lỗi. | [HTML lượt không đạt](../evidence/ci/local-fail/newman.html) · [Ảnh](../evidence/ci/local-fail/dashboard.jpg) · [Assertion lỗi](../evidence/ci/local-fail/assertion.jpg) |

Các số liệu trên do Newman chạy với backend EShop thật trong checkout riêng trên máy cục bộ. Bộ 123 ca đầy đủ có 21 ca không đạt trong [run-01](../evidence/newman/run-01/case-results.html). Hai mẫu smoke chỉ chứng minh luồng chính và cách Newman truyền trạng thái thành công/thất bại.

## Lượt chạy trên GitHub Actions

| Kịch bản | Nhánh / Commit | Kết quả | Liên kết GitHub Actions |
| --- | --- | --- | --- |
| Smoke đạt toàn bộ | `main` (`0bc000e`) | `success` (11/11 đạt) | https://github.com/QuocHuy615/HW06/actions/runs/47475517539 |
| Smoke có đúng một assertion không đạt | `feature/ci-one-failure` (`327eb59`) | `failure` (10/11 đạt, 1 lỗi assertion) | https://github.com/QuocHuy615/HW06/actions/runs/47475522573 |

[Tài liệu workflow GitHub Actions](https://docs.github.com/en/actions/reference/workflows-and-actions/workflow-syntax) · [Cấu hình reporter htmlextra](https://github.com/DannyDainton/newman-reporter-htmlextra)
