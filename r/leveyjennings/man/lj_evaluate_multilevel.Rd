\name{lj_evaluate_multilevel}
\alias{lj_evaluate_multilevel}
\title{Evaluate Dual-Level and Tri-Level Westgard Quality Control Rules}
\description{
Evaluates across-level and within-level Westgard multi-rule algorithms for
dual-level clinical chemistry assays (\code{1-3s}, \code{2-2s}, \code{R-4s},
\code{4-1s}, \code{10x}) and tri-level hematology workflows (\code{2of3-2s}).
}
\usage{
lj_evaluate_multilevel(
  level1,
  level2,
  mean1,
  sd1,
  mean2,
  sd2,
  level3 = NULL,
  mean3 = NULL,
  sd3 = NULL,
  days = seq_along(level1)
)
}
\arguments{
  \item{level1}{Numeric vector of Level 1 QC results.}
  \item{level2}{Numeric vector of Level 2 QC results.}
  \item{mean1}{Target mean for Level 1.}
  \item{sd1}{Positive target standard deviation for Level 1.}
  \item{mean2}{Target mean for Level 2.}
  \item{sd2}{Positive target standard deviation for Level 2.}
  \item{level3}{Optional numeric vector of Level 3 QC results (for 3-level
    hematology QC).}
  \item{mean3}{Optional target mean for Level 3.}
  \item{sd3}{Optional positive target standard deviation for Level 3.}
  \item{days}{Numeric or integer vector of analytical run/day identifiers.}
}
\value{
A \code{data.frame} containing \code{day}, measured values and Z-scores for
each supplied control level (\code{level1}, \code{z1}, \code{level2},
\code{z2}, and optionally \code{level3}, \code{z3}), overall \code{status}
(\code{"PASS"}, \code{"WARNING"}, \code{"REJECT"}, or \code{"MISSING"}), and
triggered \code{rule}.
}
\examples{
l1 <- c(5.51, 5.49, 5.76, 5.52)
l2 <- c(14.20, 14.18, 13.55, 14.22)
lj_evaluate_multilevel(l1, l2, mean1 = 5.50, sd1 = 0.12, mean2 = 14.20, sd2 = 0.30)
}
