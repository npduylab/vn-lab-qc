\name{lj_theme}
\alias{lj_theme}
\title{Create a Color Palette Theme for Levey-Jennings Charts}
\description{
Generates a complete 15-element color configuration for Levey-Jennings quality
control charts from built-in clinical presets or custom hexadecimal color
overrides.
}
\usage{
lj_theme(
  preset = c("medical", "dark", "print", "teal", "contrast"),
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
  point_reject = NULL
)
}
\arguments{
  \item{preset}{Character string naming the base color preset:
    \code{"medical"} (default), \code{"dark"}, \code{"print"}, \code{"teal"},
    or \code{"contrast"}.}
  \item{bg}{Optional background color override.}
  \item{text}{Optional title and label text color override.}
  \item{grid}{Optional vertical grid line color override.}
  \item{axis}{Optional axis border and subtitle color override.}
  \item{zone_safe}{Optional fill color for the +/-2SD in-control zone.}
  \item{zone_warn}{Optional fill color for the 2SD to 3SD warning zone.}
  \item{zone_reject}{Optional fill color for the >3SD rejection zone.}
  \item{mean_line}{Optional color for the target mean line.}
  \item{sd1_line}{Optional color for the +/-1SD lines.}
  \item{sd2_line}{Optional color for the +/-2SD lines.}
  \item{sd3_line}{Optional color for the +/-3SD lines.}
  \item{series_line}{Optional color for the connective series line.}
  \item{point_ok}{Optional fill color for in-control observations.}
  \item{point_warn}{Optional fill color for warning observations (\code{1-2s}).}
  \item{point_reject}{Optional fill color for rejected observations.}
}
\value{
An object of class \code{"lj_theme"} (inheriting from \code{"list"}) containing
15 named hexadecimal color strings used by \code{\link{lj_plot}} and
\code{\link{lj_ggplot}}.
}
\examples{
pal <- lj_theme("medical")
pal_custom <- lj_theme("teal", series_line = "#1D4ED8", point_ok = "#1D4ED8")
str(pal_custom)
}
