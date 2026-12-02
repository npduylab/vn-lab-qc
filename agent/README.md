# 🤖 VN-Lab-QC Agent Hub — Hướng Dẫn Sử Dụng Link Skill Để Dựng Biểu Đồ Levey-Jennings Trên Mọi AI

Thư mục `agent/` cung cấp **Bộ Kỹ Năng Chuẩn Hóa (Universal AI Skill)** giúp bất kỳ mô hình AI nào (**Claude**, **ChatGPT**, **Google Gemini**, **Antigravity**, **Claude Code**, **Cursor**) chỉ cần đọc **1 đường link duy nhất** là nắm vững toàn bộ quy chuẩn **ISO 15189:2022**, **CLSI C24-Ed4**, **Quyết định 2429/QĐ-BYT** và **dựng ra Biểu đồ Levey-Jennings đúng chuẩn y khoa ngay lần đầu tiên**.

---

## 🔗 1. Đường Link Skill Chính Thức (Dùng Để Dán Vào AI — Không Bị Chặn `robots.txt`!)

> **Lưu ý Kỹ thuật Quan trọng:** Tên miền `raw.githubusercontent.com` đặt `Disallow: /` trong `robots.txt`, khiến công cụ đọc web của **Google Gemini, ChatGPT và Claude** từ chối truy cập trực tiếp tệp `.md` thô. Vì vậy, dự án cung cấp **Trang HTML Chuẩn Ngữ Nghĩa (`text/html`)** mở hoàn toàn cho mọi AI Bot tại 2 địa chỉ chính thức sau:

1. **Link Chính Thức Trên `npduylab.com` (Khuyên dùng số 1 — Chuẩn HTML `text/html` + có nút Copy 1 chạm):**
   ```text
   https://npduylab.com/qc/skill/
   ```
2. **Link Dự Phòng CDN Trên GitHub Pages (Chuẩn HTML `text/html`):**
   ```text
   https://npduylab.github.io/vn-lab-qc/skill/
   ```

---

## ⚡ 2. Người Dùng Chỉ Cần Nhập Gì Vào Khung Chat AI?

Không cần viết câu lệnh giải thích dài dòng! Mở **Claude**, **ChatGPT** hoặc **Google Gemini**, chỉ cần dán **Link Trang Web Skill + Số liệu nội kiểm**:

```text
Đọc và áp dụng skill nội kiểm tại trang web này: https://npduylab.com/qc/skill/

Vẽ biểu đồ Levey-Jennings và bắt lỗi cho Glucose (mmol/L, máy Cobas c501):
- L1 (Mean = 5.50, SD = 0.12): 5.54, 5.46, 5.51, 5.78, 5.49, 5.92, 5.52, 5.64, 5.66, 5.65, 5.68
- L2 (Mean = 14.20, SD = 0.30): 14.15, 14.32, 14.18, 14.42, 14.25, 14.35, 14.22, 14.85, 14.88, 14.19, 14.21
```

*(Mẹo bất bại 100% cho bản AI tắt duyệt Web: Mở thẳng `https://npduylab.com/qc/skill/` → bấm nút **`⚡ Copy Trọn Bộ Skill`** hoặc **`⬇️ Tải tệp SKILL.md`** đính kèm vào ô `[+]` của khung chat!)*

---

## 🗂️ 3. Kiến Trúc Thư Mục `agent/`

```text
agent/
├── SKILL.md                                  # [TỆP TRUNG TÂM] All-in-One Skill (Đủ gọn <12KB để mọi AI đọc trọn 100% trong 1 lần tải link)
├── README.md                                 # Tài liệu hướng dẫn sử dụng dành cho KTV, Bác sĩ & Kỹ sư
├── CHANGELOG.md                              # Lịch sử phiên bản (lưu giữ đối chiếu từ bản v1.0 đến v2.0)
├── references/
│   ├── chart-rendering-spec.md               # Khung code chuẩn Pure SVG (cho Claude/Gemini) & Python Matplotlib 300 DPI (cho ChatGPT)
│   ├── westgard-sigma-capa-guide.md          # Bảng tra cứu TEa% (CLIA/Ricos), Grubbs' Test & Thư viện xử lý sự cố CAPA theo dòng máy
│   └── ready-to-use-prompts.md               # Bộ câu lệnh 2 dòng thực chiến & Hướng dẫn cài cố định vào Custom GPT / Claude Project / Gemini Gem
└── examples/
    └── quick_test_glucose_2levels.md         # Bộ ca kiểm thử chuẩn (Benchmark Test) để xác minh AI vẽ và bắt lỗi đúng 100%
```

---

## 🛠️ 4. Cài Cố Định Thành "Trợ Lý Nội Kiểm Riêng Của Khoa" (Không Cần Dán Lại Link Mỗi Ngày!)

Nếu muốn cả Khoa Xét nghiệm dùng hằng ngày mà chỉ cần gõ số liệu (không cần dán lại link `SKILL.md`):
- **Trên Claude (`Projects`):** Tạo Project *"Nội kiểm Khoa Xét nghiệm"* → Tải tệp `agent/SKILL.md` và `agent/references/chart-rendering-spec.md` vào mục **Project Knowledge**.
- **Trên ChatGPT (`My GPTs` / `Projects`):** Tạo Project hoặc Custom GPT → Dán nội dung `agent/SKILL.md` vào **Instructions** và bật **Code Interpreter & Data Analysis**.
- **Trên Google Gemini (`Gems`):** Mở **Gem Manager** → Tạo Gem mới → Dán nội dung `agent/SKILL.md` vào phần hướng dẫn của Gem.
- **Trên Antigravity / Claude Code / Cursor:** Copy thư mục `agent/` thành `.agents/skills/vn-lab-qc-agent/` (hoặc mở trực tiếp kho `vn-lab-qc`).

---

## 👨‍🔬 Tác Giả & Bản Quyền
- **Thiết kế & Thẩm định chuyên môn:** **CN. Nguyễn Phúc Duy** — Cử nhân Xét nghiệm Y học, Trường Đại học Y Dược Cần Thơ ([https://npduylab.com](https://npduylab.com)).
- **Giấy phép:** MIT License — Miễn phí 100% cho cộng đồng Xét nghiệm Y học Việt Nam & Quốc tế.
