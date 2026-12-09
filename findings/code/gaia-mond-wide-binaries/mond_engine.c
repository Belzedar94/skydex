/*
 * mond_engine.c — High-speed compiled C orbital projection & bootstrap engine
 * for Gaia DR4 GR vs. MOND (AQUAL/QUMOND + Galactic EFE) wide-binary test.
 *
 * Includes exact p(a) ~ a^{-gamma_a} apocenter-weighting Jacobian (u^{gamma_a - 1})
 * so conditioning on fixed projected separation s matches real wide-binary populations!
 *
 * Compile: clang -O3 -march=native -shared -fPIC -lm -o libmond_engine.so mond_engine.c
 */
#include <math.h>
#include <stdint.h>
#include <stdlib.h>
#include <string.h>

#ifndef M_PI
#define M_PI 3.14159265358979323846
#endif

typedef struct {
    uint64_t s[4];
} rng_t;

static inline uint64_t rotl64(const uint64_t x, int k) {
    return (x << k) | (x >> (64 - k));
}

static inline uint64_t splitmix64(uint64_t *x) {
    uint64_t z = (*x += 0x9e3779b97f4a7c15ULL);
    z = (z ^ (z >> 30)) * 0xbf58476d1ce4e5b9ULL;
    z = (z ^ (z >> 27)) * 0x94d049bb133111ebULL;
    return z ^ (z >> 31);
}

static void rng_seed(rng_t *r, uint64_t seed) {
    uint64_t x = seed;
    for (int i = 0; i < 4; i++) r->s[i] = splitmix64(&x);
}

static inline uint64_t rng_u64(rng_t *r) {
    const uint64_t result = rotl64(r->s[1] * 5, 7) * 9;
    const uint64_t t = r->s[1] << 17;
    r->s[2] ^= r->s[0];
    r->s[3] ^= r->s[1];
    r->s[1] ^= r->s[2];
    r->s[0] ^= r->s[3];
    r->s[2] ^= t;
    r->s[3] = rotl64(r->s[3], 45);
    return result;
}

static inline double rng_uniform(rng_t *r) {
    return (rng_u64(r) >> 11) * (1.0 / 9007199254740992.0);
}

static inline double rng_normal(rng_t *r, double *spare, int *has_spare) {
    if (*has_spare) {
        *has_spare = 0;
        return *spare;
    }
    double u1, u2;
    do { u1 = rng_uniform(r); } while (u1 <= 1e-15);
    u2 = rng_uniform(r);
    double mag = sqrt(-2.0 * log(u1));
    double ang = 2.0 * M_PI * u2;
    *spare = mag * sin(ang);
    *has_spare = 1;
    return mag * cos(ang);
}

static inline double solve_kepler(double M, double e) {
    double E = (e < 0.8) ? M + e * sin(M) : M_PI;
    for (int it = 0; it < 12; it++) {
        double s = sin(E);
        double c = cos(E);
        double f = E - e * s - M;
        double fp = 1.0 - e * c;
        double dE = f / fp;
        E -= dE;
        if (fabs(dE) < 1e-12) break;
    }
    return E;
}

static inline double nu_func(double y, int mode) {
    if (y < 1e-12) y = 1e-12;
    if (mode == 1) {
        return 0.5 + sqrt(0.25 + 1.0 / y);
    } else {
        double sy = sqrt(y);
        if (sy > 35.0) return 1.0;
        return 1.0 / (1.0 - exp(-sy));
    }
}

static double invert_xe(double x_e, int mode) {
    if (mode == 1) {
        return (x_e * x_e) / (1.0 + x_e);
    }
    double lo = 1e-6, hi = x_e;
    for (int it = 0; it < 60; it++) {
        double mid = 0.5 * (lo + hi);
        if (mid * nu_func(mid, mode) < x_e) lo = mid; else hi = mid;
    }
    return 0.5 * (lo + hi);
}

static const double GL_X[8] = {
    0.09501250983763744, 0.28160355077925891, 0.45801677765722739, 0.61787624440264375,
    0.75540440835500303, 0.86563120238783174, 0.94457502307323258, 0.98940093499164993
};
static const double GL_W[8] = {
    0.18945061045506850, 0.18260341504492359, 0.16915651939500254, 0.14959598881657673,
    0.12462897125553387, 0.09515851168249278, 0.06225352393864789, 0.02715245941175409
};

