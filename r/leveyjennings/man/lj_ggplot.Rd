\name{lj_ggplot}
\alias{lj_ggplot}
\title{Plot a Customizable Levey-Jennings Chart Using ggplot2}
\description{
Constructs a publication-quality Levey-Jennings control chart as a
\pkg{ggplot2} object with customizable color palettes, control zones, and
Westgard rule highlighting.
}
\usage{
lj_ggplot(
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
  point_size = 3.2,
  show_zones = TRUE,
  westgard = TRUE,
  use_zscore = FALSE,
  colors = lj_theme("medical")
)
}
\arguments{
  \item{values}{Numeric vector of quality control measurements.}
  \item{target_mean}{Target mean value.}
  \item{target_sd}{Positive target standard deviation.}
  \item{days}{Numeric or integer vector of analytical run/day identifiers.}
  \item{title}{Main chart title.}
  \item{subtitle}{Optional chart subtitle.}
  \item{xlab}{X-axis label.}
  \item{ylab}{Optional Y-axis label.}
  \item{unit}{Measurement unit string.}
  \item{line_style}{Connective line style: \code{"solid"}, \code{"dashed"},
    \code{"step"}, or \code{"points"}.}
  \item{point_size}{Numeric point size passed to \code{ggplot2::geom_point()}.}
  \item{show_zones}{Logical; if \code{TRUE}, shades control zones.}
  \item{westgard}{Logical; if \code{TRUE}, highlights warning and rejected runs.}
  \item{use_zscore}{Logical; if \code{TRUE}, plots Z-scores instead of raw
    concentration units.}
  \item{colors}{A color theme created by \code{\link{lj_theme}}.}
}
\value{
A \code{ggplot} object representing the Levey-Jennings control chart.
}
\examples{
if (requireNamespace("ggplot2", quietly = TRUE)) {
  vals <- c(5.52, 5.47, 5.56, 5.44, 5.77, 5.53, 5.91, 5.51)
  p <- lj_ggplot(vals, target_mean = 5.50, target_sd = 0.12, unit = "mmol/L")
  print(p)
}
}
