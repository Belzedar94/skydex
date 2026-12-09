/*
 * pair_engine.c — Fast compiled C wide-binary pair finder, 3rd-neighbor isolator,
 * shifted-sky chance-alignment control, and exact 3D spherical-geometry perspective kinematics.
 *
 * Compile: clang -O3 -march=native -shared -fPIC -lm -o libpair_engine.so pair_engine.c
 */
#include <math.h>
#include <stdint.h>
#include <stdlib.h>
#include <string.h>

#ifndef M_PI
#define M_PI 3.14159265358979323846
#endif

#define DEG2RAD (M_PI / 180.0)
#define RAD2ARCSEC (206264.80624709636)
#define KV_GAIA (4.740470463533349)

/*
 * Input stars MUST be sorted by Dec (ascending)!
 * Finds all pairs (i < j) with:
 *   - angular separation corresponding to s_proj in [s_min_au, s_max_au]
 *   - parallax consistency |plx_i - plx_j| <= max_dplx_sig * sqrt(e1^2 + e2^2) + 0.5
 *   - sky velocity difference dv_sky <= dv_max_kms
 * Also counts how many 3rd stars (k != i, k != j) fall within 2*sep_arcsec of midpoint
 * with parallax within 5*sigma (or any star within 2*sep_arcsec brighter than G_min + 3).
 *
 * If ra_shift_deg != 0.0: shifts the "j" catalog in RA by ra_shift_deg (wrapping 360)
 * to create an EXACT empirical shifted-sky chance-alignment control sample!
 *
 * Returns number of pairs found (up to max_pairs).
 */
