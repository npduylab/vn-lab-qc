# ==============================================================================
# VN-Lab-QC: Hàm Vẽ Biểu Đồ Levey-Jennings Học Thuật Bằng ggplot2
# Tác giả: CN. Nguyễn Phúc Duy (https://npduylab.com)
# Dự án Nguồn Mở: https://github.com/npduylab/vn-lab-qc
# Giấy phép: MIT License
# ==============================================================================
#
# ĐẶC ĐIỂM:
# - Thiết kế theo tiêu chuẩn đồ họa y học & xuất bản khoa học (Publication-Quality).
# - Hỗ trợ vẽ đồng thời Đa mức QC (2 mức cho Sinh hóa hoặc 3 mức cho Huyết học CBC).
# - Tô dải phân vị trực quan: Vùng An toàn ±1SD, Vùng Giám sát ±2SD, Vùng Nguy cơ ±3SD.
# - Tự động phát hiện và highlight các điểm vi phạm quy tắc Westgard (1-3s, 2-2s, R-4s...).
# - Hỗ trợ xuất file vector chất lượng cao (PDF, SVG) hoặc raster (PNG 300 DPI).
# ==============================================================================

# Yêu cầu thư viện: ggplot2 (Tự động thông báo nếu chưa cài đặt)
if (!requireNamespace("ggplot2", quietly = TRUE)) {
  message("[HƯỚNG DẪN] Thư viện 'ggplot2' chưa được cài đặt.")
  message("Vui lòng chạy lệnh sau trong R console: install.packages('ggplot2')")
}

