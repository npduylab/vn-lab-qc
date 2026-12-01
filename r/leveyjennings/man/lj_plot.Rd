\name{lj_plot}
\alias{lj_plot}
\title{Plot a Customizable Levey-Jennings Chart Using Base R Graphics}
\description{
Draws a Levey-Jennings statistical quality control chart using zero-dependency
base R graphics, with full control over colors, titles, control zones, line
styles, and Westgard rule highlighting.
}
\usage{
lj_plot(
  values,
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
  res = 130
)
}
\arguments{
  \item{values}{Numeric vector of quality control measurements.}
  \item{target_mean}{Target mean value.}
  \item{target_sd}{Positive target standard deviation.}
  \item{days}{Numeric or integer vector of analytical run/day identifiers.}
  \item{title}{Main chart title.}
  \item{subtitle}{Optional chart subtitle (e.g., instrument and lot number).}
  \item{xlab}{X-axis label.}
  \item{ylab}{Optional Y-axis label. Automatically generated when \code{NULL}.}
  \item{unit}{Measurement unit string (e.g., \code{"mmol/L"}).}
  \item{line_style}{Connective line style: \code{"solid"}, \code{"dashed"},
    \code{"step"}, or \code{"points"}.}
  \item{point_cex}{Point symbol expansion factor.}
  \item{show_zones}{Logical; if \code{TRUE}, shades control zones.}
  \item{show_values}{Logical; if \code{TRUE}, prints numeric values above points.}
  \item{westgard}{Logical; if \code{TRUE}, highlights warning and rejected runs.}
  \item{use_zscore}{Logical; if \code{TRUE}, plots Z-scores instead of raw
    concentration units.}
  \item{colors}{A color theme created by \code{\link{lj_theme}} or a named list.}
  \item{export_png}{Optional file path to save the chart as a PNG image.}
  \item{width}{PNG width in pixels when \code{export_png} is supplied.}
  \item{height}{PNG height in pixels when \code{export_png} is supplied.}
  \item{res}{PNG resolution in DPI when \code{export_png} is supplied.}
}
\value{
Invisibly returns the \code{data.frame} produced by \code{\link{lj_evaluate}}
containing run-by-run Z-scores and Westgard evaluation results.
}
\examples{
vals <- c(5.52, 5.47, 5.56, 5.44, 5.77, 5.53, 5.91, 5.51, 5.49, 5.50)
out <- lj_plot(
  values = vals,
  target_mean = 5.50,
  target_sd = 0.12,
  title = "Glucose Control - Level 1",
  unit = "mmol/L",
  colors = lj_theme("medical")
)
head(out)
}
