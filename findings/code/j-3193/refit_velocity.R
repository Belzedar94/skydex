#!/usr/bin/env Rscript
# Refit the velocities at periods measured from the astrometry alone.
args <- commandArgs(trailingOnly = TRUE)
root <- if (length(args)) args[1] else "findings/code/j-3193"
read_data <- function(name) read.csv(file.path(root, name),
                                     colClasses = c(source_id = "character"))

flag <- function(values, bit) {
  # Avoid coercing the full 64-bit flag to a double.
  hi <- as.numeric(substr(values, 1, nchar(values) - 9))
  lo <- as.numeric(substr(values, nchar(values) - 8, nchar(values)))
  power <- 2^(bit - 9)
  ((hi * 1953125 + floor(lo / 512)) %/% power) %% 2 == 1
}

gaia <- function(name, clean) {
  data <- read.csv(file.path(root, paste0(name, ".csv")),
                   colClasses = c(radial_velocity_status = "character",
                                  source_id = "character"))
  use <- data$rv_validity_flag == "true" & data$rv_invalid_reason == 0 &
    is.finite(data$radial_velocity) & is.finite(data$radial_velocity_error) &
    data$radial_velocity_error > 0
  if (clean) {
    use <- use & !flag(data$radial_velocity_status, 55) &
      !flag(data$radial_velocity_status, 56)
  }
  data <- data[which(use), ]
  data.frame(t = data$obs_time_rv, y = data$radial_velocity,
             s = data$radial_velocity_error, group = "Gaia")
}

kepler_basis <- function(t, period, e, phase) {
  mean_anomaly <- (2 * pi * t / period + phase + pi) %% (2 * pi) - pi
  eccentric_anomaly <- mean_anomaly + e * sin(mean_anomaly)
  for (iteration in seq_len(24)) {
    eccentric_anomaly <- eccentric_anomaly -
      (eccentric_anomaly - e * sin(eccentric_anomaly) - mean_anomaly) /
      (1 - e * cos(eccentric_anomaly))
  }
  denominator <- 1 - e * cos(eccentric_anomaly)
  cbind((cos(eccentric_anomaly) - e) / denominator + e,
        sqrt(1 - e^2) * sin(eccentric_anomaly) / denominator)
}

fit_velocity <- function(data, period, fit_period = FALSE, start = NULL) {
  t <- data$t
  w <- 1 / data$s^2
  group <- outer(data$group, unique(data$group), "==") * 1
  colnames(group) <- unique(data$group)
  n <- length(t)

  chi <- function(fit) sum(w * fit$residuals^2)
  get_fit <- function(x) {
    p <- if (fit_period) x[3] else period
    design <- cbind(group, kepler_basis(t, p, x[1], x[2]))
    lm.wfit(design, data$y, w)
  }
  objective <- function(x) chi(get_fit(x))
  if (is.null(start)) {
    grid <- expand.grid(e = c(.1, .4, .65), phase = seq(-pi, pi, length.out = 9)[-9])
    start <- asplit(as.matrix(grid), 1)
  }
  lower <- c(0, -4 * pi)
  upper <- c(.9, 4 * pi)
  if (fit_period) {
    start <- lapply(start, function(x) c(x[1:2], period))
    lower <- c(lower, .8 * period)
    upper <- c(upper, 1.2 * period)
  }
  fits <- lapply(start, function(x)
    optim(x, objective, method = "L-BFGS-B", lower = lower, upper = upper,
          control = list(parscale = if (fit_period) c(1, 1, 100) else c(1, 1))))
  best <- fits[[which.min(vapply(fits, function(x) x$value, numeric(1)))]]
  p <- if (fit_period) best$par[3] else period
  fit <- get_fit(best$par)
  constant <- lm.wfit(group, data$y, w)
  linear <- lm.wfit(cbind(group, t - mean(t)), data$y, w)
  per_group_linear <- lm.wfit(cbind(group, group * (t - mean(t))), data$y, w)
  n_extra <- 4 + as.integer(fit_period)
  dof <- n - ncol(group) - n_extra
  # A local covariance approximation including eccentricity, phase and,
  # when floated, period. Never scale uncertainties downward.
  mean_model <- function(x) as.vector(
    cbind(group, kepler_basis(t, if (fit_period) x[3] else p, x[1], x[2])) %*%
      fit$coefficients)
  derivative <- sapply(seq_along(best$par), function(i) {
    step <- rep(0, length(best$par))
    step[i] <- if (i == 3) .01 else .00001
    (mean_model(best$par + step) - mean_model(best$par - step)) / (2 * step[i])
  })
  design <- cbind(group, kepler_basis(t, p, best$par[1], best$par[2]), derivative)
  covariance <- solve(crossprod(design, w * design)) * max(1, chi(fit) / dof)
  amplitude <- sqrt(sum(tail(fit$coefficients, 2)^2))
  list(n = n, nights = length(unique(floor(t))), baseline = diff(range(t)),
       period = p, period_se = if (fit_period) sqrt(tail(diag(covariance), 1)) else NA,
       e = best$par[1], phase = best$par[2],
       gamma = unname(fit$coefficients[1]), gamma_se = sqrt(covariance[1, 1]),
       amplitude = amplitude, chi2 = chi(fit), dof = dof,
       rms = sqrt(mean(fit$residuals^2)),
       delta_bic_constant = chi(constant) - chi(fit) - n_extra * log(n),
       delta_bic_linear = chi(linear) - chi(fit) - (n_extra - 1) * log(n),
       delta_bic_group_linear = chi(per_group_linear) - chi(fit) -
         (n_extra - ncol(group)) * log(n), coefficients = fit$coefficients,
       model = fit$fitted.values, residuals = fit$residuals)
}