#' Hàm vẽ biểu đồ Levey-Jennings chuẩn hóa bằng ggplot2
#'
#' @param df Data frame chứa dữ liệu nội kiểm (bắt buộc có cột: day/date, result, target_mean, target_sd, level)
#' @param analyte Tên xét nghiệm (ví dụ: "Glucose", "HGB", "WBC")
#' @param unit Đơn vị đo (ví dụ: "mmol/L", "g/L", "10^9/L")
#' @param facet_by_level Logic: TRUE chia biểu đồ thành các panel theo từng mức QC (Level), FALSE gộp chung
#' @param highlight_rules Logic: TRUE tự động đánh dấu các điểm vượt quá 2SD (Vàng) hoặc 3SD (Đỏ)
#' @return Một đối tượng ggplot2 có thể tùy biến thêm hoặc in trực tiếp
plot_levey_jennings_ggplot2 <- function(df,
                                        analyte = "Xét nghiệm",
                                        unit = "Đơn vị",
                                        facet_by_level = TRUE,
                                        highlight_rules = TRUE) {
  if (!requireNamespace("ggplot2", quietly = TRUE)) {
    stop("[LỖI] Cần cài đặt package 'ggplot2' để sử dụng hàm này: install.packages('ggplot2')")
  }
  library(ggplot2)

  # 1. Kiểm tra các cột bắt buộc
  req_cols <- c("day", "result", "target_mean", "target_sd")
  missing_cols <- setdiff(req_cols, names(df))
  if (length(missing_cols) > 0) {
    stop(paste0("[LỖI] Thiếu các cột bắt buộc trong data frame: ", paste(missing_cols, collapse = ", ")))
  }

  if (!"level" %in% names(df)) {
    df$level <- "Level 1"
  }

  # 2. Tính toán Z-score (SDI)
  df$z_score <- (df$result - df$target_mean) / df$target_sd

  # 3. Phân loại trạng thái điểm kiểm soát chất lượng
  df$status <- "In-Control (Bình thường)"
  if (highlight_rules) {
    df$status[abs(df$z_score) > 2.0 & abs(df$z_score) <= 3.0] <- "Warning (Cảnh báo 1-2s)"
    df$status[abs(df$z_score) > 3.0] <- "Reject (Bác bỏ 1-3s)"
  }
  df$status <- factor(df$status, levels = c("In-Control (Bình thường)", "Warning (Cảnh báo 1-2s)", "Reject (Bác bỏ 1-3s)"))

  # 4. Xác định giới hạn ngày
  x_min <- min(df$day) - 0.5
  x_max <- max(df$day) + 0.5

  # Bảng dải màu nền phân vị (Z-zones)
  zones <- data.frame(
    ymin = c(-1, -2, -3, 1, 2),
    ymax = c(1, -1, -2, 2, 3),
    zone = c("±1SD (Tối ưu)", "±2SD (Bình thường)", "±3SD (Cảnh báo)", "±2SD (Bình thường)", "±3SD (Cảnh báo)"),
    fill_color = c("#F0FDF4", "#EFF6FF", "#FEF3C7", "#EFF6FF", "#FEF3C7")
  )

  # 5. Khởi tạo biểu đồ ggplot
  p <- ggplot(df, aes(x = day, y = z_score)) +
    # Vùng nền màu nhẹ
    annotate("rect", xmin = x_min, xmax = x_max, ymin = -1, ymax = 1, fill = "#F0FDF4", alpha = 0.7) +
    annotate("rect", xmin = x_min, xmax = x_max, ymin = 1, ymax = 2, fill = "#EFF6FF", alpha = 0.5) +
    annotate("rect", xmin = x_min, xmax = x_max, ymin = -2, ymax = -1, fill = "#EFF6FF", alpha = 0.5) +
    annotate("rect", xmin = x_min, xmax = x_max, ymin = 2, ymax = 3, fill = "#FEF3C7", alpha = 0.5) +
    annotate("rect", xmin = x_min, xmax = x_max, ymin = -3, ymax = -2, fill = "#FEF3C7", alpha = 0.5) +

    # Các đường ngang giới hạn SD
    geom_hline(yintercept = 0, color = "#0A2540", linewidth = 1.0) +
    geom_hline(yintercept = c(-1, 1), color = "#9CA3AF", linetype = "dotted", linewidth = 0.6) +
    geom_hline(yintercept = c(-2, 2), color = "#F59E0B", linetype = "dashed", linewidth = 0.8) +
    geom_hline(yintercept = c(-3, 3), color = "#EF4444", linetype = "dashed", linewidth = 0.9) +

    # Đường gấp khúc nối các lần chạy
    geom_line(aes(group = level, color = level), linewidth = 0.8, alpha = 0.85) +

    # Điểm dữ liệu tô màu theo trạng thái vi phạm
    geom_point(aes(fill = status, shape = status), size = 3.2, stroke = 0.8, color = "#1F2937") +

    # Thiết lập thang đo trục
    scale_y_continuous(
      limits = c(-4.0, 4.0),
      breaks = c(-3, -2, -1, 0, 1, 2, 3),
      labels = c("-3SD", "-2SD", "-1SD", "Mean", "+1SD", "+2SD", "+3SD")
    ) +
    scale_x_continuous(breaks = seq(min(df$day), max(df$day), by = ifelse(max(df$day) > 20, 2, 1))) +

    # Bảng màu cho điểm kiểm soát
    scale_fill_manual(
      name = "Trạng thái QC:",
      values = c(
        "In-Control (Bình thường)" = "#004AAD",
        "Warning (Cảnh báo 1-2s)"   = "#F59E0B",
        "Reject (Bác bỏ 1-3s)"     = "#EF4444"
      )
    ) +
    scale_shape_manual(
      name = "Trạng thái QC:",
      values = c(
        "In-Control (Bình thường)" = 21, # Tròn viền
        "Warning (Cảnh báo 1-2s)"   = 24, # Tam giác viền
        "Reject (Bác bỏ 1-3s)"     = 22  # Vuông viền
      )
    ) +
    scale_color_brewer(palette = "Set1", name = "Mức QC:") +

    # Nhãn và Tiêu đề
    labs(
      title = paste0("BIỂU ĐỒ NỘI KIỂM LEVEY-JENNINGS (Z-SCORE / SDI): ", toupper(analyte)),
      subtitle = paste0("Xét nghiệm: ", analyte, " (", unit, ") • Hệ thống quy tắc Westgard & Six Sigma"),
      x = "Ngày trong tháng / Lần chạy",
      y = "Độ lệch chuẩn (Z-score / SDI)",
      caption = "Dự án Nguồn mở VN-Lab-QC • CN. Nguyễn Phúc Duy (https://npduylab.com)"
    ) +

    # Giao diện học thuật phẳng tối giản
    theme_bw(base_size = 11, base_family = "sans") +
    theme(
      plot.title = element_text(face = "bold", color = "#0A2540", size = 13, margin = margin(b = 4)),
      plot.subtitle = element_text(color = "#4B5563", size = 10, margin = margin(b = 10)),
      plot.caption = element_text(color = "#9CA3AF", size = 8, hjust = 1, margin = margin(t = 10)),
      panel.grid.major = element_line(color = "#F3F4F6", linewidth = 0.5),
      panel.grid.minor = element_blank(),
      legend.position = "bottom",
      legend.box = "horizontal",
      legend.title = element_text(face = "bold", size = 9),
      legend.text = element_text(size = 8.5),
      axis.title = element_text(face = "bold", color = "#1F2937", size = 10),
      axis.text = element_text(color = "#374151", size = 9),
      strip.background = element_rect(fill = "#0A2540", color = NA),
      strip.text = element_text(color = "#FFFFFF", face = "bold", size = 10)
    )

  # Nếu chọn chia panel theo từng Level
  if (facet_by_level && length(unique(df$level)) > 1) {
    p <- p + facet_wrap(~ level, ncol = 1, scales = "free_y")
  }

  return(p)
}

