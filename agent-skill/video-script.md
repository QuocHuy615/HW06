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
| 0:55–1:30 | Gửi **Prompt 1**. Trong câu trả lời ngay bên dưới prompt, đưa chuột tới dòng `total_amount` và câu hỏi cần chốt. | “Prompt 1 giúp mình kiểm tra AI đã hiểu đặc tả thế nào. FR-08 yêu cầu tính tổng từ giỏ. Mình vẫn cần chốt cách API xử lý khi request có trường total_amount.” |
| 1:30–2:40 | Gửi **Prompt 2** trong cùng chat. Sau khi Codex hoàn tất, mở `cases.tsv` trước, rồi mở `coverage.md` ở đoạn giải thích ca OPEN. | “Prompt 2 dùng bảng vừa phân tích để sinh ca. Tất cả ca nằm trong một bảng TSV. Báo cáo độ phủ cho biết những nhóm ca đã có và những kỳ vọng còn cần mình rà soát.” |
| 2:40–3:35 | Mở một ca READY về xóa giỏ và một ca OPEN về `total_amount`. Đối chiếu mã GAP trong `coverage.md`. | “Ca xóa giỏ có kỳ vọng trực tiếp từ FR-08. Với ca tổng tiền, mục OPEN giữ lại phần chưa rõ để mình quyết định khi rà soát: API sẽ từ chối khóa, hay tiếp nhận request rồi bỏ qua giá trị.” |
| 3:35–4:15 | Hiện kết quả validator hoặc chạy lệnh bên dưới. Đọc số ca và số OPEN đang hiển thị. | “Validator kiểm tra số dòng, định dạng, ID, trùng lặp và các kỹ thuật xuất hiện. Tiếp theo mình đối chiếu kết quả mong đợi với đặc tả trước khi dùng các ca này trong Postman.” |

Có thể cắt thời gian chờ của Codex. Giữ cảnh nhập prompt, mở đầu ra và hiển thị kết quả validator của chính lần quay.

## Prompt 1 · Đọc và truy vết đặc tả

**Dùng để làm gì?** Kiểm tra Codex đã hiểu yêu cầu nào và dựa vào mục nào của tài liệu trước khi sinh ca. Bảng xuất hiện ngay trong câu trả lời bên dưới prompt, với tham số hoặc quy tắc, nguồn tham chiếu và chỗ còn thiếu.

**Khi quay**, đưa chuột tới dòng `total_amount`. Giải thích FR-08 đã yêu cầu backend tính tổng từ giỏ. Câu hỏi còn mở là API sẽ từ chối request có trường này hay chấp nhận request và bỏ qua giá trị client gửi. Prompt 1 dừng ở bước phân tích đặc tả.

```text
Dùng $eshop-api-case-generator cho FR-08, POST /api/checkout.
Repo SUT ở D:/Testing/eshop-sut. Đọc FR-08 và các yêu cầu liên quan trong README.md,
cùng mục 4.3 của api_specification.md. Trước hết hãy lập bảng truy vết tham số,
quy tắc nghiệp vụ, xác thực, schema và hậu điều kiện. Gắn ID cho các khoảng trống
đặc tả. Tôi muốn xem bảng này trước khi sinh ca. Chỉ trả bảng trong chat.
```

