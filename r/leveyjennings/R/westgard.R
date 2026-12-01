# Westgard multi-rule evaluation, Six Sigma metrics, and Grubbs' outlier test

lj_evaluate <- function(values,
                        target_mean,
                        target_sd,
                        days = seq_along(values),
                        rules = c("1-2s", "1-3s", "2-2s", "R-4s", "4-1s", "10x")) {
  if (!is.numeric(values) || length(values) == 0L) {
    stop("'values' must be a non-empty numeric vector.", call. = FALSE)
  }
  if (!is.numeric(target_mean) || length(target_mean) != 1L || is.na(target_mean)) {
    stop("'target_mean' must be a single numeric value.", call. = FALSE)
  }
  if (!is.numeric(target_sd) || length(target_sd) != 1L || is.na(target_sd) || target_sd <= 0) {
    stop("'target_sd' must be a single positive numeric value.", call. = FALSE)
  }
  if (length(days) != length(values)) {
    stop("'days' and 'values' must have the same length.", call. = FALSE)
  }

  n <- length(values)
  z <- (values - target_mean) / target_sd
  status <- rep("PASS", n)
  violated <- rep("", n)

  valid_idx <- which(!is.na(z))
  if (length(valid_idx) > 0L) {
    for (pos in seq_along(valid_idx)) {
      i <- valid_idx[pos]
      zi <- z[i]
      found_reject <- character(0L)

      if ("1-3s" %in% rules && abs(zi) > 3) {
        found_reject <- c(found_reject, "1-3s")
      }

      if (pos >= 2L) {
        prev_i <- valid_idx[pos - 1L]
        z_prev <- z[prev_i]
        if ("2-2s" %in% rules && ((zi > 2 && z_prev > 2) || (zi < -2 && z_prev < -2))) {
          found_reject <- c(found_reject, "2-2s")
        }
        if ("R-4s" %in% rules && ((zi > 2 && z_prev < -2) || (zi < -2 && z_prev > 2) || abs(zi - z_prev) >= 4)) {
          found_reject <- c(found_reject, "R-4s")
        }
      }

      if ("4-1s" %in% rules && pos >= 4L) {
        w4 <- z[valid_idx[(pos - 3L):pos]]
        if (all(w4 > 1) || all(w4 < -1)) {
          found_reject <- c(found_reject, "4-1s")
        }
      }

      if ("10x" %in% rules && pos >= 10L) {
        w10 <- z[valid_idx[(pos - 9L):pos]]
        if (all(w10 > 0) || all(w10 < 0)) {
          found_reject <- c(found_reject, "10x")
        }
      }

      if (length(found_reject) > 0L) {
        status[i] <- "REJECT"
        violated[i] <- paste(unique(found_reject), collapse = ", ")
      } else if ("1-2s" %in% rules && abs(zi) > 2) {
        status[i] <- "WARNING"
        violated[i] <- "1-2s"
      }
    }
  }

  status[is.na(values)] <- "MISSING"

  data.frame(
    day = days,
    value = values,
    z_score = round(z, 3),
    status = status,
    rule = violated,
    stringsAsFactors = FALSE
  )
}


lj_evaluate_multilevel <- function(level1,
                                   level2,
                                   mean1,
                                   sd1,
                                   mean2,
                                   sd2,
                                   level3 = NULL,
                                   mean3 = NULL,
                                   sd3 = NULL,
                                   days = seq_along(level1)) {
  n <- length(level1)
  if (length(level2) != n || length(days) != n) {
    stop("'level1', 'level2', and 'days' must have the same length.", call. = FALSE)
  }
  if (sd1 <= 0 || sd2 <= 0) {
    stop("'sd1' and 'sd2' must be positive.", call. = FALSE)
  }

  has_l3 <- !is.null(level3)
  if (has_l3) {
    if (length(level3) != n || is.null(mean3) || is.null(sd3) || sd3 <= 0) {
      stop("When 'level3' is supplied, 'mean3' and positive 'sd3' must also be supplied.", call. = FALSE)
    }
  }

  z1 <- (level1 - mean1) / sd1
  z2 <- (level2 - mean2) / sd2
  z3 <- if (has_l3) (level3 - mean3) / sd3 else rep(NA_real_, n)

  status <- rep("PASS", n)
  rule <- rep("", n)

  for (i in seq_len(n)) {
    z_vec <- if (has_l3) c(z1[i], z2[i], z3[i]) else c(z1[i], z2[i])
    z_clean <- z_vec[!is.na(z_vec)]
    if (length(z_clean) == 0L) {
      status[i] <- "MISSING"
      next
    }

    rej <- character(0L)

    if (any(abs(z_clean) > 3)) {
      rej <- c(rej, "1-3s")
    }

    if (has_l3) {
      if (sum(z_clean > 2) >= 2L || sum(z_clean < -2) >= 2L) {
        rej <- c(rej, "2of3-2s")
      }
    } else {
      if (length(z_clean) == 2L && ((all(z_clean > 2)) || (all(z_clean < -2)))) {
        rej <- c(rej, "2-2s")
      }
    }

    if (i >= 2L) {
      if (!is.na(z1[i]) && !is.na(z1[i - 1L]) &&
          ((z1[i] > 2 && z1[i - 1L] > 2) || (z1[i] < -2 && z1[i - 1L] < -2))) {
        rej <- c(rej, "2-2s")
      }
      if (!is.na(z2[i]) && !is.na(z2[i - 1L]) &&
          ((z2[i] > 2 && z2[i - 1L] > 2) || (z2[i] < -2 && z2[i - 1L] < -2))) {
        rej <- c(rej, "2-2s")
      }
      if (has_l3 && !is.na(z3[i]) && !is.na(z3[i - 1L]) &&
          ((z3[i] > 2 && z3[i - 1L] > 2) || (z3[i] < -2 && z3[i - 1L] < -2))) {
        rej <- c(rej, "2-2s")
      }
    }

    if (length(z_clean) >= 2L && (max(z_clean) - min(z_clean) >= 4)) {
      rej <- c(rej, "R-4s")
    }

    if (i >= 4L) {
      if (all(!is.na(z1[(i - 3L):i])) && (all(z1[(i - 3L):i] > 1) || all(z1[(i - 3L):i] < -1))) {
        rej <- c(rej, "4-1s")
      }
      if (all(!is.na(z2[(i - 3L):i])) && (all(z2[(i - 3L):i] > 1) || all(z2[(i - 3L):i] < -1))) {
        rej <- c(rej, "4-1s")
      }
    }

    if (i >= 10L) {
      if (all(!is.na(z1[(i - 9L):i])) && (all(z1[(i - 9L):i] > 0) || all(z1[(i - 9L):i] < 0))) {
        rej <- c(rej, "10x")
      }
      if (all(!is.na(z2[(i - 9L):i])) && (all(z2[(i - 9L):i] > 0) || all(z2[(i - 9L):i] < 0))) {
        rej <- c(rej, "10x")
      }
    }

    if (length(rej) > 0L) {
      status[i] <- "REJECT"
      rule[i] <- paste(unique(rej), collapse = ", ")
    } else if (any(abs(z_clean) > 2)) {
      status[i] <- "WARNING"
      rule[i] <- "1-2s"
    }
  }

  out <- data.frame(
    day = days,
    level1 = level1,
    z1 = round(z1, 3),
    level2 = level2,
    z2 = round(z2, 3),
    stringsAsFactors = FALSE
  )
  if (has_l3) {
    out$level3 <- level3
    out$z3 <- round(z3, 3)
  }
  out$status <- status
  out$rule <- rule
  out
}


