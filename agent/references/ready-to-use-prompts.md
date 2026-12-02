# 💬 Bộ Câu Lệnh Mẫu (Prompts) & Cài Đặt Bot Nội Kiểm Cho Phòng Xét Nghiệm (`ready-to-use-prompts.md`)

---

## 1. Câu Lệnh Ngắn Gọn Hằng Ngày (Chỉ Cần Dán Link Skill + Dãy Số)

Dùng trực tiếp trên **Claude**, **ChatGPT** hoặc **Google Gemini** (có bật kết nối Web):

```text
Đọc và áp dụng skill tại: https://npduylab.github.io/vn-lab-qc/SKILL.md

Dựng biểu đồ Levey-Jennings và bắt lỗi cho Glucose (mmol/L, TEa = 10%):
- L1 (Mean = 5.50, SD = 0.12): 5.54, 5.46, 5.51, 5.78, 5.49, 5.92, 5.52, 5.64, 5.66, 5.65, 5.68
- L2 (Mean = 14.20, SD = 0.30): 14.15, 14.32, 14.18, 14.42, 14.25, 14.35, 14.22, 14.85, 14.88, 14.19, 14.21
```

---

## 2. Câu Lệnh Khi Chụp Ảnh Băng Giấy Nhiệt / Màn Hình Máy Xét Nghiệm (Trên Gemini / ChatGPT / Claude)

1. Đính kèm ảnh chụp kết quả QC (che thông tin bệnh nhân nếu có).
2. Gửi kèm câu lệnh:
```text
Đọc và áp dụng skill tại: https://npduylab.github.io/vn-lab-qc/SKILL.md
Hãy bóc tách số liệu nội kiểm từ ảnh chụp đính kèm ra bảng đối chiếu, sau đó dựng biểu đồ Levey-Jennings chuẩn hóa và lập bảng CAPA cho các ngày vi phạm.
```

---

## 3. Câu Lệnh Khi Thiết Lập Giá Trị Đích 20 Ngày Đầu (Kiểm Định Ngoại Lai Grubbs)

```text
Đọc và áp dụng skill tại: https://npduylab.github.io/vn-lab-qc/SKILL.md
Đây là 20 ngày chạy thử nghiệm ban đầu để thiết lập Mean và SD đích cho xét nghiệm Creatinin (µmol/L, TEa = 10%). Hãy kiểm định ngoại lai Grubbs (α = 0.05), đề xuất Mean/SD đích sau lọc ngoại lai và vẽ biểu đồ Levey-Jennings:
88, 90, 87, 91, 89, 88, 92, 86, 90, 108, 89, 88, 91, 87, 90, 89, 88, 91, 89, 90
```
*(Điểm `108` có $G \approx 3.85 > 2.709$ sẽ được AI tự động phát hiện là ngoại lai cần loại trừ!)*
