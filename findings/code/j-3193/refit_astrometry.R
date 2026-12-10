#!/usr/bin/env Rscript
# Astrometry-only search. No spectroscopic priors or catalogue orbit elements
# enter the fits. Rotation coefficients and ordinary astrometry are linear.
args <- commandArgs(trailingOnly = TRUE)
root <- args[1]

get_data <- function(label, use_agis, noise_floor) {
  file <- file.path(root, paste0("along-scan-", label, ".csv"))
  raw <- read.csv(file, colClasses = c(transit = "character"))
  use <- !use_agis | raw$used_by_agis == "True"
  raw <- raw[use & raw$error_mas < 5, ]
  angle <- raw$theta_deg * pi / 180
  samples <- data.frame(
    t = raw$days, east = sin(angle), north = cos(angle),
    east_pm = raw$days / 365.25 * sin(angle),
    north_pm = raw$days / 365.25 * cos(angle),
    parallax = raw$parallax_factor, colour = raw$colour_factor,
    scan_cos = cos(2 * angle), scan_sin = sin(2 * angle),
    y = raw$position_mas
  )
  # A single focal-plane transit is the analysis unit. Weight individual
  # CCDs by their errors, then allow an error shared across the transit.
  groups <- split(seq_len(nrow(raw)), raw$transit)
  data <- do.call(rbind, lapply(groups, function(i) {
    w <- 1 / (raw$error_mas[i]^2 + .08^2)
    c(vapply(samples[i, ], weighted.mean, numeric(1), w = w),
      var = 1 / sum(w) + noise_floor^2)
  }))
  data <- as.data.frame(data[order(data[, "t"]), ])
  rownames(data) <- NULL
  data
}

fit_orbits <- function(data, add_scan) {
  t <- data$t
  noise <- sqrt(data$var)
  y <- data$y / noise
  n <- length(y)
  cols <- c("east", "north", "east_pm", "north_pm", "parallax", "colour")
  if (add_scan) cols <- c(cols, "scan_cos", "scan_sin")
  base <- as.matrix(data[cols]) / noise
  chi <- function(result) sum(result$residuals^2)
  bic <- function(chisq, k) n * log(chisq / n) + k * log(n)
  n_base <- ncol(base)
  null <- lm.fit(base, y)
  drift <- lm.fit(cbind(base, base[, 1:2] * (t / 365.25)^2 / 2), y)

  at <- function(x) {
    period <- exp(x[1])
    e <- x[2]
    anomaly <- (2 * pi * t / period + x[3] + pi) %% (2 * pi) - pi
    eccentric <- anomaly + e * sin(anomaly)
    for (iteration in seq_len(18)) {
      eccentric <- eccentric - (eccentric - e * sin(eccentric) - anomaly) /
        (1 - e * cos(eccentric))
    }
    x_orb <- cos(eccentric) - e
    y_orb <- sqrt(1 - e^2) * sin(eccentric)
    lm.fit(cbind(base, base[, 1:2] * x_orb, base[, 1:2] * y_orb), y)
  }
  objective <- function(x) chi(at(x))
  f <- seq(1 / 3600, 1 / 100, by = 1 / (9 * diff(range(t))))
  grid <- expand.grid(log_period = log(1 / f), e = c(.03, .32, .62, .8),
                      phase = seq(-pi, pi, length.out = 11)[-11])
  starts <- t(as.matrix(grid))
  score <- apply(starts, 2, objective)
  minima <- integer()
  for (index in order(score)) {
    distinct <- all(abs(exp(-starts[1, index]) - exp(-starts[1, minima])) >
                      .36 / diff(range(t)))
    if (distinct) minima <- c(minima, index)
    if (length(minima) >= 16) break
  }
  starts <- starts[, minima, drop = FALSE]
  refinements <- lapply(seq_len(ncol(starts)), function(i) {
    start <- starts[, i]
    optim(start, objective, method = "L-BFGS-B",
          lower = c(max(log(100), start[1] - .12), 0, start[3] - 2 * pi),
          upper = c(min(log(3600), start[1] + .12), .88, start[3] + 2 * pi))
  })
  ranking <- order(vapply(refinements, function(x) x$value, numeric(1)))
  best <- refinements[[ranking[1]]]
  fit <- at(best$par)
  # Thiele-Innes A,F are north projections and B,G are east projections.
  matrix_ti <- matrix(tail(fit$coefficients, 4), nrow = 2)[2:1, ]
  axes <- svd(matrix_ti)$d
  inclination <- acos(sign(det(matrix_ti)) * axes[2] / axes[1]) * 180 / pi
  alternatives <- lapply(refinements[ranking], function(x)
    c(period = exp(unname(x$par[1])), e = unname(x$par[2]), chi2 = x$value,
      delta_bic = bic(x$value, n_base + 7) - bic(best$value, n_base + 7)))
  list(n = n, period = exp(best$par[1]), eccentricity = best$par[2],
       t_periastron = ((-best$par[3] + pi) %% (2 * pi) - pi) *
         exp(best$par[1]) / (2 * pi),
       inclination = inclination, a0 = axes[1],
       parallax = unname(fit$coefficients["parallax"]),
       pmra = unname(fit$coefficients["east_pm"]), pmdec = unname(fit$coefficients["north_pm"]),
       rms_mas = sqrt(mean((fit$residuals * noise)^2)),
       delta_bic_null = bic(chi(null), n_base) - bic(best$value, n_base + 7),
       delta_bic_acc = bic(chi(drift), n_base + 2) - bic(best$value, n_base + 7),
       alternatives = do.call(rbind, alternatives))
}

records <- list()
periods <- list()
for (label in c("a", "b")) {
  primary <- fit_orbits(get_data(label, TRUE, .20), FALSE)
  variants <- list(agis_used = primary,
                   scan_terms = fit_orbits(get_data(label, TRUE, .40), TRUE),
                   all_finite_ccds = fit_orbits(get_data(label, FALSE, .30), TRUE))
  for (variant in names(variants)) {
    fit <- variants[[variant]]
    records[[length(records) + 1]] <- data.frame(
      component = label, selection = variant, fit[names(fit) != "alternatives"])
    periods[[length(periods) + 1]] <- data.frame(
      component = label, selection = variant, fit$alternatives)
  }
}
results <- do.call(rbind, records)
print(results, row.names = FALSE, digits = 5)
write.csv(results, file.path(root, "independent-astrometry-fits.csv"), row.names = FALSE)
write.csv(do.call(rbind, periods), file.path(root, "astrometry-period-aliases.csv"), row.names = FALSE)
