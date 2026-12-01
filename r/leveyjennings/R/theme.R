# Color theme presets and customization for Levey-Jennings charts

lj_theme <- function(preset = c("medical", "dark", "print", "teal", "contrast"),
                     bg = NULL,
                     text = NULL,
                     grid = NULL,
                     axis = NULL,
                     zone_safe = NULL,
                     zone_warn = NULL,
                     zone_reject = NULL,
                     mean_line = NULL,
                     sd1_line = NULL,
                     sd2_line = NULL,
                     sd3_line = NULL,
                     series_line = NULL,
                     point_ok = NULL,
                     point_warn = NULL,
                     point_reject = NULL) {
  preset <- match.arg(preset)

  presets <- list(
    medical = list(
      bg = "#FFFFFF",
      text = "#0F172A",
      grid = "#E2E8F0",
      axis = "#64748B",
      zone_safe = "#ECFDF5",
      zone_warn = "#FFFBEB",
      zone_reject = "#FEF2F2",
      mean_line = "#0F172A",
      sd1_line = "#94A3B8",
      sd2_line = "#F59E0B",
      sd3_line = "#EF4444",
      series_line = "#004AAD",
      point_ok = "#004AAD",
      point_warn = "#F59E0B",
      point_reject = "#EF4444"
    ),
    dark = list(
      bg = "#0F172A",
      text = "#F1F5F9",
      grid = "#1E293B",
      axis = "#94A3B8",
      zone_safe = "#064E3B",
      zone_warn = "#451A03",
      zone_reject = "#450A0A",
      mean_line = "#F8FAFC",
      sd1_line = "#475569",
      sd2_line = "#FBBF24",
      sd3_line = "#F87171",
      series_line = "#38BDF8",
      point_ok = "#38BDF8",
      point_warn = "#FBBF24",
      point_reject = "#FB7185"
    ),
    print = list(
      bg = "#FFFFFF",
      text = "#000000",
      grid = "#E5E7EB",
      axis = "#000000",
      zone_safe = "#FFFFFF",
      zone_warn = "#F3F4F6",
      zone_reject = "#E5E7EB",
      mean_line = "#000000",
      sd1_line = "#9CA3AF",
      sd2_line = "#4B5563",
      sd3_line = "#000000",
      series_line = "#111827",
      point_ok = "#111827",
      point_warn = "#6B7280",
      point_reject = "#000000"
    ),
    teal = list(
      bg = "#FFFFFF",
      text = "#134E4A",
      grid = "#CCFBF1",
      axis = "#0F766E",
      zone_safe = "#F0FDFA",
      zone_warn = "#FEFCE8",
      zone_reject = "#FFF1F2",
      mean_line = "#115E59",
      sd1_line = "#5EEAD4",
      sd2_line = "#EAB308",
      sd3_line = "#E11D48",
      series_line = "#0D9488",
      point_ok = "#0D9488",
      point_warn = "#D97706",
      point_reject = "#E11D48"
    ),
    contrast = list(
      bg = "#FFFFFF",
      text = "#111827",
      grid = "#D1D5DB",
      axis = "#111827",
      zone_safe = "#DBEAFE",
      zone_warn = "#FDE68A",
      zone_reject = "#FECACA",
      mean_line = "#1D4ED8",
      sd1_line = "#6B7280",
      sd2_line = "#D97706",
      sd3_line = "#DC2626",
      series_line = "#1E3A8A",
      point_ok = "#1D4ED8",
      point_warn = "#B45309",
      point_reject = "#B91C1C"
    )
  )

  pal <- presets[[preset]]
  overrides <- list(
    bg = bg,
    text = text,
    grid = grid,
    axis = axis,
    zone_safe = zone_safe,
    zone_warn = zone_warn,
    zone_reject = zone_reject,
    mean_line = mean_line,
    sd1_line = sd1_line,
    sd2_line = sd2_line,
    sd3_line = sd3_line,
    series_line = series_line,
    point_ok = point_ok,
    point_warn = point_warn,
    point_reject = point_reject
  )

  for (nm in names(overrides)) {
    if (!is.null(overrides[[nm]])) {
      pal[[nm]] <- as.character(overrides[[nm]])[1L]
    }
  }

  class(pal) <- c("lj_theme", "list")
  pal
}
