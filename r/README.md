# 🔬 Hướng Dẫn Vẽ Biểu Đồ Levey-Jennings Bằng R (VN-Lab-QC)

Thư mục này cung cấp trọn bộ mã nguồn R độc lập được viết thuần từ đầu (from scratch) để phân tích nội kiểm chất lượng xét nghiệm (IQC), kiểm tra quy tắc Westgard và vẽ biểu đồ **Levey-Jennings** đạt chuẩn xuất bản học thuật quốc tế.

---

## 📁 Danh Sách Tệp Mã Nguồn

1. **[`levey_jennings_base.R`](levey_jennings_base.R):**
   - Viết hoàn toàn bằng **Base R thuần** (graphics gốc).
   - **Zero-Dependency:** Không yêu cầu cài đặt bất kỳ package bên ngoài nào.
   - Thích hợp cho các máy tính phòng xét nghiệm không có kết nối internet hoặc bị khóa quyền cài đặt phần mềm.
2. **[`levey_jennings_ggplot2.R`](levey_jennings_ggplot2.R):**
   - Sử dụng thư viện **`ggplot2`** hiện đại.
   - Hỗ trợ vẽ đồng thời đa mức QC (Sinh hóa 2 mức hoặc Huyết học CBC 3 mức) chia panel tự động (`facet_wrap`).
   - Tô dải màu phân vị nền (±1SD, ±2SD, ±3SD), tự động đổi màu và hình dạng điểm khi vi phạm quy tắc Westgard.
   - Xuất file vector độ nét cao (`PDF`, `SVG`, `PNG 300 DPI`) phục vụ báo cáo ISO 15189 và đăng bài báo khoa học.
3. **[`westgard_iqc.R`](westgard_iqc.R):**
   - Bộ hàm tính toán Z-score, Mean, SD, CV%, Bias% và chỉ số Six Sigma.

---

## 🛠️ Hướng Dẫn Cài Đặt Môi Trường R & RStudio

### 1. Cài đặt R & RStudio trên máy tính

- **Bước 1: Tải và cài đặt R (Bản phân phối chính thức):**
  - Truy cập: [https://cran.r-project.org/](https://cran.r-project.org/)
  - Chọn phiên bản phù hợp với hệ điều hành (Windows, macOS hoặc Linux) và tiến hành cài đặt mặc định.
- **Bước 2: Tải và cài đặt RStudio Desktop (Giao diện soạn thảo khuyên dùng):**
  - Truy cập: [https://posit.co/download/rstudio-desktop/](https://posit.co/download/rstudio-desktop/)
  - Tải bản miễn phí RStudio Desktop và cài đặt.

### 2. Cài đặt thư viện bổ trợ (Chỉ cần cho bản ggplot2)

Mở RStudio, tại cửa sổ **Console**, gõ lệnh sau và nhấn Enter:
```r
# Cài đặt ggplot2 và các gói đồ họa khoa học
install.packages(c("ggplot2", "RColorBrewer"))
```

*(Lưu ý: Nếu bạn chỉ sử dụng script `levey_jennings_base.R`, bạn **KHÔNG CẦN** chạy lệnh cài đặt trên).*

---

## 🚀 Hướng Dẫn Sử Dụng Nhanh

### Cách 1: Sử dụng Hàm Base R Thuần (Không cần cài package)

Mở RStudio, mở file `levey_jennings_base.R` hoặc gọi trực tiếp:
```r
# Nạp hàm vào môi trường
source("r/levey_jennings_base.R")

# Đọc dữ liệu mẫu 30 ngày (Sinh hóa Glucose)
df <- read.csv("data/sample_iqc_30days.csv")

# Vẽ biểu đồ chuẩn hóa Z-score và xuất file PNG
plot_levey_jennings_base(
  days = df$day,
  values = df$result_l1,
  target_mean = 5.50,
  target_sd = 0.12,
  analyte_name = "Glucose (Sinh hóa)",
  unit = "mmol/L",
  level_name = "Level 1 (Bình thường)",
  use_zscore = TRUE,
  export_png = "bieu_do_levey_jennings_glucose.png"
)
```

### Cách 2: Sử dụng Bản ggplot2 Chuyên Nghiệp (CBC 3 Mức)

```r
library(ggplot2)
source("r/levey_jennings_ggplot2.R")

# Đọc dữ liệu Huyết học CBC 3 Mức
raw_df <- read.csv("data/sample_cbc_30days.csv")

# Chuẩn bị dữ liệu dài (long format) cho 3 mức
df_l1 <- data.frame(day = raw_df$day, result = raw_df$result_l1, target_mean = 65.0, target_sd = 1.2, level = "Level 1 (Low)")
df_l2 <- data.frame(day = raw_df$day, result = raw_df$result_l2, target_mean = 125.0, target_sd = 2.0, level = "Level 2 (Normal)")
df_l3 <- data.frame(day = raw_df$day, result = raw_df$result_l3, target_mean = 175.0, target_sd = 2.8, level = "Level 3 (High)")
long_df <- rbind(df_l1, df_l2, df_l3)

# Tạo biểu đồ đa mức
p <- plot_levey_jennings_ggplot2(
  df = long_df,
  analyte = "HGB (Hemoglobin Huyết học)",
  unit = "g/L",
  facet_by_level = TRUE
)

# Hiển thị hoặc xuất file in báo cáo
print(p)
ggsave("levey_jennings_cbc_sysmex.pdf", plot = p, width = 11, height = 8)
```