static inline double qumond_gamma_g_ye(double y_int, double y_e, double nu_e, int mode) {
    if (mode == 0) return 1.0;
    double sum = 0.0;
    for (int i = 0; i < 8; i++) {
        for (int sgn = -1; sgn <= 1; sgn += 2) {
            double mu = sgn * GL_X[i];
            double y_tot = sqrt(y_int * y_int + y_e * y_e - 2.0 * y_int * y_e * mu);
            double nu_tot = nu_func(y_tot, mode);
            double g_rad = nu_tot * (y_int - y_e * mu) + nu_e * y_e * mu;
            sum += GL_W[i] * (g_rad / y_int);
        }
    }
    return 0.5 * sum;
}

double qumond_gamma_g(double y_int, double x_e, int mode) {
    if (mode == 0) return 1.0;
    double y_e = invert_xe(x_e, mode);
    double nu_e = nu_func(y_e, mode);
    return qumond_gamma_g_ye(y_int, y_e, nu_e, mode);
}

static int cmp_double(const void *a, const void *b) {
    double da = *(const double *)a;
    double db = *(const double *)b;
    return (da > db) - (da < db);
}

typedef struct {
    double v;
    double w;
} vw_t;

static int cmp_vw(const void *a, const void *b) {
    double da = ((const vw_t *)a)->v;
    double db = ((const vw_t *)b)->v;
    return (da > db) - (da < db);
}

/*
 * Simulate N_sim projected wide-binary orbits with exact p(a) ~ a^{-gamma_a} Jacobian
 * (importance weight w = (s_proj / a)^{gamma_a - 1}), exact 3D QUMOND-EFE boost,
 * empirical astrometric velocity noise convolution, and exact truncation at v_max!
 *
 * out_stats[10]:
 *   [0] weighted median(v_tilde <= v_max)
 *   [1] weighted mean(v_tilde <= v_max)
 *   [2] q16
 *   [3] q25
 *   [4] q75
 *   [5] q84
 *   [6] frac(v_tilde > 1.0 | <= v_max)
 *   [7] frac(v_tilde > 1.2 | <= v_max)
 *   [8] frac(v_tilde > sqrt(2) | <= v_max)
 *   [9] mean_sqrt_gamma_g
 */
void simulate_vtilde_bin_weighted(
    int n_sim,
    double alpha_e,
    double e_max,
    double gamma_a,
    double y_int_ref,
    double x_e,
    int mond_mode,
    double v_max,
    int n_errs,
    const double *rel_errs,
    uint64_t seed,
    double *out_stats
) {
    rng_t rng;
    rng_seed(&rng, seed);
    double spare = 0.0;
    int has_spare = 0;

    vw_t *arr = (vw_t *)malloc((size_t)n_sim * sizeof(vw_t));
    int n_kept = 0;
    double inv_ap1 = 1.0 / (alpha_e + 1.0);
    double w_exp = gamma_a - 1.0;

    double y_e = (mond_mode != 0) ? invert_xe(x_e, mond_mode) : 0.0;
    double nu_e = (mond_mode != 0) ? nu_func(y_e, mond_mode) : 1.0;

    double sum_w = 0.0, sum_wv = 0.0, sum_wsg = 0.0;
    double w10 = 0.0, w12 = 0.0, w14 = 0.0;

    for (int i = 0; i < n_sim; i++) {
        double u_e = rng_uniform(&rng);
        double e = e_max * pow(u_e, inv_ap1);
        double M = 2.0 * M_PI * rng_uniform(&rng);
        double E = solve_kepler(M, e);
        double cE = cos(E);
        double sE = sin(E);
        double om = sqrt(1.0 - e * e);

        double x = cE - e;
        double y = om * sE;
        double r = 1.0 - e * cE;
        double vx = -sE / r;
        double vy = om * cE / r;

        double cos_i = 2.0 * rng_uniform(&rng) - 1.0;
        double ww = 2.0 * M_PI * rng_uniform(&rng);
        double cw = cos(ww);
        double sw = sin(ww);

        double X = x * cw - y * sw;
        double Y = (x * sw + y * cw) * cos_i;
        double VX = vx * cw - vy * sw;
        double VY = (vx * sw + vy * cw) * cos_i;

        double s_proj = sqrt(X * X + Y * Y);
        if (s_proj < 1e-9) s_proj = 1e-9;

        double sqrt_gg = 1.0;
        if (mond_mode != 0) {
            double ratio = s_proj / r;
            double y_3d = y_int_ref * ratio * ratio;
            double gg = qumond_gamma_g_ye(y_3d, y_e, nu_e, mond_mode);
            sqrt_gg = sqrt(gg);
        }

        double scale = sqrt(s_proj) * sqrt_gg;
        double vtx = VX * scale;
        double vty = VY * scale;

        if (n_errs > 0 && rel_errs != NULL) {
            int idx = (int)(rng_u64(&rng) % (uint64_t)n_errs);
            double sig_1d = rel_errs[idx] * 0.7071067811865475;
            vtx += sig_1d * rng_normal(&rng, &spare, &has_spare);
            vty += sig_1d * rng_normal(&rng, &spare, &has_spare);
        }

        double vt = sqrt(vtx * vtx + vty * vty);
        if (vt <= v_max) {
            double wt = (fabs(w_exp) < 1e-9) ? 1.0 : pow(s_proj, w_exp);
            arr[n_kept].v = vt;
            arr[n_kept].w = wt;
            n_kept++;
            sum_w += wt;
            sum_wv += wt * vt;
            sum_wsg += wt * sqrt_gg;
            if (vt > 1.0) w10 += wt;
            if (vt > 1.2) w12 += wt;
            if (vt > 1.4142135623730951) w14 += wt;
        }
    }

    qsort(arr, (size_t)n_kept, sizeof(vw_t), cmp_vw);

    double targets[5] = {0.16, 0.25, 0.50, 0.75, 0.84};
    double qs[5] = {0, 0, 0, 0, 0};
    int ti = 0;
    double cum = 0.0;
    for (int i = 0; i < n_kept && ti < 5; i++) {
        cum += arr[i].w;
        double frac = cum / sum_w;
        while (ti < 5 && frac >= targets[ti]) {
            qs[ti] = arr[i].v;
            ti++;
        }
    }

    out_stats[0] = qs[2];
    out_stats[1] = sum_wv / sum_w;
    out_stats[2] = qs[0];
    out_stats[3] = qs[1];
    out_stats[4] = qs[3];
    out_stats[5] = qs[4];
    out_stats[6] = w10 / sum_w;
    out_stats[7] = w12 / sum_w;
    out_stats[8] = w14 / sum_w;
    out_stats[9] = sum_wsg / sum_w;

    free(arr);
}