orbits <- read_data("gaia-orbit-velocities.csv")
elements <- read_data("gaia-orbit-elements.csv")
sources <- c("gaia-rv-b" = "2824926954109635968",
             "gaia-rv-a" = "2824926954109916416")
summary_rows <- list()
record <- function(name, mask, fit) {
  data.frame(source = name, mask = mask,
             as.list(fit[!(names(fit) %in% c("coefficients", "model", "residuals"))]))
}
for (name in names(sources)) {
  period <- orbits$period[orbits$source_id == sources[[name]] &
                           orbits$solution_type == "OrbitalAlternative"]
  full <- gaia(name, clean = FALSE)
  clean <- gaia(name, clean = TRUE)
  all_fit <- fit_velocity(full, period)
  clean_fit <- fit_velocity(clean, period)
  free_fit <- fit_velocity(clean, period, fit_period = TRUE,
                           start = list(c(clean_fit$e, clean_fit$phase)))
  # One measurement per four-day visit group as a check on correlations
  # between Gaia transits with nearly identical orbital phase.
  sorted <- clean[order(clean$t), ]
  separated <- sorted[c(TRUE, diff(sorted$t) > 4), ]
  sparse_fit <- fit_velocity(separated, period)
  summary_rows <- c(summary_rows, list(record(name, "valid", all_fit),
                                      record(name, "unblended", clean_fit),
                                      record(name, "separated_visits", sparse_fit),
                                      record(name, "unblended_free_period", free_fit)))
  if (name == "gaia-rv-a") {
    sdss <- read.csv(file.path(root, "sdss-marvels.csv"))
    sdss <- sdss[is.finite(sdss$rv) & sdss$photonerr > 0 & sdss$staterror >= 0, ]
    # Combine the two simultaneous spectra into one epoch. The 0.2 km/s
    # floor allows for scatter shared by the beams, including calibration.
    average <- aggregate(cbind(rv, photonerr, staterror) ~ fcjd, sdss, mean)
    external <- data.frame(t = average$fcjd - 2455197.5, y = average$rv / 1000,
                           s = sqrt(.2^2 + (average$photonerr / 1000)^2 +
                                      (average$staterror / 1000)^2), group = "MARVELS")
    combined <- rbind(clean, external)
    combined_fit <- fit_velocity(combined, period, fit_period = TRUE,
                                 start = list(c(clean_fit$e, clean_fit$phase)))
    external_prediction <- as.vector(kepler_basis(external$t, period, clean_fit$e,
                                                   clean_fit$phase) %*%
                                      tail(clean_fit$coefficients, 2))
    offset <- weighted.mean(external$y - external_prediction, 1 / external$s^2)
    external$gaia_prediction <- external_prediction + offset
    ast <- elements[elements$source_id == sources[[name]] &
                      elements$solution_type == "OrbitalAlternative", ]
    # Astrometry fixes phase and shape up to the node ambiguity. The
    # primary's amplitude comes from the Gaia combined fit. The external
    # data set supplies one offset because MARVELS velocities are relative.
    epoch <- 2451545 + 17.5 * 365.25 - 2455197.5
    angles <- ast$arg_periastron * pi / 180
    phase <- -2 * pi * (epoch + ast$t_periastron) / ast$period
    semi_amplitude <- orbits$semi_amplitude_primary[orbits$source_id == sources[[name]] &
                                orbits$solution_type == "AstroSpectroSB1"]
    prediction <- as.vector(kepler_basis(external$t, ast$period, ast$eccentricity, phase) %*%
                              (semi_amplitude * c(cos(angles), -sin(angles))))
    external$astrometric_prediction <- prediction +
      weighted.mean(external$y - prediction, 1 / external$s^2)
    external$joint_model <- tail(combined_fit$model, nrow(external))
    write.csv(external, file.path(root, "marvels-crosscheck.csv"),
              row.names = FALSE)
    summary_rows <- c(summary_rows, list(record(name, "unblended_plus_marvels", combined_fit)))
  }
}
results <- do.call(rbind, summary_rows)
write.csv(results, file.path(root, "epoch-rv-fits.csv"), row.names = FALSE)
print(results, row.names = FALSE, digits = 5)
