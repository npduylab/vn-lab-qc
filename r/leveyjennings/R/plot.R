# Base R and ggplot2 visualization functions for Levey-Jennings control charts

lj_plot <- function(values,
                    target_mean,
                    target_sd,
                    days = seq_along(values),
                    title = "Levey-Jennings Quality Control Chart",
                    subtitle = NULL,
                    xlab = "Analytical Run / Day",
                    ylab = NULL,
                    unit = "",
                    line_style = c("solid", "dashed", "step", "points"),
                    point_cex = 1.25,
                    show_zones = TRUE,
                    show_values = FALSE,
                    westgard = TRUE,
                    use_zscore = FALSE,
                    colors = lj_theme("medical"),
                    export_png = NULL,
                    width = 1100,
                    height = 560,
                    res = 130) {
  line_style <- match.arg(line_style)
  eval_df <- lj_evaluate(values = values, target_mean = target_mean, target_sd = target_sd, days = days)

  if (!inherits(colors, "lj_theme") && is.list(colors)) {
    base_pal <- lj_theme("medical")
    for (nm in intersect(names(base_pal), names(colors))) {
      base_pal[[nm]] <- colors[[nm]]
    }
    colors <- base_pal
  }

  if (!is.null(export_png)) {
    grDevices::png(filename = export_png, width = width, height = height, res = res)
    on.exit(grDevices::dev.off(), add = TRUE)
  } else {
    oldpar <- graphics::par(no.readonly = TRUE)
    on.exit(graphics::par(oldpar), add = TRUE)
  }

  graphics::par(
    mar = c(4.6, 5.8, if (is.null(subtitle)) 3.2 else 4.0, 2.0),
    bg = colors$bg,
    col.axis = colors$text,
    col.lab = colors$text,
    col.main = colors$text
  )

  if (use_zscore) {
    plot_y <- eval_df$z_score
    ylim_range <- c(-3.6, 3.6)
    y_ticks <- -3:3
    y_labels <- c("-3SD", "-2SD", "-1SD", "Mean", "+1SD", "+2SD", "+3SD")
    default_ylab <- "Standard Deviation Index (Z-score)"
  } else {
    plot_y <- eval_df$value
    ylim_range <- c(target_mean - 3.6 * target_sd, target_mean + 3.6 * target_sd)
    y_ticks <- target_mean + (-3:3) * target_sd
    y_labels <- sprintf("%.2f (%s)", y_ticks, c("-3SD", "-2SD", "-1SD", "Mean", "+1SD", "+2SD", "+3SD"))
    default_ylab <- if (nzchar(unit)) paste0("Concentration (", unit, ")") else "Measured Value"
  }

  if (is.null(ylab)) {
    ylab <- default_ylab
  }

  xlim_range <- c(min(days, na.rm = TRUE) - 0.5, max(days, na.rm = TRUE) + 0.5)

  graphics::plot(
    days, plot_y,
    type = "n",
    xlim = xlim_range,
    ylim = ylim_range,
    xlab = xlab,
    ylab = ylab,
    main = title,
    font.main = 2,
    font.lab = 2,
    xaxt = "n",
    yaxt = "n",
    bty = "n"
  )

  if (!is.null(subtitle) && nzchar(subtitle)) {
    graphics::mtext(subtitle, side = 3, line = 0.35, cex = 0.88, col = colors$axis)
  }

  y_level <- function(mult) {
    if (use_zscore) mult else target_mean + mult * target_sd
  }

  if (show_zones) {
    x_poly <- c(xlim_range[1L], xlim_range[2L], xlim_range[2L], xlim_range[1L])
    graphics::polygon(x_poly, c(y_level(3.6), y_level(3.6), y_level(3), y_level(3)),
                      col = colors$zone_reject, border = NA)
    graphics::polygon(x_poly, c(y_level(3), y_level(3), y_level(2), y_level(2)),
                      col = colors$zone_warn, border = NA)
    graphics::polygon(x_poly, c(y_level(2), y_level(2), y_level(-2), y_level(-2)),
                      col = colors$zone_safe, border = NA)
    graphics::polygon(x_poly, c(y_level(-2), y_level(-2), y_level(-3), y_level(-3)),
                      col = colors$zone_warn, border = NA)
    graphics::polygon(x_poly, c(y_level(-3), y_level(-3), y_level(-3.6), y_level(-3.6)),
                      col = colors$zone_reject, border = NA)
  }

  for (dx in days) {
    graphics::abline(v = dx, col = colors$grid, lwd = 0.8)
  }

  graphics::abline(h = c(y_level(-3), y_level(3)), col = colors$sd3_line, lty = 2, lwd = 1.6)
  graphics::abline(h = c(y_level(-2), y_level(2)), col = colors$sd2_line, lty = 5, lwd = 1.5)
  graphics::abline(h = c(y_level(-1), y_level(1)), col = colors$sd1_line, lty = 3, lwd = 1.1)
  graphics::abline(h = y_level(0), col = colors$mean_line, lty = 1, lwd = 2.1)

  graphics::box(col = colors$axis, lwd = 1.1)
  graphics::axis(1, at = days, labels = days, cex.axis = 0.85, col = colors$axis, col.axis = colors$text)
  graphics::axis(2, at = y_ticks, labels = y_labels, las = 1, cex.axis = 0.82, col = colors$axis, col.axis = colors$text)

  valid <- !is.na(plot_y)
  if (sum(valid) >= 2L && line_style != "points") {
    lty_val <- if (line_style == "dashed") 2 else 1
    type_val <- if (line_style == "step") "s" else "l"
    graphics::lines(days[valid], plot_y[valid], type = type_val, col = colors$series_line, lwd = 2.2, lty = lty_val)
  }

  pt_cols <- rep(colors$point_ok, nrow(eval_df))
  pt_pchs <- rep(21, nrow(eval_df))
  if (westgard) {
    pt_cols[eval_df$status == "WARNING"] <- colors$point_warn
    pt_pchs[eval_df$status == "WARNING"] <- 24
    pt_cols[eval_df$status == "REJECT"] <- colors$point_reject
    pt_pchs[eval_df$status == "REJECT"] <- 22
  }

  if (any(valid)) {
    graphics::points(
      days[valid], plot_y[valid],
      pch = pt_pchs[valid],
      bg = pt_cols[valid],
      col = colors$bg,
      lwd = 1.5,
      cex = point_cex
    )
    if (show_values) {
      graphics::text(
        days[valid], plot_y[valid],
        labels = round(eval_df$value[valid], 2),
        pos = 3,
        cex = 0.72,
        col = colors$text,
        font = 2
      )
    }
  }

  graphics::legend(
    "topright",
    legend = c("Pass", "Warning (1-2s)", "Reject"),
    pt.bg = c(colors$point_ok, colors$point_warn, colors$point_reject),
    col = colors$bg,
    pch = c(21, 24, 22),
    pt.cex = 1.15,
    horiz = TRUE,
    bg = colors$bg,
    box.col = colors$grid,
    text.col = colors$text,
    cex = 0.78,
    inset = 0.01
  )

  invisible(eval_df)
}


