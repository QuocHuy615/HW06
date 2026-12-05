# Kịch bản quay demo Agent Skill · HW06

**Thời lượng mục tiêu** 4–5 phút. Demo một API, **FR-08 · `POST /api/checkout`**.

## Chuẩn bị

- Mở một chat Codex mới với thư mục làm việc `D:/Testing/HW06`. Giữ [Agent Skill](../.agents/skills/eshop-api-case-generator/SKILL.md), [sơ đồ và giả mã](design.md) và đặc tả EShop mở ở các tab riêng.
- Chọn quay cửa sổ Codex và trình soạn thảo. Dùng thư mục đầu ra mới `agent-skill/demo/fr-08/` để giữ kết quả của lần quay. Nếu đã chạy thử, đổi thư mục cho lần chính thức.
- Chuẩn bị sẵn hai prompt bên dưới để dán khi quay. Video minh họa sinh ca từ tài liệu. Có thể quay với backend đang tắt.

## Kịch bản quay và lời thoại

| Thời gian | Màn hình và thao tác | Lời thoại gợi ý |
| --- | --- | --- |
| 0:00–0:25 | Mở `design.md` ở sơ đồ Mermaid. Giới thiệu tên skill và API. | “Mình demo Agent Skill sinh ca kiểm thử cho API checkout của EShop. Skill đọc đặc tả, tạo ca nháp và ghi những điểm cần rà soát.” |
| 0:25–0:55 | Mở FR-08 trong README của EShop và §4.3 trong tài liệu API. Chỉ quy tắc tính tổng và ví dụ request. | “FR-08 yêu cầu backend tính tổng từ giỏ. Ví dụ request ở mục 4.3 vẫn có trường total_amount. Mình sẽ xem skill ghi nhận điểm này ra sao.” |
| 0:55–1:30 | Gửi **Prompt 1**. Khi Codex trả bảng ngay trong chat, đưa chuột qua cột nguồn rồi dừng ở dòng `total_amount`. | “Prompt 1 giúp mình kiểm tra AI đã dựa vào đâu trước khi sinh ca. Ở dòng này, cần chốt API sẽ từ chối request có total_amount hay chấp nhận rồi bỏ qua giá trị đó. Mình sẽ yêu cầu skill giữ lại câu hỏi này trong bộ ca.” |
| 1:30–1:50 | Gửi **Prompt 2** trong cùng chat. Quay lúc Codex bắt đầu sinh ca. | “Prompt 2 dùng bảng vừa phân tích để sinh ca cho checkout, kèm báo cáo độ phủ và các kỳ vọng còn cần xác nhận.” |
| 1:50–2:10 | Sau khi Codex trả kết quả, mở thư mục `agent-skill/demo/fr-08/` để thấy hai file vừa tạo. | “Đây là hai file của lượt demo. Mình mở cases.tsv để xem các ca, rồi dùng coverage.md để tra những điểm cần làm rõ.” |
| 2:10–2:55 | Mở `cases.tsv`. Chỉ hàng tiêu đề, rồi chỉ một ca `READY` về xóa giỏ và một ca `OPEN` về `total_amount`. Ghi nhớ mã `GAP` của ca đó. | “Tất cả ca nằm trong bảng này. Ca xóa giỏ là READY vì FR-08 nêu rõ giỏ phải rỗng sau checkout thành công. Ca tổng tiền là OPEN vì cách xử lý total_amount còn chưa rõ. Mình sẽ tra mã GAP của ca này.” |
| 2:55–3:35 | Mở `coverage.md`. Tìm đúng mã `GAP` vừa thấy, chỉ nguồn tham chiếu, câu hỏi cần chốt và các ID ca liên quan. | “Mã GAP dẫn mình đến câu hỏi cần xác nhận và các ca bị ảnh hưởng. Khi chốt được hành vi của API, mình sẽ cập nhật kỳ vọng rồi viết assertion.” |
| 3:35–4:15 | Hiện kết quả validator. Thay phần trong ngoặc vuông bằng số thực tế trên terminal. | “Lượt demo sinh được [số ca] ca nháp, trong đó [số OPEN] ca cần rà soát. Validator kiểm tra cấu trúc bảng, ID trùng và các nhóm kỹ thuật. Mình sẽ đối chiếu kỳ vọng với đặc tả trước khi đưa ca vào Postman.” |

Có thể cắt thời gian chờ của Codex. Giữ cảnh nhập prompt, mở đầu ra và hiển thị kết quả validator của chính lần quay. Dùng ID ca, mã GAP và số liệu đang hiển thị trong video.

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
