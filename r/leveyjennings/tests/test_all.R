library(leveyjennings)

# 1. Test lj_theme()
pal <- lj_theme("medical", series_line = "#123456")
stopifnot(inherits(pal, "lj_theme"))
stopifnot(pal$series_line == "#123456")
stopifnot(lj_theme("dark")$bg == "#0F172A")

# 2. Test lj_evaluate()
vals <- c(5.50, 5.76, 5.92, 5.75, 5.78, 5.51, NA)
ev <- lj_evaluate(vals, target_mean = 5.50, target_sd = 0.12)
stopifnot(nrow(ev) == 7L)
stopifnot(ev$status[1L] == "PASS")
stopifnot(ev$status[2L] == "WARNING" && ev$rule[2L] == "1-2s")
stopifnot(ev$status[3L] == "REJECT" && grepl("1-3s", ev$rule[3L]))
stopifnot(ev$status[5L] == "REJECT" && grepl("2-2s", ev$rule[5L]))
stopifnot(ev$status[7L] == "MISSING")

# 3. Test lj_evaluate_multilevel() (2-level and 3-level)
l1 <- c(5.50, 5.76, 5.51)
l2 <- c(14.20, 13.55, 14.22)
ev2 <- lj_evaluate_multilevel(l1, l2, mean1 = 5.50, sd1 = 0.12, mean2 = 14.20, sd2 = 0.30)
stopifnot(ev2$status[2L] == "REJECT" && grepl("R-4s", ev2$rule[2L]))

c1 <- c(8.20, 8.60)
c2 <- c(13.50, 14.06)
c3 <- c(18.00, 18.05)
ev3 <- lj_evaluate_multilevel(c1, c2, 8.20, 0.18, 13.50, 0.25, level3 = c3, mean3 = 18.00, sd3 = 0.35)
stopifnot(ev3$status[2L] == "REJECT" && grepl("2of3-2s", ev3$rule[2L]))

# 4. Test lj_sigma()
sig <- lj_sigma(c(5.51, 5.49, 5.50, 5.52, 5.48, 5.50), target_mean = 5.50, tea_percent = 10)
stopifnot(is.list(sig) && sig$sigma > 6)

# 5. Test lj_grubbs()
gb <- lj_grubbs(c(5.50, 5.49, 5.51, 5.52, 5.48, 5.50, 5.49, 6.80, 5.51, 5.50))
stopifnot(isTRUE(gb$is_outlier) && gb$outlier_index == 8L)

# 6. Test lj_plot() exporting to temporary file (CRAN safe)
tmp_png <- tempfile(fileext = ".png")
res_plot <- lj_plot(
  values = c(5.52, 5.48, 5.77, 5.91, 5.50),
  target_mean = 5.50,
  target_sd = 0.12,
  unit = "mmol/L",
  export_png = tmp_png
)
stopifnot(file.exists(tmp_png))
stopifnot(is.data.frame(res_plot) && nrow(res_plot) == 5L)

# 7. Test lj_ggplot() when ggplot2 is installed
if (requireNamespace("ggplot2", quietly = TRUE)) {
  p <- lj_ggplot(c(5.52, 5.48, 5.77, 5.91, 5.50), target_mean = 5.50, target_sd = 0.12)
  stopifnot(inherits(p, "ggplot"))
}
