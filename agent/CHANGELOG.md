# Lịch Sử Phiên Bản `vn-lab-qc-agent` (`CHANGELOG.md`)

## v2.0.0 — 2026-12-02 (Universal Chart-Building & Single-URL Skill Architecture)
- **Kiến trúc Single-Link tự chứa (`agent/SKILL.md` < 12 KB):** Cho phép người dùng chỉ cần nhập **1 đường link duy nhất** (`https://npduylab.github.io/vn-lab-qc/SKILL.md` hoặc `https://raw.githubusercontent.com/npduylab/vn-lab-qc/main/agent/SKILL.md`) vào Claude, ChatGPT, Google Gemini hoặc Coding Agent để AI nạp trọn vẹn kiến thức trong 1 lần tải.
- **Bổ sung Quy chuẩn Dựng hình Biểu đồ Levey-Jennings Bắt buộc (Bước 3):**
  - 5 Quy tắc chống vẽ sai biểu đồ (cấm gộp nồng độ thô đa mức, tự giãn trục tung `Y_lim`, phủ 3 dải màu nền `±1SD / ±2SD / ±3SD`, kẻ đủ 7 đường kiểm soát, mã hóa kép Màu sắc + Hình dạng `● / ▲ / ■` + Nhãn mã lỗi).
  - Tự động chọn công cụ dựng hình theo từng nền tảng: **Claude Artifacts (Pure Inline SVG)**, **ChatGPT Python (`matplotlib` 300 DPI, `DejaVu Sans`)**, **Gemini Canvas (Single-File HTML5/SVG)**, **Antigravity / Claude Code (Batch CLI)**.
- **Bổ sung Bảng tra cứu nhanh `TEa%` (CLIA / Ricos)** cho 32 xét nghiệm Sinh hóa, Huyết học, Đông máu, Miễn dịch và định nghĩa toán học không mơ hồ cho 8 nhóm quy tắc Westgard đơn mức & đa mức.
- **Mở rộng hệ thống tham chiếu `agent/references/` & `agent/examples/`:** Cung cấp template code chuẩn, thư viện CAPA theo dòng máy và bộ ca kiểm thử chuẩn.

---

## v1.0.0 — 2026-11-30 (Phiên bản Khởi tạo — Chẩn đoán Westgard & CAPA)
- Thiết lập quy trình 3 bước cơ bản: đọc dữ liệu CSV/Excel, tính Six Sigma theo `spec/westgard-rules-spec.json` và gợi ý nguyên nhân gốc rễ CAPA cho Sai số Ngẫu nhiên (`1-3s`, `R-4s`) và Sai số Hệ thống (`2-2s`, `3-1s`, `4-1s`, `6x`, `10x`).