lj_ggplot <- function(values,
                      target_mean,
                      target_sd,
                      days = seq_along(values),
                      title = "Levey-Jennings Quality Control Chart",
                      subtitle = NULL,
                      xlab = "Analytical Run / Day",
                      ylab = NULL,
                      unit = "",
                      line_style = c("solid", "dashed", "step", "points"),
                      point_size = 3.2,
                      show_zones = TRUE,
                      westgard = TRUE,
                      use_zscore = FALSE,
                      colors = lj_theme("medical")) {
  if (!requireNamespace("ggplot2", quietly = TRUE)) {
    stop("Package 'ggplot2' is required for 'lj_ggplot()'. Install it with install.packages('ggplot2').",
         call. = FALSE)
  }

  line_style <- match.arg(line_style)
  day <- plot_val <- status <- NULL

  eval_df <- lj_evaluate(values = values, target_mean = target_mean, target_sd = target_sd, days = days)
  eval_df$plot_val <- if (use_zscore) eval_df$z_score else eval_df$value
  if (!westgard) {
    eval_df$status[!is.na(eval_df$value)] <- "PASS"
  }
  eval_df$status <- factor(eval_df$status, levels = c("PASS", "WARNING", "REJECT", "MISSING"))
  plot_df <- eval_df[!is.na(eval_df$plot_val), , drop = FALSE]

  y_level <- function(mult) {
    if (use_zscore) mult else target_mean + mult * target_sd
  }

  if (is.null(ylab)) {
    ylab <- if (use_zscore) {
      "Standard Deviation Index (Z-score)"
    } else if (nzchar(unit)) {
      paste0("Concentration (", unit, ")")
    } else {
      "Measured Value"
    }
  }

  y_breaks <- y_level(-3:3)
  y_labels <- if (use_zscore) {
    c("-3SD", "-2SD", "-1SD", "Mean", "+1SD", "+2SD", "+3SD")
  } else {
    sprintf("%.2f (%s)", y_breaks, c("-3SD", "-2SD", "-1SD", "Mean", "+1SD", "+2SD", "+3SD"))
  }

  p <- ggplot2::ggplot(plot_df, ggplot2::aes(x = day, y = plot_val))

  if (show_zones) {
    p <- p +
      ggplot2::annotate("rect", xmin = -Inf, xmax = Inf, ymin = y_level(-2), ymax = y_level(2), fill = colors$zone_safe) +
      ggplot2::annotate("rect", xmin = -Inf, xmax = Inf, ymin = y_level(2), ymax = y_level(3), fill = colors$zone_warn) +
      ggplot2::annotate("rect", xmin = -Inf, xmax = Inf, ymin = y_level(-3), ymax = y_level(-2), fill = colors$zone_warn) +
      ggplot2::annotate("rect", xmin = -Inf, xmax = Inf, ymin = y_level(3), ymax = y_level(3.6), fill = colors$zone_reject) +
      ggplot2::annotate("rect", xmin = -Inf, xmax = Inf, ymin = y_level(-3.6), ymax = y_level(-3), fill = colors$zone_reject)
  }

  p <- p +
    ggplot2::geom_hline(yintercept = y_level(0), color = colors$mean_line, linewidth = 0.95) +
    ggplot2::geom_hline(yintercept = c(y_level(-1), y_level(1)), color = colors$sd1_line, linetype = "dotted", linewidth = 0.6) +
    ggplot2::geom_hline(yintercept = c(y_level(-2), y_level(2)), color = colors$sd2_line, linetype = "dashed", linewidth = 0.75) +
    ggplot2::geom_hline(yintercept = c(y_level(-3), y_level(3)), color = colors$sd3_line, linetype = "dashed", linewidth = 0.85)

  if (nrow(plot_df) >= 2L && line_style != "points") {
    if (line_style == "step") {
      p <- p + ggplot2::geom_step(color = colors$series_line, linewidth = 0.9)
    } else {
      p <- p + ggplot2::geom_line(
        color = colors$series_line,
        linewidth = 0.9,
        linetype = if (line_style == "dashed") "dashed" else "solid"
      )
    }
  }

  p <- p +
    ggplot2::geom_point(ggplot2::aes(color = status), size = point_size) +
    ggplot2::scale_color_manual(
      name = "QC Status",
      values = c(
        "PASS" = colors$point_ok,
        "WARNING" = colors$point_warn,
        "REJECT" = colors$point_reject
      ),
      drop = TRUE
    ) +
    ggplot2::scale_x_continuous(breaks = days) +
    ggplot2::scale_y_continuous(
      limits = c(y_level(-3.6), y_level(3.6)),
      breaks = y_breaks,
      labels = y_labels
    ) +
    ggplot2::labs(
      title = title,
      subtitle = subtitle,
      x = xlab,
      y = ylab
    ) +
    ggplot2::theme_minimal(base_size = 11) +
    ggplot2::theme(
      plot.background = ggplot2::element_rect(fill = colors$bg, color = NA),
      panel.background = ggplot2::element_rect(fill = colors$bg, color = NA),
      panel.grid.major.x = ggplot2::element_line(color = colors$grid, linewidth = 0.5),
      panel.grid.major.y = ggplot2::element_blank(),
      panel.grid.minor = ggplot2::element_blank(),
      text = ggplot2::element_text(color = colors$text),
      axis.text = ggplot2::element_text(color = colors$text),
      plot.title = ggplot2::element_text(face = "bold", hjust = 0.5),
      plot.subtitle = ggplot2::element_text(hjust = 0.5, color = colors$axis),
      legend.position = "top"
    )

  p
}