lj_sigma <- function(values, target_mean, tea_percent = 10.0) {
  clean <- values[!is.na(values)]
  if (!is.numeric(clean) || length(clean) < 2L) {
    stop("'values' must contain at least two non-missing numeric observations.", call. = FALSE)
  }
  if (!is.numeric(target_mean) || length(target_mean) != 1L || target_mean == 0) {
    stop("'target_mean' must be a single non-zero numeric value.", call. = FALSE)
  }
  if (!is.numeric(tea_percent) || length(tea_percent) != 1L || tea_percent <= 0) {
    stop("'tea_percent' must be a single positive numeric value.", call. = FALSE)
  }

  mean_obs <- mean(clean)
  sd_obs <- stats::sd(clean)
  cv_pct <- (sd_obs / abs(mean_obs)) * 100
  bias_pct <- (abs(mean_obs - target_mean) / abs(target_mean)) * 100
  sigma_val <- if (cv_pct > 0) (tea_percent - bias_pct) / cv_pct else Inf

  recommendation <- if (sigma_val >= 6) {
    ">= 6 Sigma (World Class): Single 1-3s rule required"
  } else if (sigma_val >= 5) {
    "5 to < 6 Sigma (Excellent): Apply 1-3s / 2-2s / R-4s"
  } else if (sigma_val >= 4) {
    "4 to < 5 Sigma (Good): Apply 1-3s / 2-2s / R-4s / 4-1s"
  } else {
    "< 4 Sigma (Marginal/Poor): Apply full Westgard multi-rules (1-3s / 2-2s / R-4s / 4-1s / 10x)"
  }

  list(
    n = length(clean),
    mean_observed = round(mean_obs, 4),
    sd_observed = round(sd_obs, 4),
    cv_percent = round(cv_pct, 3),
    bias_percent = round(bias_pct, 3),
    tea_percent = tea_percent,
    sigma = round(sigma_val, 2),
    recommendation = recommendation
  )
}


lj_grubbs <- function(values, alpha = 0.05) {
  clean_idx <- which(!is.na(values))
  x <- values[clean_idx]
  n <- length(x)
  if (!is.numeric(x) || n < 3L) {
    stop("At least 3 non-missing numeric observations are required for Grubbs' test.", call. = FALSE)
  }
  if (!is.numeric(alpha) || length(alpha) != 1L || alpha <= 0 || alpha >= 1) {
    stop("'alpha' must be strictly between 0 and 1.", call. = FALSE)
  }

  m <- mean(x)
  s <- stats::sd(x)
  if (s == 0) {
    return(list(
      n = n,
      statistic = 0,
      critical_value = NA_real_,
      alpha = alpha,
      is_outlier = FALSE,
      outlier_index = NA_integer_,
      outlier_value = NA_real_,
      clean_mean = m,
      clean_sd = 0
    ))
  }

  diffs <- abs(x - m)
  max_pos <- which.max(diffs)
  g_stat <- diffs[max_pos] / s

  t_crit <- stats::qt(1 - alpha / (2 * n), df = n - 2L)
  g_crit <- ((n - 1) / sqrt(n)) * sqrt((t_crit^2) / (n - 2 + t_crit^2))
  is_out <- g_stat > g_crit

  x_after <- if (is_out) x[-max_pos] else x

  list(
    n = n,
    statistic = round(g_stat, 4),
    critical_value = round(g_crit, 4),
    alpha = alpha,
    is_outlier = is_out,
    outlier_index = if (is_out) clean_idx[max_pos] else NA_integer_,
    outlier_value = if (is_out) x[max_pos] else NA_real_,
    clean_mean = round(mean(x_after), 4),
    clean_sd = round(stats::sd(x_after), 4)
  )
}
