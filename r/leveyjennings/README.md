# leveyjennings: Levey-Jennings Quality Control Charts and Westgard Rules

[![R-CMD-check](https://github.com/npduylab/leveyjennings/actions/workflows/R-CMD-check.yaml/badge.svg)](https://github.com/npduylab/leveyjennings/actions/workflows/R-CMD-check.yaml)
[![leveyjennings status badge](https://npduylab.r-universe.dev/badges/leveyjennings)](https://npduylab.r-universe.dev/leveyjennings)

**`leveyjennings`** provides clinical laboratory statistical quality control (IQC) tools in R:
- **Zero-dependency Base R Levey-Jennings charts** (`lj_plot()`) and **publication-ready `ggplot2` charts** (`lj_ggplot()`) with full 15-element color customization (`lj_theme()`).
- **Single-level, dual-level clinical chemistry, and tri-level hematology Westgard multi-rule evaluation** (`lj_evaluate()`, `lj_evaluate_multilevel()`): `1-2s`, `1-3s`, `2-2s`, `2of3-2s`, `R-4s`, `4-1s`, `10x`.
- **Analytical Six Sigma metrics** (`lj_sigma()`) and **two-sided Grubbs' outlier screening** (`lj_grubbs()`).

Interactive Web Playground: <https://npduylab.com/qc/demo/>

## Installation

Install from CRAN (once accepted):

```r
install.packages("leveyjennings")
```

Or install immediately from **R-universe** (binaries for Windows, macOS, and Linux — no `devtools` needed):

```r
install.packages("leveyjennings", repos = c("https://npduylab.r-universe.dev", "https://cloud.r-project.org"))
```

Or from GitHub:

```r
# install.packages("remotes")
remotes::install_github("npduylab/leveyjennings")
```

## Quick Start

```r
library(leveyjennings)

vals <- c(5.52, 5.47, 5.56, 5.44, 5.51, 5.77, 5.53, 5.48, 5.46, 5.91, 5.52, 5.49, 5.76, 5.78, 5.51)

# 1. Evaluate Westgard rules
lj_evaluate(vals, target_mean = 5.50, target_sd = 0.12)

# 2. Plot customizable Levey-Jennings chart (Base R)
lj_plot(
  values = vals,
  target_mean = 5.50,
  target_sd = 0.12,
  title = "Glucose Control - Level 1 (Normal)",
  subtitle = "Analyzer Cobas c501 | Lot 45821",
  unit = "mmol/L",
  colors = lj_theme("medical")
)

# 3. Compute Six Sigma performance
lj_sigma(vals, target_mean = 5.50, tea_percent = 10.0)
```

## License

MIT © Phuc Duy Nguyen (<https://npduylab.com>)
