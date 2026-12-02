# 🔬 VN-Lab-QC — Hệ Sinh Thái Nguồn Mở Quản Lý Nội Kiểm Chất Lượng Xét Nghiệm Đa Nền Tảng

[![License: MIT](https://img.shields.io/badge/License-MIT-teal.svg)](LICENSE)
[![GitHub Pages](https://img.shields.io/badge/Live%20Demo-GitHub%20Pages-success.svg)](https://npduylab.github.io/vn-lab-qc/)
[![Platform](https://img.shields.io/badge/Platforms-Excel%20%7C%20Web%20%7C%20Python%20%7C%20R%20%7C%20AI%20Agent-004aad.svg)](https://github.com/npduylab/vn-lab-qc)
[![Author](https://img.shields.io/badge/Author-CN.%20Nguy%E1%BB%85n%20Ph%C3%BAc%20Duy%20(NPDuyLab)-0a2540.svg)](https://npduylab.com)

**VN-Lab-QC** là dự án mã nguồn mở 100% miễn phí dành cho cộng đồng **Xét nghiệm Y học Việt Nam**, hỗ trợ các phòng xét nghiệm tự động hóa quản lý **Nội kiểm chất lượng xét nghiệm (Internal Quality Control - IQC)** theo tiêu chuẩn **ISO 15189:2022**, **CLSI C24-Ed4** và **Quyết định 2429/QĐ-BYT**.

Dự án cung cấp bộ công cụ xuyên suốt từ cơ bản đến nâng cao trên **5 nền tảng**: **Excel thuần công thức (`.xlsx`)**, **Web App (HTML5/JS Offline-first PWA)**, **Python**, **R**, và **AI Agent (Troubleshooting & CAPA)**.

---

## 🌟 Tính Năng Cốt Lõi

1. **Biểu đồ Nội kiểm Levey-Jennings Đa mức (Normalized Z-score / SDI):**
   - Trực quan hóa đồng thời Mức 1 (Level 1 - Normal) và Mức 2 (Level 2 - Pathological) trên cùng hệ trục độ lệch chuẩn `±1SD`, `±2SD`, `±3SD`.
   - Tô màu cảnh báo trực tiếp tại các điểm vi phạm quy tắc Westgard.
2. **Bộ Quy tắc Westgard Cổ điển & Đa mức:**
   - Phát hiện tự động các quy tắc đơn mức và đa mức: **`1-2s`** (Cảnh báo), **`1-3s`**, **`2-2s`** (cùng mức & qua 2 mức), **`R-4s`** (cùng mức & qua 2 mức), **`3-1s`**, **`4-1s`**, **`6x`**, **`9x`**, **`10x`**, **`12x`**, **`2of3-2s`**.
3. **Ứng dụng Westgard Sigma Rules (Quản lý theo Six Sigma):**
   - Tự động tính `CV%`, `Bias%` và chỉ số **Six Sigma**:
     $$\text{Sigma }(\sigma) = \frac{\text{TEa}\% - |\text{Bias}\%|}{\text{CV}\%}$$
   - Tự động khuyến nghị quy tắc Westgard phù hợp với mức Sigma (`≥ 6σ`, `5–6σ`, `4–5σ`, `< 4σ`) giúp giảm thiểu báo động giả ($P_{fr}$).
4. **Thiết lập Giá trị Đích (Target Mean / SD) & Loại trừ Ngoại lai Grubbs' Test:**
   - Hỗ trợ thiết lập Mean/SD ban đầu từ 20 ngày chạy độc lập kèm kiểm định thống kê **Grubbs' Test** ($\alpha = 0.05$, $G_{\text{crit}} = 2.709$ với $N = 20$) để loại bỏ điểm ngoại lai trước khi chốt giới hạn kiểm soát.
5. **Trợ lý Phân tích Nguyên nhân Gốc rễ & Hành động Khắc phục (CAPA):**
   - Phân biệt rõ **Sai số Ngẫu nhiên (Random Error)** và **Sai số Hệ thống (Systematic Error)**, gợi ý ngay nguyên nhân kỹ thuật (bọt khí kim hút, lệch chuẩn, thuốc thử bay hơi...) và mẫu sổ theo dõi CAPA chuẩn ISO 15189.

---

## 🗂️ Cấu Trúc Đa Nền Tảng Của Dự Án

```text
vn-lab-qc/
├── excel/                      # [Ưu tiên 1] Bộ công cụ Excel thuần công thức (.xlsx - Không VBA/Macro)
│   ├── VN-Lab-QC-Standard-v1.xlsx
│   └── generate_iqc_excel.py   # Script Python sinh tự động file Excel kèm biểu đồ Levey-Jennings
├── web/                        # [Ưu tiên 1] Ứng dụng Web Single-Page PWA chạy trực tiếp trên trình duyệt
│   └── index.html              # Giao diện Dashboard Levey-Jennings SVG, Six Sigma, Grubbs & In báo cáo
├── python/                     # Động cơ phân tích Westgard, Six Sigma & Grubbs bằng Python
│   └── westgard_engine.py
├── r/                          # Bộ hàm thống kê R cho phân tích IQC & nghiên cứu khoa học
│   └── westgard_iqc.R
├── agent/                      # Universal AI Agent Skill dựng biểu đồ Levey-Jennings, Six Sigma & CAPA
│   ├── SKILL.md                # Link chính (1-URL Skill) cho Claude, ChatGPT, Gemini & Coding Agent
│   ├── README.md               # Hướng dẫn dán link Skill & cài đặt Custom GPT / Project / Gem
│   ├── references/             # Đặc tả đồ họa SVG/Matplotlib 300 DPI, bảng TEa% CLIA & thư viện CAPA
│   └── examples/               # Ca kiểm thử chuẩn xác minh độ chính xác 100%
├── spec/                       # Đặc tả chuẩn hóa thuật toán Westgard & Ma trận Sigma (JSON)
│   └── westgard-rules-spec.json
└── data/                       # Bộ dữ liệu nội kiểm mẫu 30 ngày (Glucose - 2 Levels)
    └── sample_iqc_30days.csv
```

---

## 🚀 Hướng Dẫn Sử Dụng Nhanh

### 1. Sử dụng Bản Excel Chuẩn Công thức (`.xlsx`)
- **Tải trực tiếp:** [Tải File Excel Mẫu VN-Lab-QC-Standard-v1.xlsx](https://github.com/npduylab/vn-lab-qc/raw/main/excel/VN-Lab-QC-Standard-v1.xlsx) (hoặc qua trang Web App [https://npduylab.github.io/vn-lab-qc/VN-Lab-QC-Standard-v1.xlsx](https://npduylab.github.io/vn-lab-qc/VN-Lab-QC-Standard-v1.xlsx)) và mở trên Microsoft Excel, LibreOffice hoặc Google Sheets.
- File gồm 3 Sheet chuyên biệt:
  1. `1_Nhat_Ky_IQC_Westgard`: Nhập kết quả hằng ngày, tự động tính Z-score, Six Sigma, phát hiện lỗi `1-3s`, `2-2s`, `R-4s`, `4-1s`, `10x` và vẽ biểu đồ Levey-Jennings.
  2. `2_Thiet_Lap_Mean_SD_Grubbs`: Tính Mean/SD ban đầu từ 20 ngày và tự động lọc điểm ngoại lai bằng kiểm định Grubbs.
  3. `3_Nhat_Ky_CAPA_ISO15189`: Biểu mẫu ghi chép hành động khắc phục và phòng ngừa sự cố nội kiểm.

### 2. Sử dụng Bản Web App (Trải nghiệm Online 1-Click trên GitHub Pages)
- **Truy cập trực tiếp tại:** 🌐 **[https://npduylab.github.io/vn-lab-qc/](https://npduylab.github.io/vn-lab-qc/)** (hoặc mở file cục bộ [`web/index.html`](web/index.html) hay [`docs/index.html`](docs/index.html)).
- **Đặc điểm nổi bật:**
  - Hoạt động 100% Offline-first (lưu cục bộ trên trình duyệt qua `localStorage`), không tải dữ liệu bệnh nhân lên bất kỳ server nào.
  - Vẽ biểu đồ Levey-Jennings SVG độ phân giải cao thời gian thực.
  - Tự động bắt lỗi Westgard, tính Six Sigma và kiểm định ngoại lai Grubbs (20 ngày).
  - Hỗ trợ xuất dữ liệu ra file `.csv` và in báo cáo chuẩn A4 lưu hồ sơ phòng xét nghiệm.

### 3. Chạy Động cơ Phân tích bằng Python
```bash
# Chạy kiểm thử phân tích Westgard & Six Sigma trên bộ dữ liệu mẫu 30 ngày
python python/westgard_engine.py

# Tái tạo hoặc tùy biến file Excel mẫu
python excel/generate_iqc_excel.py
```

---

## 📋 Hệ Thống Tiếp Nhận Góp Ý & Quản Lý Ticket Tính Năng Phát Triển Hằng Ngày

Để dự án luôn bám sát nhu cầu thực tế của các phòng xét nghiệm tại Việt Nam và được nâng cấp liên tục mỗi ngày, toàn bộ yêu cầu tính năng, báo lỗi và ý kiến đóng góp được quản lý minh bạch trên **Google Sheets**:

- 📊 **Mở Bảng Ticket & Roadmap trực tiếp:** **[VN-Lab-QC Ticket Management System (Google Sheets)](https://docs.google.com/spreadsheets/d/1l5yIodIbkxLnQLoQojIO_qTm94NiVthLUpsi5d9PmvE/edit?usp=sharing)**
- **Cấu trúc 4 Phân hệ quản lý:**
  1. `1_Dashboard_Tong_Quan`: Thống kê tổng số ticket, tỷ lệ hoàn thành (%), phân bổ theo phân hệ (Excel, Web, Python, R, Agent) và mức độ ưu tiên (P1, P2, P3).
  2. `2_Ticket_Gop_Y_Yeu_Cau`: Danh sách chi tiết từng ticket (Nguồn, người góp ý, mô tả yêu cầu, trạng thái xử lý, phiên bản phát hành).
  3. `3_Nhat_Ky_Dev_Hang_Ngay`: Nhật ký sprint commit code, kiểm thử và release notes theo từng ngày.
  4. `4_Roadmap_Tinh_Nang_Moi`: Kế hoạch phát triển các tính năng lớn tiếp theo (3-Levels QC, Youden Plot, CUSUM, Ngoại kiểm EQA/PT).

Mọi đồng nghiệp có thể gửi góp ý qua:
- Tạo **[GitHub Issue mới](https://github.com/npduylab/vn-lab-qc/issues)** trên kho lưu trữ.
- Bình luận trực tiếp tại bài viết: **[https://npduylab.com/phan-mem-noi-kiem-xet-nghiem-levey-jennings-westgard.html](https://npduylab.com/phan-mem-noi-kiem-xet-nghiem-levey-jennings-westgard.html)**.
- Nhắn tin qua Zalo / Facebook của **CN. Nguyễn Phúc Duy**.

---

## 👨‍🔬 Tác Giả & Đội Ngũ Phát Triển (Contributors)

- **Khởi xướng & Duy trì:** **CN. Nguyễn Phúc Duy** ([NPDuyLab](https://npduylab.com))
- **Đội ngũ phát triển & Đóng góp cộng đồng:** Xem danh sách chi tiết và hướng dẫn tham gia tại **[CONTRIBUTORS.md](CONTRIBUTORS.md)**.
- **Website & Hệ thống 13+ Công cụ Tính Xét nghiệm Y học:** [https://npduylab.com](https://npduylab.com)
- **Kênh YouTube Học thuật:** [CN. Nguyễn Phúc Duy | NPDuyLab Xét Nghiệm (`@npduylab`)](https://www.youtube.com/@npduylab)
- **Giấy phép:** Phát hành miễn phí dưới giấy phép mở [MIT License](LICENSE).
