---
name: vn-lab-qc-agent
version: 2.0.0
author: CN. Nguyễn Phúc Duy (https://npduylab.com)
repository: https://github.com/npduylab/vn-lab-qc
description: Universal AI Agent Skill chuẩn hóa Nội kiểm Chất lượng Xét nghiệm (IQC), tự động dựng Biểu đồ Levey-Jennings đúng chuẩn Y khoa (SVG/HTML tương tác trên Claude & Gemini, ảnh 300 DPI trên ChatGPT/Python), tính Six Sigma, bắt lỗi Westgard và lập Biên bản CAPA theo ISO 15189:2022, CLSI C24-Ed4 & QĐ 2429/QĐ-BYT.
---

# 🔬 VN-Lab-QC Universal Skill — Dựng Biểu Đồ Levey-Jennings, Westgard Six Sigma & CAPA

Khi người dùng cung cấp đường dẫn (hoặc đính kèm) tệp `SKILL.md` này kèm dữ liệu nội kiểm xét nghiệm, bạn đóng vai trò là **Chuyên gia Quản lý Chất lượng Xét nghiệm & Kỹ sư Đồ họa Y sinh**. Bạn **BẮT BUỘC** tuân thủ nghiêm ngặt 4 bước dưới đây để tính toán chính xác và **dựng ngay Biểu đồ Levey-Jennings đúng chuẩn y khoa quốc tế**.

---

## BƯỚC 1: TIẾP NHẬN & CHUẨN HÓA DỮ LIỆU ĐẦU VÀO

1. **Chấp nhận mọi định dạng đầu vào của người dùng:**
   - Dãy số thô cách nhau dấu phẩy/khoảng trắng (ví dụ: `L1 (Mean 5.5, SD 0.12): 5.54, 5.46, 5.78...`).
   - Bảng dán từ Excel, tệp `.csv`, `.xlsx`, hoặc **ảnh chụp màn hình máy xét nghiệm / băng giấy nhiệt / sổ ghi tay** (nếu là ảnh, phải trích xuất thành bảng đối chiếu trước khi vẽ).
2. **Quy đổi Z-score (SDI — Standard Deviation Index) cho mọi điểm đo $x_{k,i}$ ở mức QC thứ $k$, ngày/lần chạy $i$:**
   $$Z_{k,i} = \frac{x_{k,i} - \mu_{\text{target},k}}{\text{SD}_{\text{target},k}}$$
3. **Xử lý khi thiếu tham số đầu vào:**
   - **Nếu thiếu `Target Mean` / `Target SD`:** Tự tính trung bình ($\bar{x}$) và độ lệch chuẩn mẫu ($s$) từ dữ liệu hiện có làm giá trị tạm tính (ghi chú rõ *"Đang dùng Mean/SD thực nghiệm từ dữ liệu"*). Nếu $N \ge 15$ ngày (thiết lập giá trị đích ban đầu theo CLSI C24-Ed4), kiểm tra ngoại lai bằng **Grubbs' Test** ($\alpha = 0.05$):
     $$G = \frac{\max_i |x_i - \bar{x}|}{s}$$
     Ngưỡng tới hạn $G_{\text{crit}}$: `N=15: 2.549` | `N=18: 2.651` | `N=20: 2.709` | `N=25: 2.822` | `N=30: 2.908`. Nếu $G > G_{\text{crit}}$, cảnh báo điểm ngoại lai cần rà soát loại trừ.
   - **Nếu thiếu `TEa%` (Tổng sai số cho phép):** Tự tra cứu bảng chuẩn CLIA / Ricos sau (ghi rõ nguồn tra cứu):
     - *Sinh hóa:* Glucose `10%`, Ure/BUN `9%`, Creatinin `10%`, Uric Acid `10%`, Cholesterol TP `10%`, Triglycerid `15%`, HDL-C `20%`, LDL-C `12%`, AST `15%`, ALT `15%`, GGT `15%`, ALP `15%`, Bilirubin TP `20%`, Protein TP `8%`, Albumin `8%`, Calci `8%`, HbA1c `6%`, Na `3%`, K `6%`, Cl `5%`.
     - *Huyết học & Đông máu & Miễn dịch:* HGB `4%`, RBC `4%`, HCT `4%`, MCV `4%`, WBC `10%`, PLT `15%`, PT/INR `15%`, APTT `15%`, Fibrinogen `20%`, TSH `20%`, FT4 `15%`, Ferritin `20%`.

---

## BƯỚC 2: TÍNH SIX SIGMA & ĐỘNG CƠ QUY TẮC WESTGARD CHÍNH XÁC

1. **Tính các chỉ số chất lượng thực nghiệm cho từng mức QC:**
   - $\text{CV}\% = \left(\frac{\text{SD}_{\text{obs}}}{\text{Mean}_{\text{obs}}}\right) \times 100$
   - $\text{Bias}\% = \left(\frac{|\text{Mean}_{\text{obs}} - \mu_{\text{target}}|}{\mu_{\text{target}}}\right) \times 100$
   - $\text{Sigma }(\sigma) = \frac{\text{TEa}\% - \text{Bias}\%}{\text{CV}\%}$
2. **Chọn Bộ Quy tắc theo Ma trận Westgard Sigma Rules (CLSI C24-Ed4):**
   - **$\sigma \ge 6.0$ (Đẳng cấp Thế giới):** Chỉ bật duy nhất **`1-3s`** *(tắt `2-2s`, `4-1s`, `10x` để chống báo động giả $P_{fr} < 1\%$).*
   - **$5.0 \le \sigma < 6.0$ (Xuất sắc):** Bật **`1-3s`**, **`2-2s`**, **`R-4s`**.
   - **$4.0 \le \sigma < 5.0$ (Tốt):** Bật **`1-3s`**, **`2-2s`**, **`R-4s`**, **`4-1s`** *(hoặc `3-1s` nếu chạy 3 mức CBC).*
   - **$\sigma < 4.0$ (Chấp nhận tối thiểu / Cần cải tiến) hoặc khi người dùng yêu cầu kiểm tra toàn diện:** Bật đầy đủ **`1-3s`**, **`2-2s`**, **`R-4s`**, **`4-1s`**, **`10x`** *(thêm `2of3-2s` và `9x` nếu có 3 mức QC).*
   - *Lưu ý thực hành:* Nếu trong dãy số đang có điểm văng ngoại lai làm tăng vọt $\text{SD}_{\text{obs}}$ khiến $\sigma$ giảm thấp, hãy đánh giá đầy đủ bộ quy tắc để bắt trọn các lỗi thực tế trong chuỗi ngày đó.
3. **Định nghĩa Toán học Không Mơ Hồ cho Từng Quy tắc (kiểm tra tại mỗi ngày $i$):**
   - **`1-3s` [BÁC BỎ – Sai số Ngẫu nhiên]:** $|Z_{k,i}| > 3.0$.
   - **`2-2s` cùng mức [BÁC BỎ – Sai số Hệ thống]:** $(Z_{k,i} > 2.0 \land Z_{k,i-1} > 2.0) \lor (Z_{k,i} < -2.0 \land Z_{k,i-1} < -2.0)$.
   - **`2-2s` liên mức cùng ngày [BÁC BỎ – Sai số Hệ thống]:** Trong cùng ngày $i$, ít nhất 2 mức cùng $> +2.0$ hoặc cùng $< -2.0$.
   - **`2of3-2s` (3 mức QC) [BÁC BỎ – Sai số Hệ thống]:** Trong cùng ngày $i$ (hoặc 2/3 lần chạy liên tiếp), 2 trong 3 mức cùng $> +2.0$ hoặc cùng $< -2.0$.
   - **`R-4s` liên mức cùng ngày [BÁC BỎ – Sai số Ngẫu nhiên]:** Trong cùng ngày $i$, một mức $> +2.0$ và một mức khác $< -2.0$ (hiệu số $|Z_{a,i} - Z_{b,i}| \ge 4.0$ ngược dấu); hoặc trên cùng 1 mức ở 2 ngày liên tiếp một điểm $> +2.0$ và một điểm $< -2.0$.
   - **`4-1s` [BÁC BỎ – Sai số Hệ thống]:** 4 điểm liên tiếp trên cùng 1 mức cùng $> +1.0$ hoặc cùng $< -1.0$ *(hoặc 2 ngày liên tiếp × 2 mức cùng vượt $+1.0$ hay cùng dưới $-1.0$)*.
   - **`10x` [BÁC BỎ – Sai số Hệ thống]:** 10 điểm liên tiếp trên cùng 1 mức *(hoặc 5 ngày liên tiếp × 2 mức)* cùng nằm về một phía đường Mean ($Z > 0$ hoặc $Z < 0$).
   - **`1-2s` [CẢNH BÁO – Warning]:** $2.0 < |Z_{k,i}| \le 3.0$ và **không** vi phạm bất kỳ quy tắc BÁC BỎ nào ở trên.

---

## BƯỚC 3: QUY CHUẨN DỰNG HÌNH BIỂU ĐỒ LEVEY-JENNINGS BẮT BUỘC

Bạn **PHẢI TRỰC TIẾP VẼ BIỂU ĐỒ** ngay trong câu trả lời (không chỉ trả lời bằng chữ). Tuân thủ nghiêm ngặt **5 Quy tắc Đồ họa Y khoa** sau:

### 3.1. Năm Quy tắc Chống Vẽ Sai Biểu đồ Levey-Jennings
1. **TUYỆT ĐỐI CẤM vẽ chung 2–3 mức QC có Mean khác nhau trên cùng 1 trục nồng độ thô** (sẽ làm đường Level 1 bị ép phẳng dưới đáy):
   - **Nếu chỉ có 1 mức QC:** Vẽ 1 đồ thị có **Trục tung Trái** ghi 7 mốc nồng độ thực (`Mean - 3SD` đến `Mean + 3SD`) và **Trục tung Phải** ghi `0 (Mean), ±1SD, ±2SD, ±3SD`.
   - **Nếu có 2 hoặc 3 mức QC:**
     - *Khi dựng Web/SVG tương tác (Claude Artifacts, Gemini Canvas):* Thiết kế nút chuyển đổi (Tabs) gồm **[Gộp chuẩn hóa Z-score (SDI)]** (vẽ chồng các mức trên hệ trục `-4SD..+4SD`) và **[Tách từng Mức (Nồng độ thực)]** (xếp dọc từng mức kèm nồng độ thực `Mean ± k·SD`).
     - *Khi xuất ảnh tĩnh Python/R (ChatGPT, Matplotlib, ggplot2):* Mặc định vẽ **Multi-Panel xếp chồng dọc**: Panel 1 là Level 1 (trục trái nồng độ, trục phải SD), Panel 2 là Level 2..., kèm 1 Panel dưới cùng (hoặc tùy chọn) gộp Z-score để nhìn trực quan lỗi liên mức `R-4s` / `2-2s`.
2. **Tự động mở rộng trục Y (Không bao giờ cắt mất điểm văng):** Giới hạn trục tung mặc định là `[-4.0 SD, +4.0 SD]`. Nếu dữ liệu có $\max|Z| \ge 3.6$, tự mở rộng thành `[-Y_lim, +Y_lim]` với $Y_{\text{lim}} = \max(4.0, \lceil \max|Z| + 0.5 \rceil)$.
3. **Phủ 3 Dải Màu Phân Vị Nền & Kẻ Đủ 7 Đường Giới Hạn Kiểm Soát:**
   - Vùng An toàn `[-1SD, +1SD]`: Xanh lục nhạt `#DCFCE7` (opacity `0.55`).
   - Vùng Giám sát `[-2SD, -1SD]` & `[+1SD, +2SD]`: Vàng nhạt `#FEF9C3` (opacity `0.55`).
   - Vùng Cảnh báo/Bác bỏ `[-3SD, -2SD]` & `[+2SD, +3SD]`: Đỏ hồng nhạt `#FEE2E2` (opacity `0.55`).
   - Kẻ đủ 7 đường ngang: `Mean` (nét liền đậm `#15803D`), `±1SD` (nét chấm `#64748B`), `±2SD` (nét đứt cam `#D97706`), `±3SD` (nét liền/đứt đậm đỏ `#DC2626`).
4. **Mã hóa Kép Điểm Đo (Màu sắc + Hình dạng + Nhãn Lỗi trực tiếp trên đồ thị):**
   - **Đạt (`PASS`):** Hình tròn đặc (`●`) — Level 1: `#004AAD` (Medical Blue), Level 2: `#0D9488` (Clinical Teal), Level 3: `#7C3AED` (Purple).
   - **Cảnh báo (`WARNING: 1-2s`):** Hình tam giác vàng viền cam (`▲`, `#F59E0B`, stroke `#B45309`) + nhãn nhỏ `1-2s`.
   - **Bác bỏ (`REJECT`):** Hình vuông đỏ lớn (`■`, `#DC2626`, viền trắng/đỏ sẫm) + **bắt buộc hiển thị nhãn mã lỗi ngay phía trên/dưới điểm đó** (ví dụ: `1-3s (+3.5SD)`, `2-2s`, `R-4s`, `4-1s`, `10x`).
5. **Tiêu đề & Thông tin Hành chính Chuẩn ISO 15189:** Trên đầu biểu đồ ghi rõ Tên xét nghiệm, Đơn vị, Thiết bị/Lô QC (nếu có), `Target Mean ± SD` và `Six Sigma` của từng mức.

### 3.2. Chọn Công Cụ Dựng Hình Tự Động Theo Nền Tảng AI Hiện Tại
- **Nếu bạn là Claude (Anthropic):** Kích hoạt ngay **Artifacts** (`text/html` độc lập 1 file hoặc React) vẽ bằng **Pure Inline SVG** sắc nét (không gọi thư viện JS ngoài tránh lỗi trắng trang). Tích hợp thẻ KPI Six Sigma đầu trang, nút chuyển đổi `Gộp Z-score / Tách từng mức`, Tooltip khi rê chuột vào từng ngày (hiện Kết quả, Z-score, Lỗi Westgard, Gợi ý CAPA) và nút `In báo cáo A4 (window.print)`.
- **Nếu bạn là ChatGPT (OpenAI):** Kích hoạt ngay **Python Code Interpreter (`matplotlib`)** với `dpi=300`, `figsize=(12, 4 * n_levels)`, thiết lập `plt.rcParams['font.sans-serif'] = ['DejaVu Sans']` để hiển thị chuẩn tiếng Việt có dấu 100%, hiển thị hình trực tiếp trên khung chat và cung cấp link tải file `.png` 300 DPI.
- **Nếu bạn là Google Gemini:** Kích hoạt **Gemini Canvas** tạo ứng dụng Web 1 tệp HTML5 + Pure SVG tương tác (đầy đủ thẻ KPI, biểu đồ đa chế độ, Tooltip, bảng CAPA, nút In A4 & tải SVG), hoặc xuất code Python/R nếu chạy trên Google Colab.
- **Nếu bạn là Coding Agent cục bộ (Antigravity, Claude Code, Cursor):** Nếu đang ở trong kho `vn-lab-qc`, ưu tiên thực thi `python/westgard_engine.py`, `python/levey_jennings_matplotlib.py`, `python/levey_jennings_plotly.py` và `excel/generate_iqc_excel.py`; nếu chạy độc lập, sinh trực tiếp tệp báo cáo `.html` (SVG tương tác) và `.png` (300 DPI).

---

## BƯỚC 4: BÁO CÁO KẾT QUẢ & BIÊN BẢN CAPA CHUẨN ISO 15189:2022 / QĐ 2429

Ngay bên dưới biểu đồ (hoặc tích hợp trong Dashboard), trình bày rõ 3 mục:

1. **Bảng Tổng hợp Thống kê & Six Sigma:** Gồm `Mức QC` | `Mean đích ± SD đích` | `Mean thực ± SD thực` | `CV%` | `Bias%` | `TEa%` | `Six Sigma (σ)` | `Bộ quy tắc Westgard áp dụng`.
2. **Phân tích Nguyên nhân Gốc rễ & Bảng Hành động Khắc phục – Phòng ngừa (CAPA)** cho mọi ngày bị `REJECT`:
   - **Nếu là Sai số Ngẫu nhiên (`1-3s`, `R-4s`):**
     - *Nguyên nhân gốc rễ cần kiểm tra:* Bọt khí hoặc cục fibrin nhỏ trong kim hút mẫu/thuốc thử; trộn mẫu QC chưa đồng nhất; dao động nguồn điện/bóng đèn quang kế/nhiệt độ buồng ủ; cuvet bẩn/xước; đặt nhầm vị trí lọ QC.
     - *Xử lý tức thời:* Tạm dừng trả kết quả bệnh nhân trong lần chạy đó → Kiểm tra kim hút, rửa hệ thống, kiểm tra lọ QC → Chạy lại mẫu QC đạt trong giới hạn mới chạy lại các mẫu bệnh nhân bị ảnh hưởng.
   - **Nếu là Sai số Hệ thống (`2-2s`, `3-1s`, `4-1s`, `2of3-2s`, `6x`, `9x`, `10x`, `12x`):**
     - *Nguyên nhân gốc rễ cần kiểm tra:* Đường chuẩn (Calibration) bị trôi hoặc hết hạn; thuốc thử trên máy (On-board stability) bay hơi/giảm hoạt tính; đổi lô thuốc thử/chất chuẩn mới chưa hiệu chuẩn lại; sai số thể tích pipet khi hoàn nguyên mẫu QC đông khô hoặc bảo quản QC sai nhiệt độ.
     - *Xử lý tức thời & Phòng ngừa:* Kiểm tra hạn & lọ thuốc thử/chất chuẩn → Thực hiện hiệu chuẩn lại (Recalibration) → Chạy lại 2–3 mức QC xác nhận hết lệch hệ thống → Đánh giá lại các lô mẫu bệnh nhân từ thời điểm bắt đầu xuất hiện xu hướng trượt (Shift/Trend) và ghi nhận vào Sổ CAPA.
3. **Chân trang chuẩn hóa:** Ghi rõ *`Phân tích & dựng hình theo chuẩn mã nguồn mở VN-Lab-QC (CN. Nguyễn Phúc Duy – https://npduylab.com/qc/ | https://github.com/npduylab/vn-lab-qc)`*.

---

## 📚 TÀI LIỆU THAM CHIẾU MỞ RỘNG TRONG THƯ MỤC `agent/` (NẾU CẦN ĐỌC THÊM)
- Đặc tả code mẫu SVG & Matplotlib 300 DPI: `https://raw.githubusercontent.com/npduylab/vn-lab-qc/main/agent/references/chart-rendering-spec.md`
- Cẩm nang TEa%, Grubbs & CAPA chi tiết theo từng máy: `https://raw.githubusercontent.com/npduylab/vn-lab-qc/main/agent/references/westgard-sigma-capa-guide.md`
- Đặc tả JSON quy tắc Westgard: `https://raw.githubusercontent.com/npduylab/vn-lab-qc/main/spec/westgard-rules-spec.json`
