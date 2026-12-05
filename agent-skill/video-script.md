# Kịch bản quay demo Agent Skill · HW06

**Thời lượng mục tiêu** 4–5 phút. Demo một API, **FR-08 · `POST /api/checkout`**.

## Chuẩn bị

- Mở một chat Codex mới với thư mục làm việc `D:/Testing/HW06`. Giữ [Agent Skill](../.agents/skills/eshop-api-case-generator/SKILL.md), [sơ đồ và giả mã](design.md) và đặc tả EShop mở ở các tab riêng.
- Chọn quay cửa sổ Codex và trình soạn thảo. Dùng thư mục đầu ra mới `agent-skill/demo/fr-08/` để giữ kết quả của lần quay. Nếu đã chạy thử, đổi thư mục cho lần chính thức.
- Chuẩn bị sẵn hai prompt bên dưới để dán khi quay. Video minh họa sinh ca từ tài liệu. Có thể quay với backend đang tắt.

## Nội dung quay và lời thoại gợi ý

| Thời gian | Màn hình và thao tác | Lời thoại gợi ý |
| --- | --- | --- |
| 0:00–0:25 | Mở `design.md` ở phần sơ đồ Mermaid. Giới thiệu tên skill và API. | “Mình minh họa Agent Skill sinh ca kiểm thử cho API checkout của EShop. Skill đọc đặc tả, sinh ca nháp theo kỹ thuật kiểm thử, rồi ghi độ phủ và những chỗ cần rà soát.” |
| 0:25–0:55 | Mở FR-08 trong README của EShop và §4.3 trong tài liệu API. Chỉ đúng hai dòng liên quan đến `total_amount`. | “FR-08 yêu cầu backend tự tính tổng từ giỏ, trong khi ví dụ request ở §4.3 có trường total_amount. Đây là điểm mình muốn skill nhận diện trước khi chọn assertion.” |
| 0:55–1:30 | Nhập **Prompt 1**. Khi có phản hồi, chỉ bảng truy vết và câu hỏi về cách xử lý `total_amount`. | “Mình tách riêng bước đọc hợp đồng. Kết quả này cho biết mỗi quy tắc đến từ đâu và điều gì còn cần xác nhận.” |
| 1:30–2:40 | Nhập **Prompt 2**. Quay lúc Codex bắt đầu sinh ca từ yêu cầu đã chốt. Sau khi chạy xong, mở `cases.tsv` và `coverage.md`. | “Bây giờ mình yêu cầu skill sinh ca cho một API. Kết quả được ghi vào thư mục demo để giữ nguyên dữ liệu báo cáo của lượt Newman trước đó.” |
| 2:40–3:35 | Mở một ca READY về xóa giỏ và một ca OPEN về `total_amount`. Đối chiếu mã GAP trong `coverage.md`. | “Ca xóa giỏ có kỳ vọng trực tiếp từ FR-08. Với ca tổng tiền, mục OPEN giữ lại phần chưa rõ để mình quyết định khi rà soát: API sẽ từ chối khóa, hay tiếp nhận request rồi bỏ qua giá trị.” |
| 3:35–4:15 | Hiện kết quả validator hoặc chạy lệnh bên dưới. Đọc số ca và số OPEN đang hiển thị. | “Validator kiểm tra số dòng, định dạng, ID, trùng lặp và các kỹ thuật xuất hiện. Tiếp theo mình đối chiếu kết quả mong đợi với đặc tả trước khi dùng các ca này trong Postman.” |

Có thể cắt thời gian chờ của Codex. Giữ cảnh nhập prompt, mở đầu ra và hiển thị kết quả validator của chính lần quay.

## Prompt 1 · Đọc và truy vết đặc tả

```text
Dùng $eshop-api-case-generator cho FR-08, POST /api/checkout.
Repo SUT ở D:/Testing/eshop-sut. Đọc FR-08 và các yêu cầu liên quan trong README.md,
cùng mục 4.3 của api_specification.md. Trước hết hãy lập bảng truy vết tham số,
quy tắc nghiệp vụ, xác thực, schema và hậu điều kiện. Gắn ID cho các khoảng trống
đặc tả. Tôi muốn xem bảng này trước khi sinh ca. Chỉ trả bảng trong chat.
```

Nếu chat chưa hiển thị skill khi gõ `$`, thay dòng đầu bằng yêu cầu dùng tệp [SKILL.md](../.agents/skills/eshop-api-case-generator/SKILL.md) theo đường dẫn đầy đủ trong repo. [Ví dụ dùng skill cục bộ trong repository](https://developers.openai.com/blog/skills-agents-sdk)

## Prompt 2 · Sinh ca và kiểm tra đầu ra

```text
Dùng $eshop-api-case-generator tiếp tục với bảng truy vết FR-08 vừa lập.
Sinh 35 ca nháp cho POST /api/checkout dựa trên đặc tả. Nêu căn cứ của mỗi ca,
gắn OPEN cho ca có kỳ vọng chưa chốt và liên kết ID ca với GAP trong báo cáo độ phủ.
Xuất cases.tsv và coverage.md vào D:/Testing/HW06/agent-skill/demo/fr-08/.
Chạy script validate_cases.py với mục tiêu 35 ca, rồi báo các nhóm kỹ thuật
và số ca OPEN thực tế. Chỉ đọc tài liệu và ghi thư mục demo.
```

Từ thư mục `D:/Testing/HW06`, mở terminal và chạy lại validator nếu cần hiện số liệu rõ hơn:

```powershell
python -X utf8 .agents/skills/eshop-api-case-generator/scripts/validate_cases.py agent-skill/demo/fr-08/cases.tsv --feature FR-08 --min-cases 35 --require partition --require auth --require postcondition
```

## Sau khi quay

Xem lại đoạn thể hiện hai tài liệu đầu vào, prompt, đầu ra thật và lời giải thích của bạn. Khi video lên YouTube, thêm URL vào mục **Minh họa trên một API** trong [design.md](design.md). Nếu phần mô tả dùng số liệu, lấy số từ lần quay.
