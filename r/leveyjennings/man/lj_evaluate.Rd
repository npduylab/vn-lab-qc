\name{lj_evaluate}
\alias{lj_evaluate}
\title{Evaluate Single-Level Westgard Quality Control Rules}
\description{
Computes Z-scores (Standard Deviation Index) and evaluates single-level
internal quality control measurements against standard Westgard multi-rule
criteria (\code{1-2s}, \code{1-3s}, \code{2-2s}, \code{R-4s}, \code{4-1s}, and
\code{10x}).
}
\usage{
lj_evaluate(
  values,
  target_mean,
  target_sd,
  days = seq_along(values),
  rules = c("1-2s", "1-3s", "2-2s", "R-4s", "4-1s", "10x")
)
}
\arguments{
  \item{values}{Numeric vector of measured quality control values (\code{NA}
    values are permitted and marked as \code{"MISSING"}).}
  \item{target_mean}{Single numeric value specifying the established laboratory
    target mean.}
  \item{target_sd}{Single positive numeric value specifying the established
    laboratory target standard deviation.}
  \item{days}{Numeric or integer vector of run/day identifiers with the same
    length as \code{values}.}
  \item{rules}{Character vector specifying active Westgard rules to check.}
}
\value{
A \code{data.frame} with one row per observation and columns:
\describe{
  \item{\code{day}}{Analytical run or day identifier.}
  \item{\code{value}}{Input quality control measurement.}
  \item{\code{z_score}}{Standard Deviation Index \code{(value - target_mean) / target_sd}.}
  \item{\code{status}}{Run status: \code{"PASS"}, \code{"WARNING"}, \code{"REJECT"},
    or \code{"MISSING"}.}
  \item{\code{rule}}{Comma-separated Westgard rule(s) triggered, or \code{""}
    when in control.}
}
}
\references{
Westgard, J. O., Barry, P. L., Hunt, M. R., & Groth, T. (1981). A multi-rule
Shewhart chart for quality control in clinical chemistry. \emph{Clinical
Chemistry}, 27(3), 493-501.
}
\examples{
vals <- c(5.52, 5.48, 5.76, 5.92, 5.51, 5.75, 5.78, 5.50)
res <- lj_evaluate(vals, target_mean = 5.50, target_sd = 0.12)
print(res)
}
