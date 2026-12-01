\name{leveyjennings-package}
\alias{leveyjennings-package}
\alias{leveyjennings}
\docType{package}
\title{
Levey-Jennings Quality Control Charts and Westgard Rules
}
\description{
Constructs Levey-Jennings statistical quality control charts and evaluates
clinical laboratory internal quality control (IQC) runs using Westgard
multi-rule algorithms, Six Sigma metrics, and Grubbs' outlier test.
}
\details{
Main functions provided by \pkg{leveyjennings}:
\itemize{
  \item \code{\link{lj_evaluate}}: Single-level Westgard multi-rule evaluation.
  \item \code{\link{lj_evaluate_multilevel}}: Dual-level and tri-level Westgard evaluation.
  \item \code{\link{lj_sigma}}: Six Sigma metric and Westgard rule selection guidance.
  \item \code{\link{lj_grubbs}}: Two-sided Grubbs' test for outlier screening.
  \item \code{\link{lj_theme}}: Color palette presets and full color customization.
  \item \code{\link{lj_plot}}: Zero-dependency base R Levey-Jennings chart.
  \item \code{\link{lj_ggplot}}: Publication-ready \pkg{ggplot2} Levey-Jennings chart.
}
}
\author{
Phuc Duy Nguyen \email{npduylab@gmail.com}
}
\references{
Levey, S., & Jennings, E. R. (1950). The use of control charts in the clinical
laboratory. \emph{American Journal of Clinical Pathology}, 20(11), 1059-1066.

Westgard, J. O., Barry, P. L., Hunt, M. R., & Groth, T. (1981). A multi-rule
Shewhart chart for quality control in clinical chemistry. \emph{Clinical
Chemistry}, 27(3), 493-501.

Grubbs, F. E. (1969). Procedures for detecting outlying observations in
samples. \emph{Technometrics}, 11(1), 1-21. \doi{10.1080/00401706.1969.10490657}
}
\keyword{package}