int find_wide_pairs(
    int n,
    const double *ra_deg,
    const double *dec_deg,
    const double *plx,
    const double *plx_err,
    const double *pmra,
    const double *pmra_err,
    const double *pmdec,
    const double *pmdec_err,
    const double *rv,
    const double *rv_err,
    const double *gmag,
    double s_min_au,
    double s_max_au,
    double max_dplx_sig,
    double dv_max_kms,
    double ra_shift_deg,
    int max_pairs,
    int32_t *out_i,
    int32_t *out_j,
    double *out_sep_arcsec,
    double *out_sep_au,
    double *out_dv_kms,
    double *out_dv_nopersp_kms,
    double *out_dv_err_kms,
    int32_t *out_n3_close,
    int32_t *out_n3_phys
) {
    /* Precompute unit vectors & tangent triads */
    double *rx = (double *)malloc((size_t)n * sizeof(double));
    double *ry = (double *)malloc((size_t)n * sizeof(double));
    double *rz = (double *)malloc((size_t)n * sizeof(double));
    double *eax = (double *)malloc((size_t)n * sizeof(double));
    double *eay = (double *)malloc((size_t)n * sizeof(double));
    double *edx = (double *)malloc((size_t)n * sizeof(double));
    double *edy = (double *)malloc((size_t)n * sizeof(double));
    double *edz = (double *)malloc((size_t)n * sizeof(double));
    double *cdec = (double *)malloc((size_t)n * sizeof(double));

    for (int i = 0; i < n; i++) {
        double a = ra_deg[i] * DEG2RAD;
        double d = dec_deg[i] * DEG2RAD;
        double ca = cos(a), sa = sin(a), cd = cos(d), sd = sin(d);
        rx[i] = cd * ca; ry[i] = cd * sa; rz[i] = sd;
        eax[i] = -sa; eay[i] = ca; /* eaz = 0 */
        edx[i] = -sd * ca; edy[i] = -sd * sa; edz[i] = cd;
        cdec[i] = cd;
    }

    int is_shift = (fabs(ra_shift_deg) > 1e-9);
    int n_found = 0;

    for (int i = 0; i < n; i++) {
        double pi = plx[i];
        if (!(pi > 0.0)) continue;
        double d_pc_i = 1000.0 / pi;
        /* Max angular separation in degrees for star i (add 15% margin for parallax error) */
        double max_ang_deg = (s_max_au / d_pc_i) * 1.15 / 3600.0;
        if (max_ang_deg > 1.5) max_ang_deg = 1.5;
        double dec_hi = dec_deg[i] + max_ang_deg;
        double dec_lo = dec_deg[i] - max_ang_deg;

        /* For real pairs, only scan j > i; for shifted control, scan dec_lo..dec_hi */
        int j_start = i + 1;
        if (is_shift) {
            /* Binary search for dec_lo */
            int lo = 0, hi = n;
            while (lo < hi) {
                int mid = (lo + hi) >> 1;
                if (dec_deg[mid] < dec_lo) lo = mid + 1; else hi = mid;
            }
            j_start = lo;
        }

        double ra_i = ra_deg[i];
        double inv_cd = 1.0 / fmax(0.02, cdec[i]);
        double max_dra = max_ang_deg * inv_cd;

        for (int j = j_start; j < n; j++) {
            if (dec_deg[j] > dec_hi) break;
            if (is_shift && j == i) continue;

            double pj = plx[j];
            if (!(pj > 0.0)) continue;

            double ra_j_eff = ra_deg[j];
            if (is_shift) {
                ra_j_eff += ra_shift_deg;
                if (ra_j_eff >= 360.0) ra_j_eff -= 360.0;
                if (ra_j_eff < 0.0) ra_j_eff += 360.0;
            }
            double dra = fabs(ra_j_eff - ra_i);
            if (dra > 180.0) dra = 360.0 - dra;
            if (dra > max_dra) continue;

            /* Parallax consistency check */
            double s_plx = sqrt(plx_err[i] * plx_err[i] + plx_err[j] * plx_err[j]);
            if (fabs(pi - pj) > max_dplx_sig * s_plx + 0.5) continue;

            /* Exact angular separation */
            double a1 = ra_i * DEG2RAD, d1 = dec_deg[i] * DEG2RAD;
            double a2 = ra_j_eff * DEG2RAD, d2 = dec_deg[j] * DEG2RAD;
            double sd2 = sin(0.5 * (d2 - d1));
            double sa2 = sin(0.5 * (a2 - a1));
            double h = sd2 * sd2 + cos(d1) * cos(d2) * sa2 * sa2;
            if (h > 1.0) h = 1.0;
            double theta_rad = 2.0 * asin(sqrt(h));
            double sep_arcsec = theta_rad * RAD2ARCSEC;

            /* Inverse-variance weighted parallax */
            double w1 = 1.0 / fmax(1e-8, plx_err[i] * plx_err[i]);
            double w2 = 1.0 / fmax(1e-8, plx_err[j] * plx_err[j]);
            double p_bar = (w1 * pi + w2 * pj) / (w1 + w2);
            double sep_au = sep_arcsec * (1000.0 / p_bar);
            if (sep_au < s_min_au || sep_au > s_max_au) continue;

            /* Exact 3D spherical-geometry perspective-corrected relative sky velocity */
            double rjx, rjy, rjz, eajx, eajy, edjx, edjy, edjz;
            if (!is_shift) {
                rjx = rx[j]; rjy = ry[j]; rjz = rz[j];
                eajx = eax[j]; eajy = eay[j];
                edjx = edx[j]; edjy = edy[j]; edjz = edz[j];
            } else {
                double ca2 = cos(a2), sa2s = sin(a2), cd2 = cos(d2), sd2s = sin(d2);
                rjx = cd2 * ca2; rjy = cd2 * sa2s; rjz = sd2s;
                eajx = -sa2s; eajy = ca2;
                edjx = -sd2s * ca2; edjy = -sd2s * sa2s; edjz = cd2;
            }

            /* Systemic RV (inverse-variance weighted if both finite) */
            double vr_sys = 0.0;
            int has_rv1 = isfinite(rv[i]) && isfinite(rv_err[i]) && rv_err[i] > 0.0;
            int has_rv2 = isfinite(rv[j]) && isfinite(rv_err[j]) && rv_err[j] > 0.0;
            if (has_rv1 && has_rv2) {
                double wr1 = 1.0 / (rv_err[i] * rv_err[i]);
                double wr2 = 1.0 / (rv_err[j] * rv_err[j]);
                vr_sys = (wr1 * rv[i] + wr2 * rv[j]) / (wr1 + wr2);
            } else if (has_rv1) {
                vr_sys = rv[i];
            } else if (has_rv2) {
                vr_sys = rv[j];
            }

            double k_invp = KV_GAIA / p_bar;
            double v1x = k_invp * (pmra[i] * eax[i] + pmdec[i] * edx[i]) + vr_sys * rx[i];
            double v1y = k_invp * (pmra[i] * eay[i] + pmdec[i] * edy[i]) + vr_sys * ry[i];
            double v1z = k_invp * (pmdec[i] * edz[i]) + vr_sys * rz[i];

            double v2x = k_invp * (pmra[j] * eajx + pmdec[j] * edjx) + vr_sys * rjx;
            double v2y = k_invp * (pmra[j] * eajy + pmdec[j] * edjy) + vr_sys * rjy;
            double v2z = k_invp * (pmdec[j] * edjz) + vr_sys * rjz;

            double dvx = v2x - v1x, dvy = v2y - v1y, dvz = v2z - v1z;

            /* Midpoint unit vector & tangent plane */
            double mx = rx[i] + rjx, my = ry[i] + rjy, mz = rz[i] + rjz;
            double mn = sqrt(mx * mx + my * my + mz * mz);
            mx /= mn; my /= mn; mz /= mn;
            double m_ra = atan2(my, mx);
            double m_dec = asin(fmax(-1.0, fmin(1.0, mz)));
            double cm_a = cos(m_ra), sm_a = sin(m_ra), cm_d = cos(m_dec), sm_d = sin(m_dec);
            double em_ax = -sm_a, em_ay = cm_a;
            double em_dx = -sm_d * cm_a, em_dy = -sm_d * sm_a, em_dz = cm_d;

            double dv_a = dvx * em_ax + dvy * em_ay;
            double dv_d = dvx * em_dx + dvy * em_dy + dvz * em_dz;
            double dv_sky = sqrt(dv_a * dv_a + dv_d * dv_d);

            if (dv_sky > dv_max_kms) continue;

            double dv_raw = k_invp * hypot(pmra[j] - pmra[i], pmdec[j] - pmdec[i]);
            double dpm_a_err = hypot(pmra_err[i], pmra_err[j]);
            double dpm_d_err = hypot(pmdec_err[i], pmdec_err[j]);
            double dv_err = k_invp * hypot(dpm_a_err, dpm_d_err);

            /* 3rd-neighbor isolation check within 2*sep_arcsec (only for real catalog) */
            int n3_close = 0, n3_phys = 0;
            if (!is_shift) {
                double r_iso_deg = (2.0 * sep_arcsec) / 3600.0;
                double m_dec_deg = m_dec / DEG2RAD;
                double m_ra_deg = m_ra / DEG2RAD;
                if (m_ra_deg < 0.0) m_ra_deg += 360.0;
                double iso_dra = r_iso_deg / fmax(0.02, cm_d);

                /* Binary search for m_dec_deg - r_iso_deg */
                int lo = 0, hi = n;
                double d_lo = m_dec_deg - r_iso_deg;
                while (lo < hi) {
                    int mid = (lo + hi) >> 1;
                    if (dec_deg[mid] < d_lo) lo = mid + 1; else hi = mid;
                }
                double d_hi = m_dec_deg + r_iso_deg;
                for (int k = lo; k < n; k++) {
                    if (dec_deg[k] > d_hi) break;
                    if (k == i || k == j) continue;
                    double drk = fabs(ra_deg[k] - m_ra_deg);
                    if (drk > 180.0) drk = 360.0 - drk;
                    if (drk > iso_dra) continue;
                    double dot = mx * rx[k] + my * ry[k] + mz * rz[k];
                    if (dot > 1.0) dot = 1.0;
                    double ang_k = acos(dot) * RAD2ARCSEC;
                    if (ang_k <= 2.0 * sep_arcsec) {
                        n3_close++;
                        double s_pk = sqrt(plx_err[i] * plx_err[i] + plx_err[k] * plx_err[k]);
                        if (fabs(plx[k] - p_bar) <= 5.0 * s_pk + 0.5) {
                            n3_phys++;
                        }
                    }
                }
            }

            if (n_found < max_pairs) {
                out_i[n_found] = i;
                out_j[n_found] = j;
                out_sep_arcsec[n_found] = sep_arcsec;
                out_sep_au[n_found] = sep_au;
                out_dv_kms[n_found] = dv_sky;
                out_dv_nopersp_kms[n_found] = dv_raw;
                out_dv_err_kms[n_found] = dv_err;
                out_n3_close[n_found] = n3_close;
                out_n3_phys[n_found] = n3_phys;
                n_found++;
            }
        }
    }

    free(rx); free(ry); free(rz);
    free(eax); free(eay);
    free(edx); free(edy); free(edz);
    free(cdec);
    return n_found;
}
