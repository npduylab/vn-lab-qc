\name{lj_grubbs}
\alias{lj_grubbs}
\title{Two-Sided Grubbs' Test for Single Outlier Detection}
\description{
Screens an initial quality control dataset (such as a 20-day limit
establishment study) for a single extreme outlier using the two-sided Grubbs'
test and reports recalculated clean summary statistics.
}
\usage{
lj_grubbs(values, alpha = 0.05)
}
\arguments{
  \item{values}{Numeric vector with at least 3 non-missing observations.}
  \item{alpha}{Significance level strictly between \code{0} and \code{1}
    (default \code{0.05}).}
}
\value{
A named \code{list} containing:
\describe{
  \item{\code{n}}{Number of non-missing observations.}
  \item{\code{statistic}}{Observed Grubbs test statistic \eqn{G}.}
  \item{\code{critical_value}}{Two-sided critical threshold at significance
    level \code{alpha}.}
  \item{\code{alpha}}{Significance level.}
  \item{\code{is_outlier}}{Logical indicating whether the most extreme value
    exceeds the critical threshold.}
  \item{\code{outlier_index}}{Index of the detected outlier in \code{values},
    or \code{NA_integer_} if none.}
  \item{\code{outlier_value}}{Value of the detected outlier, or
    \code{NA_real_} if none.}
  \item{\code{clean_mean}}{Mean after excluding the detected outlier (if any).}
  \item{\code{clean_sd}}{Standard deviation after excluding the detected
    outlier (if any).}
}
}
\references{
Grubbs, F. E. (1969). Procedures for detecting outlying observations in
samples. \emph{Technometrics}, 11(1), 1-21. \doi{10.1080/00401706.1969.10490657}
}
\examples{
x <- c(5.50, 5.48, 5.52, 5.51, 5.49, 5.53, 5.47, 5.50, 6.35, 5.51)
lj_grubbs(x, alpha = 0.05)
}
