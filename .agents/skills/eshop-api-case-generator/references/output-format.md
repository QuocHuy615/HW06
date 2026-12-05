# Định dạng đầu ra

## cases.tsv

UTF-8, mỗi ca trên một dòng. Dùng tám cột theo đúng thứ tự của workbook HW06.

```text
ID ca	FR	Nguồn	Tham chiếu / kỹ thuật	Tên ca	Điều kiện trước	Dữ liệu / bước thực hiện	Kết quả mong đợi
```

| Cột | Quy ước |
| --- | --- |
| ID ca | ID duy nhất theo bộ sinh, ví dụ `DEMO-CHK-001`. |
| FR | Mã tính năng đang kiểm thử, ví dụ `FR-08`. |
| Nguồn | `AI`. |
| Tham chiếu / kỹ thuật | Ít nhất một nguồn với mục cụ thể. Kỹ thuật chính nằm sau dấu ` · ` cuối. Giá trị gồm `partition`, `boundary`, `state`, `auth`, `schema`, `postcondition`. |
| Tên ca | Nhận diện mục tiêu của ca. |
| Điều kiện trước | Mô tả tài khoản giả, giỏ, trạng thái, mốc thời gian hoặc bối cảnh cần thiết. |
| Dữ liệu / bước thực hiện | Dữ liệu tổng hợp và các bước kiểm tra có thể diễn giải độc lập. |
| Kết quả mong đợi | `READY: ...` nếu có thể xác định kỳ vọng từ nguồn. `OPEN[GAP-01]: ...` nếu còn quy tắc cần chốt. |

Một dòng minh họa cho hợp đồng mẫu, không tính vào số ca của HW06:

```text
DEMO-CHK-001	FR-08	AI	FR-08 và API §4.3 · postcondition	Xóa giỏ sau checkout thành công	Tài khoản thử nghiệm đã đăng nhập, giỏ có một dòng hợp lệ.	Đặt hàng với địa chỉ thử nghiệm, sau đó quan sát giỏ của chính tài khoản.	READY: Giỏ rỗng sau khi checkout thành công.
```

## coverage.md

- **Cơ sở kiểm thử** ghi FR, method, endpoint, phiên bản SUT nếu có và liên kết hoặc tên tệp cùng mục tham chiếu.
- **Bảng truy vết** nối từng tham số hoặc quy tắc với kỹ thuật và ID ca. Ghi những biên, trạng thái và trường schema đã xác định.
- **Khoảng trống đặc tả** liệt kê từng `GAP-xx`, nguồn liên quan, câu hỏi chưa chốt và ID ca tương ứng. Ghi lý do khi một kỹ thuật không áp dụng.
- **Kết quả kiểm tra tệp** ghi số ca thực tế theo kỹ thuật và số ca OPEN, đối chiếu với kết quả validator. Đây là độ phủ của ca nháp ở cấp thiết kế.

Validator kiểm tra cấu trúc, phạm vi FR, định dạng ID, sự trùng lặp điều kiện/dữ liệu/kỳ vọng và các kỹ thuật yêu cầu. Kết luận nghiệp vụ dựa trên việc đối chiếu đặc tả.
