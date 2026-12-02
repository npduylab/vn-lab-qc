# 🧪 Ca Kiểm Thử Chuẩn (Benchmark Test Case) — Glucose 2 Mức (`quick_test_glucose_2levels.md`)

Sử dụng ca kiểm thử này để xác minh bất kỳ AI Agent nào (Claude, ChatGPT, Gemini, Antigravity) đã nạp thành công `agent/SKILL.md` và dựng biểu đồ đúng 100%.

---

## 1. Đầu Vào Kiểm Thử (Copy Nguyên Khối Này Gửi Vào AI)

```text
Đọc và áp dụng skill tại: https://npduylab.github.io/vn-lab-qc/SKILL.md

Dựng biểu đồ Levey-Jennings, tính Six Sigma và lập bảng CAPA cho Glucose (mmol/L, máy Cobas c501, TEa = 10%):
- Level 1 (Mean = 5.50, SD = 0.12): 5.54, 5.46, 5.51, 5.78, 5.49, 5.92, 5.52, 5.48, 5.55, 5.76, 5.64, 5.66, 5.65, 5.68
- Level 2 (Mean = 14.20, SD = 0.30): 14.15, 14.32, 14.18, 14.42, 14.25, 14.35, 14.22, 14.85, 14.88, 13.52, 14.21, 14.17, 14.26, 14.14
```

---

## 2. Tiêu Chí Đạt Chuẩn Bắt Buộc Ở Đầu Ra Của AI (`Pass/Fail Checklist`)

1. **Về Hình Thức Biểu Đồ Levey-Jennings:**
   - [x] Không vẽ gộp nồng độ thô `5.50` và `14.20` trên cùng 1 trục làm bẹp Level 1 (phải vẽ Multi-Panel tách từng mức có nồng độ thực + SD, hoặc chuẩn hóa Z-score `-4SD..+4SD` có tab chuyển đổi).
   - [x] Có đủ 3 dải màu phân vị nền (`±1SD` xanh nhạt, `±2SD` vàng nhạt, `±3SD` đỏ nhạt) và 7 đường kiểm soát (`Mean`, `±1SD`, `±2SD`, `±3SD`).
   - [x] Điểm thứ 6 của Level 1 (`5.92` = `+3.50 SD`) hiển thị trọn vẹn trong khung đồ thị (không bị cắt mất đỉnh).
   - [x] Điểm vi phạm được đánh dấu hình vuông đỏ (`■`) kèm nhãn mã lỗi trực tiếp trên đồ thị; điểm cảnh báo đánh dấu tam giác vàng (`▲`).
2. **Về Độ Chính Xác Bắt Lỗi Westgard (Đủ 5 Mốc):**
   - [x] **Ngày 4:** L1 = `5.78` (`Z = +2.33 SD`) → Cảnh báo **`1-2s`**.
   - [x] **Ngày 6:** L1 = `5.92` (`Z = +3.50 SD`) → Bác bỏ **`1-3s`** *(Sai số Ngẫu nhiên)*.
   - [x] **Ngày 8 & 9:** L2 = `14.85` (`+2.17 SD`) & `14.88` (`+2.27 SD`) → Ngày 8 cảnh báo `1-2s`, Ngày 9 bác bỏ **`2-2s`** *(Sai số Hệ thống)*.
   - [x] **Ngày 10:** L1 = `5.76` (`+2.17 SD`) & L2 = `13.52` (`-2.27 SD`), chênh lệch `4.44 SD` ngược dấu → Bác bỏ **`R-4s` liên mức** *(Sai số Ngẫu nhiên)*.
   - [x] **Ngày 11 → 14:** L1 = `5.64, 5.66, 5.65, 5.68` (4 điểm liên tiếp `> +1.0 SD`) → Ngày 14 bác bỏ **`4-1s`** *(Sai số Hệ thống)*.
