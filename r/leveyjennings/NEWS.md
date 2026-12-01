# leveyjennings 0.1.0

* Initial CRAN release.
* Added `lj_evaluate()` and `lj_evaluate_multilevel()` for single-level, dual-level clinical chemistry, and tri-level hematology Westgard multi-rule quality control evaluation (`1-2s`, `1-3s`, `2-2s`, `2of3-2s`, `R-4s`, `4-1s`, `10x`).
* Added `lj_sigma()` to compute observed Mean, SD, CV%, Bias%, and Six Sigma quality metrics with rule selection guidance.
* Added `lj_grubbs()` for two-sided Grubbs' outlier screening during initial control limit establishment.
* Added `lj_theme()`, `lj_plot()`, and `lj_ggplot()` for customizable Levey-Jennings control charts in base R and `ggplot2`.
