# AI Critique
23120272 - Lê Quốc Huy

*Bản nháp do Codex hỗ trợ. Sinh viên rà soát và hoàn thiện trước khi nộp.*

AI tạo 35 ca nháp cho mỗi FR, nhưng có những kỳ vọng chưa đủ căn cứ để chuyển thẳng thành assertion. Ở FR-08, câu như “từ chối địa chỉ không hợp lệ” có vẻ hợp lý, trong khi tài liệu API chỉ cho một ví dụ JSON và chưa xác định rõ điều kiện bắt buộc. Khi Newman trả mã đơn cho các ca này, phần đối soát giữ kết quả FAIL của assertion và đánh dấu yêu cầu cần làm rõ. Ngược lại, kỳ vọng giỏ phải rỗng sau khi đặt hàng có căn cứ trực tiếp trong FR-08. Hai kết quả cùng có assertion lỗi nhưng mức độ chắc chắn của kết luận khác nhau. Một giới hạn nữa là nếu chỉ đọc số tổng hợp của Newman, rất dễ lấy 183 request làm 183 ca hoặc lấy 32 assertion lỗi làm 32 lỗi phần mềm. Báo cáo theo ID cho thấy 123 ca và 21 ca không đạt, trong đó có nhiều assertion cùng phản ánh một vấn đề. Nguyên nhân là AI có thể điền khoảng trống đặc tả bằng quy ước thông thường và công cụ chạy kiểm thử đếm theo đơn vị khác workbook. Khi phối hợp với AI, cần gắn từng kỳ vọng với điều khoản, tách ca thiếu căn cứ trước lúc chạy và đối chiếu kết quả theo ID ca rồi mới gom các biểu hiện về lỗi gốc.
