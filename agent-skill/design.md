# Thiết kế trình sinh ca kiểm thử API bằng AI

## Đầu vào, đầu ra và quyết định thiết kế

- Đầu vào gồm đặc tả FR, hợp đồng API, phạm vi endpoint và các kỹ thuật cần áp dụng theo đề.
- Đầu ra gồm bảng ca nháp với ID, tham chiếu yêu cầu, kỹ thuật, điều kiện trước, dữ liệu, các bước và kỳ vọng. Mỗi kỳ vọng chưa có đủ căn cứ được gắn cờ để rà soát.
- Bộ sinh dùng quy tắc đã chốt để chọn các lớp tương đương, biên và cạnh chuyển trạng thái. AI hỗ trợ diễn đạt ca, gợi ý dữ liệu giả và phát hiện phần thiếu căn cứ. Sinh viên quyết định ca nào được đưa vào thực thi.

## Sơ đồ do sinh viên tự thiết kế

<!-- Chèn liên kết PNG hoặc Mermaid do sinh viên tự vẽ theo §7 và §11. -->

## Giả mã

```text
SINH_CA(yeu_cau, hop_dong, endpoint_da_chon):
    quy_tac = LAP_BANG_TRUY_VET(yeu_cau, hop_dong, endpoint_da_chon)
    khoang_trong = TIM_QUY_TAC_THIEU_HOAC_MAU_THUAN(quy_tac)
    bo_ca = []

    CHO MOI tham_so TRONG quy_tac:
        lop = CHIA_LOP_TUONG_DUONG(tham_so)
        bo_ca += SINH_CA_DAI_DIEN(lop)
        bo_ca += SINH_CA_TAI_VA_QUANH_BIEN_DA_QUY_DINH(tham_so)

    NEU quy_tac CO ma_tran_trang_thai:
        bo_ca += SINH_CA_CHUYEN_TRANG_THAI(quy_tac.ma_tran_trang_thai)

    bo_ca += SINH_CA_HOP_DONG_XAC_THUC_VA_VAI_TRO(quy_tac)
    bo_ca += SINH_CA_SCHEMA_VA_HAU_DIEU_KIEN(quy_tac)
    bo_ca = LOAI_CA_TRUNG_VA_GIU_TRUY_VET(bo_ca)

    CHO MOI ca TRONG bo_ca:
        GAN_ID_VA_NGUON(ca)
        NEU ky_vong_phu_thuoc(ca, khoang_trong):
            DANH_DAU_CAN_RAO_SOAT(ca)

    TRA_VE bo_ca, BAO_CAO_DO_PHU(bo_ca, quy_tac), khoang_trong
```

Ví dụ với FR-08, bộ sinh đọc quy tắc tính tổng từ giỏ và so với request mẫu có `total_amount`. Ca nháp cần nêu điều kiện tổng đơn tính từ giỏ. Chính sách bỏ qua hoặc từ chối trường do client gửi được đưa vào danh sách cần chốt.
