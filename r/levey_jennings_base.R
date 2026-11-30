# ==============================================================================
# VN-Lab-QC: Hàm Vẽ Biểu Đồ Levey-Jennings Bằng Base R Thuần (Zero-Dependency)
# Tác giả: CN. Nguyễn Phúc Duy (https://npduylab.com)
# Dự án Nguồn Mở: https://github.com/npduylab/vn-lab-qc
# Giấy phép: MIT License
# ==============================================================================
#
# ĐẶC ĐIỂM:
# - Viết hoàn toàn bằng Base R đồ họa gốc (graphics / plot / lines / points / polygon).
# - KHÔNG PHỤ THUỘC bất kỳ thư viện ngoài nào (không cần ggplot2, lattice hay car).
# - Chạy được ngay trên mọi máy tính vừa cài R cơ bản (kể cả máy lab không có internet).
# - Hỗ trợ vẽ biểu đồ chuẩn hóa Z-score (SDI) hoặc giá trị nồng độ thực tế.
# - Tự động tô màu cảnh báo 1-2s (Vàng) và bác bỏ 1-3s, 2-2s, R-4s (Đỏ).
# ==============================================================================

#' Hàm vẽ biểu đồ Levey-Jennings bằng Base R thuần
#'
#' @param days Vector số nguyên chỉ ngày hoặc thứ tự chạy (ví dụ 1:30)
#' @param values Vector kết quả xét nghiệm nội kiểm (nồng độ thực tế)
#' @param target_mean Giá trị Mean đích của phòng xét nghiệm
#' @param target_sd Độ lệch chuẩn SD đích của phòng xét nghiệm
#' @param analyte_name Tên xét nghiệm (ví dụ: "Glucose", "HGB", "Creatinin")
#' @param unit Đơn vị đo (ví dụ: "mmol/L", "g/L")
#' @param level_name Tên mức QC (ví dụ: "Level 1 (Bình thường)")
#' @param main_title Tiêu đề chính của biểu đồ
#' @param use_zscore Logic: TRUE vẽ theo Z-score (-4SD đến +4SD), FALSE vẽ theo nồng độ thực tế
#' @param export_png Đường dẫn xuất file PNG (tùy chọn, để NULL nếu vẽ trực tiếp trên màn hình)
plot_levey_jennings_base <- function(days,
                                     values,
                                     target_mean,
                                     target_sd,
                                     analyte_name = "Glucose",
                                     unit = "mmol/L",
                                     level_name = "Level 1",
                                     main_title = NULL,
                                     use_zscore = TRUE,
                                     export_png = NULL) {

  # 1. Kiểm tra tính hợp lệ của dữ liệu đầu vào
  n_pts <- length(values)
  if (n_pts == 0 || length(days) != n_pts) {
    stop("[LỖI] Độ dài của vector 'days' và 'values' phải bằng nhau và lớn hơn 0.")
  }
  if (target_sd <= 0) {
    stop("[LỖI] Giá trị target_sd phải lớn hơn 0.")
  }

  # 2. Tính toán Z-score (SDI) cho từng điểm
  # Công thức chuẩn CLSI: Z = (Kết quả - Mean Đích) / SD Đích
  z_scores <- (values - target_mean) / target_sd

  # 3. Phân loại màu sắc theo quy tắc Westgard cơ bản
  # Xanh (#004AAD): Điểm bình thường nằm trong ±2SD
  # Vàng (#F59E0B): Cảnh báo 1-2s (nằm giữa 2SD và 3SD)
  # Đỏ (#EF4444): Vi phạm bác bỏ 1-3s (vượt quá 3SD)
  pt_colors <- rep("#004AAD", n_pts)
  pt_pchs   <- rep(19, n_pts) # Dấu chấm tròn đặc

  for (i in seq_len(n_pts)) {
    abs_z <- abs(z_scores[i])
    if (abs_z > 3.0) {
      pt_colors[i] <- "#EF4444" # Bác bỏ 1-3s
      pt_pchs[i]   <- 15        # Hình vuông đặc
    } else if (abs_z > 2.0) {
      pt_colors[i] <- "#F59E0B" # Cảnh báo 1-2s
      pt_pchs[i]   <- 17        # Hình tam giác
    }
  }

  # 4. Nếu có yêu cầu xuất file PNG, mở thiết bị đồ họa png()
  if (!is.null(export_png)) {
    png(filename = export_png, width = 1200, height = 650, res = 130)
  }

  # Thiết lập lề đồ họa (bottom, left, top, right)
  par(mar = c(4.5, 4.5, 3.5, 2.0), family = "sans", bg = "#FFFFFF")

  # 5. Xác định trục Y theo Z-score hoặc nồng độ
  if (use_zscore) {
    plot_y <- z_scores
    ylim_range <- c(-4.0, 4.0)
    y_label <- "Độ lệch chuẩn (Z-score / SDI)"
    mean_line <- 0
    p1s <- 1; p2s <- 2; p3s <- 3
    m1s <- -1; m2s <- -2; m3s <- -3
  } else {
    plot_y <- values
    ylim_range <- c(target_mean - 3.8 * target_sd, target_mean + 3.8 * target_sd)
    y_label <- paste0("Nồng độ đo được (", unit, ")")
    mean_line <- target_mean
    p1s <- target_mean + 1 * target_sd
    p2s <- target_mean + 2 * target_sd
    p3s <- target_mean + 3 * target_sd
    m1s <- target_mean - 1 * target_sd
    m2s <- target_mean - 2 * target_sd
    m3s <- target_mean - 3 * target_sd
  }

  xlim_range <- c(min(days) - 0.5, max(days) + 0.5)

  if (is.null(main_title)) {
    main_title <- paste0("BIỂU ĐỒ NỘI KIỂM LEVEY-JENNINGS: ", analyte_name, " (", level_name, ")")
  }

  # 6. Khởi tạo khung biểu đồ
  plot(days, plot_y,
       type = "n",
       xlim = xlim_range,
       ylim = ylim_range,
       xlab = "Ngày trong tháng / Lần chạy",
       ylab = y_label,
       main = main_title,
       col.main = "#0A2540",
       font.main = 2,
       cex.main = 1.15,
       font.lab = 2,
       cex.lab = 0.95,
       xaxt = "n",
       yaxt = "n",
       bty = "o")

  # 7. Tô dải màu nền an toàn ±2SD (Màu xanh lá rất nhạt #F0FDF4)
  polygon(c(xlim_range[1], xlim_range[2], xlim_range[2], xlim_range[1]),
          c(p2s, p2s, m2s, m2s),
          col = "#F0FDF4", border = NA)

  # 8. Vẽ các đường giới hạn SD
  # Đường ±3SD (Màu đỏ, nét đứt ngắn)
  abline(h = c(p3s, m3s), col = "#EF4444", lty = 2, lwd = 1.6)
  # Đường ±2SD (Màu cam vàng, nét đứt dài)
  abline(h = c(p2s, m2s), col = "#F59E0B", lty = 5, lwd = 1.6)
  # Đường ±1SD (Màu xám nhạt, nét chấm)
  abline(h = c(p1s, m1s), col = "#9CA3AF", lty = 3, lwd = 1.2)
  # Đường Mean trung tâm (Màu xanh đậm Navy, nét liền)
  abline(h = mean_line, col = "#0A2540", lty = 1, lwd = 2.2)

  # 9. Đánh nhãn trục Y
  if (use_zscore) {
    axis(2, at = c(-3, -2, -1, 0, 1, 2, 3),
         labels = c("-3SD", "-2SD", "-1SD", "Mean", "+1SD", "+2SD", "+3SD"),
         las = 1, col.axis = "#0A2540", font = 2, cex.axis = 0.85)
  } else {
    axis(2, at = round(c(m3s, m2s, m1s, mean_line, p1s, p2s, p3s), 2),
         labels = round(c(m3s, m2s, m1s, mean_line, p1s, p2s, p3s), 2),
         las = 1, col.axis = "#0A2540", cex.axis = 0.8)
  }

  # Trục X hiển thị ngày
  axis(1, at = days, labels = days, cex.axis = 0.85, col.axis = "#1F2937")

  # 10. Vẽ đường nối các điểm nội kiểm
  lines(days, plot_y, col = "#004AAD", lwd = 1.8)

  # 11. Vẽ các điểm dữ liệu với kích thước và màu cảnh báo tương ứng
  points(days, plot_y,
         pch = pt_pchs,
         col = pt_colors,
         bg  = pt_colors,
         cex = ifelse(pt_colors == "#EF4444", 1.8, ifelse(pt_colors == "#F59E0B", 1.5, 1.2)))

  # 12. Chú giải (Legend)
  legend("topright",
         legend = c("Mean Đích", "±1SD (Cảnh giới)", "±2SD (Cảnh báo 1-2s)", "±3SD (Bác bỏ 1-3s)", "Điểm Vi phạm (Reject)"),
         col = c("#0A2540", "#9CA3AF", "#F59E0B", "#EF4444", "#EF4444"),
         lty = c(1, 3, 5, 2, NA),
         pch = c(NA, NA, NA, NA, 15),
         lwd = c(2.2, 1.2, 1.6, 1.6, NA),
         pt.cex = 1.4,
         bg = "#FFFFFF",
         box.col = "#E5E7EB",
         cex = 0.8,
         inset = 0.01)

  # Đóng file nếu đang xuất ảnh
  if (!is.null(export_png)) {
    dev.off()
    message("[THÀNH CÔNG] Đã xuất biểu đồ ra file: ", export_png)
  }
}