/*
 * Fast C bootstrap of observed v_tilde AND empirical shifted-sky chance-alignment background subtraction!
 * out_boot[12]:
 *   [0] obs_med,       [1] boot_med_std,
 *   [2] bgsub_med,     [3] boot_bgsub_med_std,
 *   [4] obs_f12,       [5] boot_f12_std,
 *   [6] bgsub_f12,     [7] boot_bgsub_f12_std,
 *   [8] obs_f14,       [9] boot_f14_std,
 *   [10] bgsub_f14,    [11] boot_bgsub_f14_std
 */
static void compute_bgsub_stats(
    int n_obs, const double *obs_sorted,
    int n_bg, const double *bg_sorted, double bg_scale,
    double *med_out, double *f12_out, double *f14_out
) {
    /* Total net signal */
    double net_tot = (double)n_obs - bg_scale * (double)n_bg;
    if (net_tot < 5.0) {
        /* Fallback to raw if background-dominated */
        *med_out = obs_sorted[n_obs / 2];
        int c12 = 0, c14 = 0;
        for (int i = 0; i < n_obs; i++) {
            if (obs_sorted[i] > 1.2) c12++;
            if (obs_sorted[i] > 1.4142135623730951) c14++;
        }
        *f12_out = (double)c12 / n_obs;
        *f14_out = (double)c14 / n_obs;
        return;
    }

    /* Exact two-pointer CDF scan for 50% quantile of (CDF_obs - bg_scale * CDF_bg) */
    double target = 0.5 * net_tot;
    int j = 0;
    double med = obs_sorted[n_obs / 2];
    for (int i = 0; i < n_obs; i++) {
        double v = obs_sorted[i];
        while (j < n_bg && bg_sorted[j] <= v) j++;
        double net_cdf = (double)(i + 1) - bg_scale * (double)j;
        if (net_cdf >= target) {
            med = v;
            break;
        }
    }
    *med_out = med;

    int o12 = 0, o14 = 0, b12 = 0, b14 = 0;
    for (int i = 0; i < n_obs; i++) {
        if (obs_sorted[i] > 1.2) o12++;
        if (obs_sorted[i] > 1.4142135623730951) o14++;
    }
    for (int i = 0; i < n_bg; i++) {
        if (bg_sorted[i] > 1.2) b12++;
        if (bg_sorted[i] > 1.4142135623730951) b14++;
    }
    *f12_out = fmax(0.0, ((double)o12 - bg_scale * (double)b12) / net_tot);
    *f14_out = fmax(0.0, ((double)o14 - bg_scale * (double)b14) / net_tot);
}

