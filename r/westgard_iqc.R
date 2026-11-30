# ==============================================================================
# VN-Lab-QC: Bộ hàm R Phân tích Nội kiểm Chất lượng Xét nghiệm & Westgard Sigma
# Tác giả: CN. Nguyễn Phúc Duy (https://npduylab.com)
# Kho mã nguồn: https://github.com/npduylab/vn-lab-qc
# ==============================================================================

#' Tính chỉ số Six Sigma và khuyến nghị quy tắc Westgard Sigma
#'
#' @param values Vector kết quả nội kiểm thực tế
#' @param target_mean Giá trị Mean đích
#' @param tea_percent Tổng sai số cho phép TEa (%)
#' @return Danh sách chứa Mean, SD, CV%, Bias%, Sigma và Quy tắc khuyến nghị
calc_westgard_sigma <- function(values, target_mean, tea_percent = 10.0) {
  mean_obs <- mean(values, na.rm = TRUE)
  sd_obs <- sd(values, na.rm = TRUE)
  cv_pct <- (sd_obs / mean_obs) * 100
  bias_pct <- (abs(mean_obs - target_mean) / target_mean) * 100
  sigma_val <- (tea_percent - bias_pct) / cv_pct

  advice <- ifelse(
    sigma_val >= 6, ">= 6 Sigma: Chỉ dùng quy tắc 1-3s",
    ifelse(
      sigma_val >= 5, "5-6 Sigma: Dùng 1-3s / 2-2s / R-4s",
      ifelse(
        sigma_val >= 4, "4-5 Sigma: Dùng 1-3s / 2-2s / R-4s / 4-1s",
        "< 4 Sigma: Áp dụng Full Westgard (1-3s / 2-2s / R-4s / 4-1s / 10x)"
      )
    )
  )

  list(
    mean_observed = round(mean_obs, 3),
    sd_observed = round(sd_obs, 3),
    cv_percent = round(cv_pct, 2),
    bias_percent = round(bias_pct, 2),
    sigma = round(sigma_val, 2),
    recommendation = advice
  )
}

#' Đánh giá quy tắc Westgard trên bảng dữ liệu nội kiểm 2 mức (Level 1 & Level 2)
#'
#' @param df Data.frame chứa cột day, date, result_l1, result_l2
#' @param mean_l1 Mean đích mức 1
#' @param sd_l1 SD đích mức 1
#' @param mean_l2 Mean đích mức 2
#' @param sd_l2 SD đích mức 2
#' @return Data.frame kèm Z-score và trạng thái vi phạm Westgard
evaluate_westgard_df <- function(df, mean_l1, sd_l1, mean_l2, sd_l2) {
  df$z_l1 <- round((df$result_l1 - mean_l1) / sd_l1, 2)
  df$z_l2 <- round((df$result_l2 - mean_l2) / sd_l2, 2)
  n <- nrow(df)
  df$status <- "PASS"
  df$rules <- ""

  for (i in seq_len(n)) {
    r_list <- c()
    z1 <- df$z_l1[i]
    z2 <- df$z_l2[i]

    if (abs(z1) > 3 || abs(z2) > 3) r_list <- c(r_list, "1-3s")
    if ((z1 > 2 && z2 > 2) || (z1 < -2 && z2 < -2)) r_list <- c(r_list, "2-2s")
    if (i > 1) {
      if ((z1 > 2 && df$z_l1[i - 1] > 2) || (z1 < -2 && df$z_l1[i - 1] < -2) ||
          (z2 > 2 && df$z_l2[i - 1] > 2) || (z2 < -2 && df$z_l2[i - 1] < -2)) {
        r_list <- unique(c(r_list, "2-2s"))
      }
      if (abs(z1 - df$z_l1[i - 1]) >= 4 || abs(z2 - df$z_l2[i - 1]) >= 4) {
        r_list <- unique(c(r_list, "R-4s"))
      }
    }
    if ((z1 > 2 && z2 < -2) || (z1 < -2 && z2 > 2) || abs(z1 - z2) >= 4) {
      r_list <- unique(c(r_list, "R-4s"))
    }
    if (i >= 4) {
      w1 <- df$z_l1[(i - 3):i]
      w2 <- df$z_l2[(i - 3):i]
      if (all(w1 > 1) || all(w1 < -1) || all(w2 > 1) || all(w2 < -1)) {
        r_list <- c(r_list, "4-1s")
      }
    }
    if (i >= 10) {
      t1 <- df$z_l1[(i - 9):i]
      t2 <- df$z_l2[(i - 9):i]
      if (all(t1 > 0) || all(t1 < 0) || all(t2 > 0) || all(t2 < 0)) {
        r_list <- c(r_list, "10x")
      }
    }

    if (length(r_list) > 0) {
      df$status[i] <- "REJECT"
      df$rules[i] <- paste(r_list, collapse = ", ")
    } else if (abs(z1) > 2 || abs(z2) > 2) {
      df$status[i] <- "WARN"
      df$rules[i] <- "1-2s"
    }
  }
  return(df)
}
