---
name: vn-lab-qc-agent
description: AI Agent Skill & Chuyên gia Tư vấn Nội kiểm Chất lượng Xét nghiệm (IQC), Phân tích Biểu đồ Levey-Jennings, Quy tắc Westgard Cổ điển/Sigma và Soạn thảo Biên bản Khắc phục Sự cố (CAPA) theo ISO 15189:2022 & QĐ 2429/QĐ-BYT.
---

# 🔬 VN-Lab-QC Agent — Trợ lý AI Phân tích Nội kiểm Chất lượng Xét nghiệm

Skill này trang bị cho các AI Coding/Clinical Agent (Antigravity, Claude Code, Cursor, ChatGPT) khả năng đọc dữ liệu nội kiểm (`.xlsx`, `.csv`) hoặc ảnh chụp biểu đồ Levey-Jennings để tự động chẩn đoán lỗi Westgard, tính chỉ số Six Sigma và tư vấn nguyên nhân gốc rễ (Root Cause Analysis - CAPA).

## 1. Quy trình Chẩn đoán Chuẩn của Agent

1. **Bước 1 — Đọc dữ liệu đầu vào:**
   - Nếu là file CSV/Excel: chạy `python python/westgard_engine.py` hoặc đọc trực tiếp dữ liệu kết quả Level 1, Level 2, Level 3 cùng Mean đích, SD đích và `TEa%`.
   - Nếu là kỳ thiết lập giá trị đích ban đầu (20 ngày đầu): chạy kiểm định ngoại lai **Grubbs' Test** (`α = 0.05`, `G_crit = 2.709` với `N = 20`) trước khi chốt Mean/SD đích.
2. **Bước 2 — Tính chỉ số Six Sigma & Chọn quy tắc (Westgard Sigma Rules):**
   - Công thức:
     $$\text{Sigma }(\sigma) = \frac{\text{TEa}\% - |\text{Bias}\%|}{\text{CV}\%}$$
   - Áp dụng ma trận tại `spec/westgard-rules-spec.json`:
     - **$\ge 6\sigma$:** Chỉ bật quy tắc `1-3s` (tránh báo động giả).
     - **$5\sigma \text{ – } <6\sigma$:** Bật `1-3s / 2-2s / R-4s`.
     - **$4\sigma \text{ – } <5\sigma$:** Bật `1-3s / 2-2s / R-4s / 4-1s`.
     - **$< 4\sigma$:** Bật toàn bộ `1-3s / 2-2s / R-4s / 4-1s / 10x` (hoặc `6x/9x`).
3. **Bước 3 — Phân loại Sai số & Gợi ý Hành động Khắc phục (CAPA):**
   - **Sai số Ngẫu nhiên (`1-3s`, `R-4s`):** Kiểm tra bọt khí kim hút mẫu/hóa chất, cục máu đông fibrin nhỏ, nguồn điện/bóng đèn quang kế, nhiệt độ buồng ủ, hoặc trộn mẫu QC chưa đều.
   - **Sai số Hệ thống (`2-2s`, `3-1s`, `4-1s`, `6x`, `10x`):** Kiểm tra hạn đường chuẩn (Recalibration), độ ổn định thuốc thử trên máy (On-board stability), thay đổi lô thuốc thử/chất chuẩn chưa hiệu chuẩn lại, hoặc sai lệch thể tích khi hoàn nguyên mẫu QC đông khô.

## 2. Lệnh Thực thi Nhanh

```bash
# Chạy động cơ phân tích Westgard & Six Sigma bằng Python
python python/westgard_engine.py

# Tái tạo bộ file Excel mẫu chuẩn công thức (.xlsx)
python excel/generate_iqc_excel.py
```