void bootstrap_bin_bgsub(
    int n_obs,
    const double *vtilde_obs,
    int n_bg,
    const double *vtilde_bg,
    double bg_scale,
    int n_boot,
    uint64_t seed,
    double *out_boot
) {
    if (n_obs <= 0) {
        memset(out_boot, 0, 12 * sizeof(double));
        return;
    }
    rng_t rng;
    rng_seed(&rng, seed);

    double *o_tmp = (double *)malloc((size_t)n_obs * sizeof(double));
    double *b_tmp = (double *)malloc((size_t)(n_bg > 0 ? n_bg : 1) * sizeof(double));

    memcpy(o_tmp, vtilde_obs, (size_t)n_obs * sizeof(double));
    qsort(o_tmp, (size_t)n_obs, sizeof(double), cmp_double);
    if (n_bg > 0) {
        memcpy(b_tmp, vtilde_bg, (size_t)n_bg * sizeof(double));
        qsort(b_tmp, (size_t)n_bg, sizeof(double), cmp_double);
    }

    double obs_med = (n_obs % 2 == 1) ? o_tmp[n_obs / 2] : 0.5 * (o_tmp[n_obs / 2 - 1] + o_tmp[n_obs / 2]);
    int c12 = 0, c14 = 0;
    for (int i = 0; i < n_obs; i++) {
        if (o_tmp[i] > 1.2) c12++;
        if (o_tmp[i] > 1.4142135623730951) c14++;
    }
    double obs_f12 = (double)c12 / n_obs;
    double obs_f14 = (double)c14 / n_obs;
    double bgsub_med = obs_med, bgsub_f12 = obs_f12, bgsub_f14 = obs_f14;
    compute_bgsub_stats(n_obs, o_tmp, n_bg, b_tmp, bg_scale, &bgsub_med, &bgsub_f12, &bgsub_f14);

    double sm=0, s2m=0, sbm=0, s2bm=0, sf12=0, s2f12=0, sbf12=0, s2bf12=0, sf14=0, s2f14=0, sbf14=0, s2bf14=0;
    for (int b = 0; b < n_boot; b++) {
        int bc12 = 0, bc14 = 0;
        for (int i = 0; i < n_obs; i++) {
            double v = vtilde_obs[rng_u64(&rng) % (uint64_t)n_obs];
            o_tmp[i] = v;
            if (v > 1.2) bc12++;
            if (v > 1.4142135623730951) bc14++;
        }
        qsort(o_tmp, (size_t)n_obs, sizeof(double), cmp_double);
        if (n_bg > 0) {
            for (int i = 0; i < n_bg; i++) {
                b_tmp[i] = vtilde_bg[rng_u64(&rng) % (uint64_t)n_bg];
            }
            qsort(b_tmp, (size_t)n_bg, sizeof(double), cmp_double);
        }
        double m = (n_obs % 2 == 1) ? o_tmp[n_obs / 2] : 0.5 * (o_tmp[n_obs / 2 - 1] + o_tmp[n_obs / 2]);
        double f12 = (double)bc12 / n_obs;
        double f14 = (double)bc14 / n_obs;
        double bm, bf12, bf14;
        compute_bgsub_stats(n_obs, o_tmp, n_bg, b_tmp, bg_scale, &bm, &bf12, &bf14);

        sm += m; s2m += m * m;
        sbm += bm; s2bm += bm * bm;
        sf12 += f12; s2f12 += f12 * f12;
        sbf12 += bf12; s2bf12 += bf12 * bf12;
        sf14 += f14; s2f14 += f14 * f14;
        sbf14 += bf14; s2bf14 += bf14 * bf14;
    }

    double inv_b = 1.0 / n_boot;
    out_boot[0] = obs_med;
    out_boot[1] = sqrt(fmax(0.0, s2m * inv_b - (sm * inv_b) * (sm * inv_b)));
    out_boot[2] = bgsub_med;
    out_boot[3] = sqrt(fmax(0.0, s2bm * inv_b - (sbm * inv_b) * (sbm * inv_b)));
    out_boot[4] = obs_f12;
    out_boot[5] = sqrt(fmax(0.0, s2f12 * inv_b - (sf12 * inv_b) * (sf12 * inv_b)));
    out_boot[6] = bgsub_f12;
    out_boot[7] = sqrt(fmax(0.0, s2bf12 * inv_b - (sbf12 * inv_b) * (sbf12 * inv_b)));
    out_boot[8] = obs_f14;
    out_boot[9] = sqrt(fmax(0.0, s2f14 * inv_b - (sf14 * inv_b) * (sf14 * inv_b)));
    out_boot[10] = bgsub_f14;
    out_boot[11] = sqrt(fmax(0.0, s2bf14 * inv_b - (sbf14 * inv_b) * (sbf14 * inv_b)));

    free(o_tmp);
    free(b_tmp);
}