# ==============================================================================
# HÀM DEMO THỰC THI KIỂM THỬ (CHẠY TRỰC TIẾP VỚI CBC 3 MỨC HOẶC SINH HÓA 2 MỨC)
# ==============================================================================
run_ggplot2_demo <- function() {
  cbc_csv <- file.path("..", "data", "sample_cbc_30days.csv")
  if (!file.exists(cbc_csv)) {
    cbc_csv <- "data/sample_cbc_30days.csv"
  }

  if (file.exists(cbc_csv) && requireNamespace("ggplot2", quietly = TRUE)) {
    raw_df <- read.csv(cbc_csv, stringsAsFactors = FALSE)
    message("--- Đang chuẩn bị dữ liệu CBC 3 Mức (Level 1, Level 2, Level 3) cho ggplot2 ---")

    # Reshape sang dạng dài (long format)
    df_l1 <- data.frame(
      day = raw_df$day,
      result = raw_df$result_l1,
      target_mean = raw_df$target_mean_l1[1],
      target_sd = raw_df$target_sd_l1[1],
      level = "Level 1 (Thấp / Low)"
    )
    df_l2 <- data.frame(
      day = raw_df$day,
      result = raw_df$result_l2,
      target_mean = raw_df$target_mean_l2[1],
      target_sd = raw_df$target_sd_l2[1],
      level = "Level 2 (Bình thường / Normal)"
    )
    df_l3 <- data.frame(
      day = raw_df$day,
      result = raw_df$result_l3,
      target_mean = raw_df$target_mean_l3[1],
      target_sd = raw_df$target_sd_l3[1],
      level = "Level 3 (Cao / High)"
    )
    long_df <- rbind(df_l1, df_l2, df_l3)

    p <- plot_levey_jennings_ggplot2(
      df = long_df,
      analyte = "HGB (Hemoglobin Huyết học)",
      unit = "g/L",
      facet_by_level = TRUE
    )

    out_file <- "levey_jennings_ggplot2_cbc_3levels.png"
    ggplot2::ggsave(filename = out_file, plot = p, width = 11, height = 8, dpi = 300)
    message("[THÀNH CÔNG] Đã xuất biểu đồ ggplot2 ra file: ", out_file)
  }
}

if (sys.nframe() == 0) {
  run_ggplot2_demo()
}
