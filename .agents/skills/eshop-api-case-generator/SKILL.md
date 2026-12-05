---
name: eshop-api-case-generator
description: Generate traceable draft API test cases from EShop feature requirements and API contracts for a selected FR or endpoint. Use for HW06 test design, coverage checks, or review of specification gaps before execution.
---

# Sinh ca kiểm thử API EShop

Sinh ca nháp từ đặc tả rồi ghi độ phủ và câu hỏi cần chốt. Đầu vào là đường dẫn repo EShop, FR hoặc endpoint cần kiểm thử và thư mục đầu ra. Nếu người dùng chỉ nêu endpoint, tra FR trong README và nêu căn cứ chọn. Với HW06, dùng mục tiêu 35 ca mỗi API hoặc số ca minh họa mà người dùng chỉ định.

## Quy trình

1. **Lập bảng truy vết.** Đọc phạm vi FR trong `README.md` và mục tương ứng trong `api_specification.md`. Ghi riêng nguồn cho phương thức, đường dẫn, tham số, kiểu dữ liệu, xác thực, trạng thái và hậu điều kiện. Điều khoản thiếu hoặc mâu thuẫn nhận ID `GAP-01`, `GAP-02` theo thứ tự xuất hiện. Mã hiện hành chỉ là nguồn quan sát khi người dùng yêu cầu đối chiếu triển khai.
2. **Sinh ca theo từng nhóm.** Phân hoạch mỗi đầu vào có tác dụng, chọn giá trị tại và quanh biên được quy định, rồi bổ sung chuyển trạng thái khi có ma trận, hợp đồng xác thực và vai trò, schema và hậu điều kiện. Dùng fixture giả và điều kiện trước có thể kiểm soát. Trong nhóm xác thực và vai trò, mô tả yêu cầu phòng thủ, kiểm tra ở lớp hợp đồng hoặc mock khi thích hợp và giữ nguyên phạm vi API đã chọn. Ghi kỹ thuật không áp dụng hoặc chưa đủ đặc tả vào báo cáo độ phủ.
3. **Chốt dữ liệu và kỳ vọng.** Hợp nhất các ca kiểm tra cùng tình huống và cùng kỳ vọng. Gắn ID trong đầu ra cùng tham chiếu nguồn. Ca có kết quả mong đợi đầy đủ dùng `READY:`. Khi kỳ vọng phụ thuộc dữ liệu hoặc quy tắc chưa được chốt, dùng `OPEN[GAP-xx]:` và ghi câu hỏi cụ thể. Phân biệt quy tắc của UI với kiểm thử backend. Mã HTTP, kiểu dữ liệu và ngưỡng chỉ dùng khi có căn cứ hoặc được ghi rõ cần chốt.
4. **Xuất và kiểm tra.** Đọc [định dạng đầu ra](references/output-format.md). Ghi `cases.tsv` và `coverage.md` vào thư mục đầu ra dành riêng cho API. Kiểm tra tệp bằng `scripts/validate_cases.py`, sửa lỗi cấu trúc, rồi đối chiếu thủ công một ca chuẩn, một ca biên nếu áp dụng và một ca mở với nguồn. Chỉ sinh ca và tài liệu từ đặc tả. Audit của sinh viên và bằng chứng thực thi thuộc các bước riêng.

Ví dụ kiểm tra từ thư mục skill:

```powershell
python scripts/validate_cases.py <duong-dan-cases.tsv> --feature FR-08 --min-cases 35 --require partition --require auth --require postcondition
```

Nếu số ca có căn cứ thấp hơn mục tiêu, ghi số thực tế và phần còn thiếu trong báo cáo. Giữ ca nháp riêng với workbook và báo cáo thực thi đang dùng.