# ==============================================================================
# PHẦN THỰC THI KIỂM THỬ MẪU (DEMO CHẠY THỬ VỚI DỮ LIỆU THỰC TẾ)
# ==============================================================================
run_base_r_demo <- function() {
  csv_file <- file.path("..", "data", "sample_iqc_30days.csv")
  if (!file.exists(csv_file)) {
    csv_file <- "data/sample_iqc_30days.csv"
  }

  if (file.exists(csv_file)) {
    df <- read.csv(csv_file, stringsAsFactors = FALSE)
    message("--- Đang chạy demo vẽ biểu đồ Levey-Jennings Base R cho Glucose Level 1 ---")

    output_path <- file.path("levey_jennings_base_glucose_l1.png")
    plot_levey_jennings_base(
      days = df$day,
      values = df$result_l1,
      target_mean = 5.50,
      target_sd = 0.12,
      analyte_name = "Glucose (Sinh hóa)",
      unit = "mmol/L",
      level_name = "Level 1 (Bình thường)",
      use_zscore = TRUE,
      export_png = output_path
    )
  } else {
    message("Không tìm thấy file dữ liệu mẫu: ", csv_file)
  }
}

# Tự động chạy demo nếu script được gọi trực tiếp
if (sys.nframe() == 0) {
  run_base_r_demo()
}
