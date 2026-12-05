# Thiết kế trình sinh ca kiểm thử API bằng AI

- **Agent Skill:** [eshop-api-case-generator](../.agents/skills/eshop-api-case-generator/SKILL.md)
- **Video demo (YouTube):** https://youtu.be/uoYY1FtDYps
- **Kịch bản quay demo:** [video-script.md](video-script.md)

## Đầu vào, đầu ra và quyết định thiết kế

- Đầu vào gồm đặc tả FR, hợp đồng API, phạm vi endpoint và các kỹ thuật cần áp dụng theo đề.
- Đầu ra gồm bảng ca nháp với ID, tham chiếu yêu cầu, kỹ thuật, điều kiện trước, dữ liệu, các bước và kỳ vọng. Mỗi kỳ vọng chưa có đủ căn cứ được gắn cờ để rà soát.
- Bộ sinh dùng quy tắc đã chốt để chọn các lớp tương đương, biên và cạnh chuyển trạng thái. AI hỗ trợ diễn đạt ca, gợi ý dữ liệu giả và phát hiện phần thiếu căn cứ. Sinh viên quyết định ca nào được đưa vào thực thi.

## Sơ đồ

```mermaid
%%{init: {"theme":"base","themeVariables":{"fontFamily":"Arial","fontSize":"14px","lineColor":"#64748b"},"flowchart":{"curve":"basis","nodeSpacing":35,"rankSpacing":40}}}%%
flowchart TD
    START(["BẮT ĐẦU"]):::terminal
    INPUT[/"Yêu cầu · Hợp đồng · Endpoint"/]:::io

    START --> INPUT

    subgraph P1["01 — PHÂN TÍCH YÊU CẦU"]
        direction TB
        A("Lập bảng truy vết")
        B("Xác định quy tắc thiếu<br/>hoặc mâu thuẫn")
        C("Khởi tạo bộ ca kiểm thử")
        A --> B --> C
    end

    INPUT --> A

    subgraph P2["02 — SINH CA KIỂM THỬ"]
        direction TB
        D{"Còn tham số?"}
        E("Phân chia lớp tương đương")
        F("Sinh ca đại diện")
        G("Sinh ca tại và quanh biên")
        H{"Có ma trận<br/>trạng thái?"}
        I("Sinh ca chuyển trạng thái")
        J("Sinh ca hợp đồng,<br/>xác thực và vai trò")
        K("Sinh ca schema<br/>và hậu điều kiện")

        D -->|Có| E --> F --> G
        G --> D
        D -->|Không| H
        H -->|Có| I --> J
        H -->|Không| J
        J --> K
    end

    C --> D

    subgraph P3["03 — CHUẨN HÓA VÀ RÀ SOÁT"]
        direction TB
        L("Loại ca trùng<br/>và bảo toàn truy vết")
        M{"Còn ca kiểm thử?"}
        N("Gán ID và nguồn")
        O{"Kỳ vọng phụ thuộc<br/>khoảng trống?"}
        P("Đánh dấu cần rà soát"):::warning

        L --> M
        M -->|Có| N --> O
        O -->|Có| P --> M
        O -->|Không| M
    end

    K --> L

    subgraph P4["04 — KẾT QUẢ ĐẦU RA"]
        direction TB
        Q["Bộ ca kiểm thử"]:::result
        R["Báo cáo độ phủ"]:::result
        S["Danh sách khoảng trống"]:::result
    end

    M -->|Không| Q & R & S
    Q & R & S --> END(["KẾT THÚC"]):::terminal

    classDef terminal fill:#1e293b,stroke:#1e293b,color:#ffffff,stroke-width:2px;
    classDef io fill:#dbeafe,stroke:#60a5fa,color:#1e3a8a;
    classDef analysis fill:#ffffff,stroke:#60a5fa,color:#1e3a8a,stroke-width:1.5px;
    classDef generate fill:#ffffff,stroke:#a78bfa,color:#4c1d95,stroke-width:1.5px;
    classDef review fill:#ffffff,stroke:#f59e0b,color:#78350f,stroke-width:1.5px;
    classDef decision fill:#fef3c7,stroke:#d97706,color:#78350f,stroke-width:1.5px;
    classDef warning fill:#ffe4e6,stroke:#fb7185,color:#9f1239;
    classDef result fill:#dcfce7,stroke:#4ade80,color:#14532d;

    class A,B,C analysis;
    class E,F,G,I,J,K generate;
    class L,N review;
    class D,H,M,O decision;

    style P1 fill:#eff6ff,stroke:#93c5fd,color:#1e40af,stroke-width:1.5px
    style P2 fill:#f5f3ff,stroke:#c4b5fd,color:#5b21b6,stroke-width:1.5px
    style P3 fill:#fffbeb,stroke:#fcd34d,color:#92400e,stroke-width:1.5px
    style P4 fill:#f0fdf4,stroke:#86efac,color:#166534,stroke-width:1.5px

    linkStyle default stroke:#64748b,stroke-width:1.5px;
```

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

## Minh họa trên một API

Demo dùng **FR-08 · POST /api/checkout**. [Agent Skill](../.agents/skills/eshop-api-case-generator/SKILL.md) sinh bộ ca nháp và báo cáo độ phủ theo đặc tả. [Kịch bản quay video](video-script.md) có prompt cho hai bước, các cảnh quay và lệnh kiểm tra TSV.

<!-- Thêm URL YouTube sau khi quay và đăng video. -->
