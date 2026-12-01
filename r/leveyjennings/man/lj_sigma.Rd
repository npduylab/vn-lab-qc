\name{lj_sigma}
\alias{lj_sigma}
\title{Compute Analytical Six Sigma Metrics and QC Rule Recommendations}
\description{
Calculates observed mean, standard deviation, coefficient of variation (CV\%),
relative bias (\%), and analytical Six Sigma metric from internal quality
control data.
}
\usage{
lj_sigma(values, target_mean, tea_percent = 10.0)
}
\arguments{
  \item{values}{Numeric vector of at least two non-missing QC observations.}
  \item{target_mean}{Non-zero numeric target mean (or peer group mean) used to
    estimate analytical bias.}
  \item{tea_percent}{Positive numeric total allowable error (TEa) expressed as
    a percentage (default \code{10.0}).}
}
\value{
A named \code{list} containing:
\describe{
  \item{\code{n}}{Number of non-missing observations.}
  \item{\code{mean_observed}}{Observed sample mean.}
  \item{\code{sd_observed}}{Observed sample standard deviation.}
  \item{\code{cv_percent}}{Coefficient of variation in percent.}
  \item{\code{bias_percent}}{Absolute relative bias in percent.}
  \item{\code{tea_percent}}{Input total allowable error in percent.}
  \item{\code{sigma}}{Calculated Six Sigma metric \code{(TEa\% - |Bias\%|) / CV\%}.}
  \item{\code{recommendation}}{Recommended Westgard control rule strategy.}
}
}
\examples{
vals <- c(5.51, 5.48, 5.53, 5.49, 5.52, 5.50, 5.47, 5.54, 5.50, 5.51)
lj_sigma(vals, target_mean = 5.50, tea_percent = 10.0)
}