Nếu chat chưa hiển thị skill khi gõ `$`, thay dòng đầu bằng yêu cầu dùng tệp [SKILL.md](../.agents/skills/eshop-api-case-generator/SKILL.md) theo đường dẫn đầy đủ trong repo. [Ví dụ dùng skill cục bộ trong repository](https://developers.openai.com/blog/skills-agents-sdk)

## Prompt 2 · Sinh ca và kiểm tra đầu ra

**Dùng để làm gì?** Chuyển bảng phân tích từ Prompt 1 thành 35 ca nháp và kiểm tra cấu trúc của tệp đầu ra. `cases.tsv` chứa toàn bộ ca. `coverage.md` ghi kỹ thuật đã dùng và giải thích các câu hỏi còn mở theo mã `GAP`.

**Khi quay**, chỉ một dòng `READY` về xóa giỏ và một dòng `OPEN` về `total_amount` trong `cases.tsv`. Sau đó mở đúng mã `GAP` của dòng `OPEN` trong `coverage.md` để người xem thấy bạn cần xác nhận điều gì trước khi viết assertion.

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


## Lời thoại sau khi Codex trả kết quả

### 1. Sau Prompt 1 · Giữ màn hình ở bảng trong chat

Đưa chuột qua cột nguồn tham chiếu, rồi dừng ở dòng `total_amount`.

> “Bảng này cho mình thấy từng kỳ vọng lấy từ đâu. Ở dòng tổng tiền, FR-08 yêu cầu backend tự tính từ giỏ, nhưng ví dụ request vẫn có trường total_amount. Mình cần xác nhận API từ chối request có trường đó hay nhận request rồi bỏ qua giá trị. Mình sẽ yêu cầu skill ghi lại câu hỏi này khi sinh ca.”

### 2. Sau Prompt 2 · Chỉ hai file Codex vừa tạo

Giữ màn hình ở phản hồi cuối của Codex, rồi mở thư mục `agent-skill/demo/fr-08/` trong trình soạn thảo.

> “Codex đã dùng bảng vừa phân tích để sinh ca cho checkout. Thư mục demo có hai file. Mình mở cases.tsv trước để xem các ca, rồi dùng coverage.md để tra những điểm còn cần rà soát.”

### 3. Khi mở `cases.tsv` · Chỉ hai ca cụ thể

Chỉ hàng tiêu đề để người xem thấy ID ca, tham chiếu, dữ liệu và kết quả mong đợi. Sau đó đưa chuột lần lượt tới một dòng `READY` và một dòng `OPEN`. Nếu tệp khó đọc ngang, cuộn tới cột **Kết quả mong đợi** và đọc ID ca trước khi cuộn.

> “Đây là một bảng chứa toàn bộ ca nháp. Ca xóa giỏ được đánh dấu READY vì FR-08 nói rõ giỏ phải rỗng sau checkout thành công. Ca liên quan đến total_amount mang nhãn OPEN vì cách xử lý trường đó còn chưa rõ. Mã GAP ở đầu kết quả mong đợi dẫn mình đến chỗ giải thích trong file tiếp theo.”

### 4. Khi mở `coverage.md` · Tra đúng mã GAP vừa thấy

Tìm mã `GAP` của ca `OPEN` ở cảnh trước. Chỉ câu hỏi cần chốt và ID ca liên kết với nó.

> “Mình tra mã GAP của ca vừa xem. Ở đây có nguồn yêu cầu, câu hỏi cần xác nhận và ID các ca bị ảnh hưởng. Khi chốt được hành vi của API, mình sẽ cập nhật kỳ vọng cho các ca đó rồi mới viết assertion.”

### 5. Kết video · Hiện kết quả validator

Đưa terminal lên màn hình và đọc số ca, số `OPEN` thực tế. Thay phần trong ngoặc vuông bằng số hiện trên terminal.

> “Lần demo này sinh được [số ca] ca nháp, trong đó [số OPEN] ca cần rà soát. Validator kiểm tra cấu trúc của bảng và các nhóm kỹ thuật trong tệp. Sau đó mình vẫn đối chiếu kỳ vọng nghiệp vụ với đặc tả trước khi đưa ca vào bộ kiểm thử.”

Dùng đúng ID, mã GAP và số ca trong lần bạn quay. Nếu ca `total_amount` có mã khác ví dụ trong kịch bản, giữ mã Codex vừa sinh.

## Sau khi quay

Xem lại đoạn thể hiện hai tài liệu đầu vào, prompt, đầu ra thật và lời giải thích của bạn. Khi video lên YouTube, thêm URL vào mục **Minh họa trên một API** trong [design.md](design.md). Nếu phần mô tả dùng số liệu, lấy số từ lần quay.
