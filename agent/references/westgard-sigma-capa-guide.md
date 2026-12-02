# 📋 Cẩm Nang Tra Cứu TEa%, Kiểm Định Grubbs & Thư Viện Sự Cố CAPA (`westgard-sigma-capa-guide.md`)

Tài liệu tham chiếu chuyên sâu thuộc `vn-lab-qc/agent/references/` theo tiêu chuẩn **ISO 15189:2022**, **CLSI C24-Ed4** và **Quyết định 2429/QĐ-BYT**.

---

## 1. Bảng Tra Cứu Nhanh Tổng Sai Số Cho Phép (`TEa%` — CLIA & Biến thiên Sinh học)

| Nhóm | Xét nghiệm | `TEa%` khuyến nghị | Ghi chú |
| :--- | :--- | :---: | :--- |
| **Sinh hóa cơ bản** | Glucose | `10.0%` | CLIA (hoặc `8.0%` theo cập nhật mới) |
| | Ure (BUN) | `9.0%` | CLIA |
| | Creatinin | `10.0%` | CLIA (`±15%` hoặc `0.2 mg/dL`) |
| | Acid Uric | `10.0%` | CLIA (`10–17%`) |
| | Cholesterol toàn phần | `10.0%` | CLIA / NCEP |
| | Triglycerid | `15.0%` | CLIA (`15–25%`) |
| | HDL-Cholesterol | `20.0%` | CLIA |
| | LDL-Cholesterol | `12.0%` | NCEP |
| **Enzym & Gan mật** | AST (GOT) | `15.0%` | CLIA 2024 (`15–20%`) |
| | ALT (GPT) | `15.0%` | CLIA 2024 (`15–20%`) |
| | GGT | `15.0%` | CLIA / Ricos |
| | ALP (Phosphatase kiềm) | `20.0%` | CLIA |
| | Bilirubin toàn phần | `20.0%` | CLIA |
| | Protein toàn phần | `8.0%` | CLIA (`8–10%`) |
| | Albumin | `8.0%` | CLIA (`8–10%`) |
| **Điện giải & HbA1c** | Natri (Na+) | `3.0%` | Hoặc `±4 mmol/L` |
| | Kali (K+) | `6.0%` | Hoặc `±0.3 mmol/L` |
| | Clo (Cl-) | `5.0%` | CLIA |
| | Calci toàn phần | `8.0%` | Hoặc `±0.25 mmol/L` |
| | HbA1c | `6.0%` | NGSP / CAP |
| **Huyết học CBC** | Hemoglobin (HGB) | `4.0%` | CLIA 2024 (`4–7%`) |
| | Hồng cầu (RBC) | `4.0%` | CLIA (`4–6%`) |
| | Hematocrit (HCT) | `4.0%` | CLIA (`4–6%`) |
| | Bạch cầu (WBC) | `10.0%` | CLIA (`10–15%`) |
| | Tiểu cầu (PLT) | `15.0%` | CLIA (`15–25%`) |
| **Đông máu & Miễn dịch** | PT / INR | `15.0%` | CLIA |
| | APTT | `15.0%` | CLIA |
| | Fibrinogen | `20.0%` | CLIA |
| | TSH | `20.0%` | CLIA / Ricos |
| | FT4 | `15.0%` | CLIA / Ricos |

---

## 2. Bảng Giá Trị Tới Hạn Kiểm Định Ngoại Lai Grubbs (`α = 0.05`, Hai Phía)

Áp dụng khi thiết lập `Mean` và `SD` đích ban đầu từ `N = 20` ngày độc lập (CLSI C24-Ed4). Công thức: $G = \frac{\max_i |x_i - \bar{x}|}{s}$. Nếu $G > G_{\text{crit}}$, loại tối đa 1 điểm ngoại lai và tính lại (nếu loại quá 2/20 điểm phải rà soát lại độ ổn định quy trình):

| `N` | `15` | `16` | `17` | `18` | `19` | `20` | `21` | `22` | `25` | `30` |
| :-: | :-: | :-: | :-: | :-: | :-: | :-: | :-: | :-: | :-: | :-: |
| **`G_crit`** | `2.549` | `2.585` | `2.620` | `2.651` | `2.681` | **`2.709`** | `2.733` | `2.758` | `2.822` | `2.908` |

---

## 3. Thư Viện Chẩn Đoán Nguyên Nhân Gốc Rễ (CAPA) Theo Nhóm Thiết Bị

1. **Máy Sinh hóa / Miễn dịch tự động (Cobas, Beckman AU, Architect, Atellica...):**
   - *Lỗi `1-3s` / `R-4s` (Ngẫu nhiên):* Bọt khí trong cóng mẫu (sample cup) hoặc cassette thuốc thử; kim hút chạm đáy hoặc dính sợi tơ huyết; bóng đèn halogen già yếu; cuvet phản ứng bẩn sau rửa.
   - *Lỗi `2-2s` / `4-1s` / `10x` (Hệ thống):* Hộp thuốc thử để trên mâm lạnh quá hạn On-board stability bị bay hơi/kết tủa; hoàn nguyên QC đông khô bằng pipet chưa hiệu chuẩn hoặc chưa để đủ 15–30 phút ổn định nhiệt độ phòng; đổi lô thuốc thử mới nhưng còn dùng đường chuẩn lô cũ.
2. **Máy Huyết học Tổng phân tích Tế bào máu 3 Mức (Sysmex XN/XP, Mindray, Beckman DxH...):**
   - *Lỗi `1-3s` / `R-4s`:* Lắc trộn tuýp máu chuẩn (3-level control) chưa đều hoặc lắc quá mạnh gây vỡ hồng cầu/kết tụ bọt khí; tắc nhẹ buồng đếm trở kháng (aperture) bởi protein bám bẩn.
   - *Lỗi `2of3-2s` / `4-1s` / `9x`:* Mẫu máu chuẩn cận hạn mở nắp (thường chỉ ổn định 7–14 ngày sau mở nắp làm tăng MCV, giảm PLT giả); hóa chất ly giải (Lyse) hoặc dung dịch pha loãng (Diluent) mới thay bị nhiễm khí chưa đuổi bọt (prime).
