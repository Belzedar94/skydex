"""Condense ../data/full_results.json into ../results.json with robust statistics per control set.

    python -I summarize.py

Control sets:
  all      every vetted control with a DR3 XP sampled spectrum (55)
  matched  controls within 150 K (GSP-Spec Teff), 0.25 dex ([M/H]) and 0.4 dex (log g) of the target
  core     the ten hand-picked closest matches in GSP-Phot parameters, BP-RP and G
For each scenario: where the target's beta_hat falls in the null (controls as observed) and in the
injected distribution (controls + that scenario's pair). Robust z uses median and 1.4826 x MAD.
"""
import csv
import json
from pathlib import Path

import numpy as np
from scipy import stats

HERE = Path(__file__).resolve().parent
D = HERE.parent / "data"


def rob(x):
    m = float(np.median(x))
    return m, float(1.4826 * np.median(np.abs(x - m)))


def block(bt, nb, ib):
    nm, ns = rob(nb)
    im, isd = rob(ib)
    n = len(nb)
    # empirical one-sided p that a scenario star would give beta_hat <= target (add-one smoothing)
    p_emp = (np.sum(ib <= bt) + 1) / (n + 1)
    return {
        "n": n,
        "null_median": nm, "null_robust_sd": ns, "null_mean": float(nb.mean()), "null_sd": float(nb.std(ddof=1)),
        "excess_z_robust": (bt - nm) / ns, "target_percentile_in_null": float(np.mean(nb < bt)),
        "injected_median": im, "injected_robust_sd": isd,
        "exclusion_z_robust": (im - bt) / isd,
        "exclusion_p_empirical": float(p_emp),
        "exclusion_z_empirical": float(stats.norm.isf(p_emp)),
    }


def main():
    R = json.load(open(D / "full_results.json"))
    st = {r["source_id"]: r for r in csv.DictReader(open(D / "stars.csv"))}
    tg = str(R["target"])
    T = st[tg]

    def matched(k):
        s = st[k]
        return (abs(float(s["teff_gspspec_calib"]) - float(T["teff_gspspec_calib"])) < 150
                and abs(float(s["mh_gspspec_calib"]) - float(T["mh_gspspec_calib"])) < 0.25
                and abs(float(s["logg_gspspec_calib"]) - float(T["logg_gspspec_calib"])) < 0.4)

    out = {"target": tg, "method": __doc__.strip(), "configs": {}}
    for cn, C in R["configs"].items():
        used = C["controls_used"]
        sets = {"all": used, "matched": [k for k in used if matched(k)], "core": C["core_controls_used"]}
        # model-light "blue index": mean single-giant residual at 400-450 nm minus that at 550-900 nm
        lab = C["_labels"]
        lam = np.array([float(l.split()[1]) if l.startswith("XP") else np.nan for l in lab])
        bl, rd = (lam >= 400) & (lam <= 450), (lam >= 550) & (lam <= 900)
        bi = {k: float(np.mean(np.array(v)[bl]) - np.mean(np.array(v)[rd])) for k, v in C["_resid"].items()}
        blue = {}
        for name, ks in sets.items():
            arr = np.array([bi[k] for k in ks])
            m, sd = rob(arr)
            blue[name] = {"target": bi[tg], "controls_median": m, "controls_robust_sd": sd,
                          "z_robust": (bi[tg] - m) / sd, "target_percentile": float(np.mean(arr < bi[tg]))}
        oc = {"config": C["config"], "control_sets": {k: len(v) for k, v in sets.items()}, "blue_index_400_450": blue,
              "target_single_giant_fit": C["stars"][tg]["corrected_single"], "scenarios": {}}
        for sn, s in C["scenarios"].items():
            bt = s["target_beta_hat"]
            rec = {"component_mass": s["m_comp"], "pair_teff": round(s["teff_pair"]), "pair_radius": s["r_pair"],
                   "beta_G_predicted": s["beta_G_pred"], "target_beta_hat": bt,
                   "target_beta_err_formal": s["target_beta_err_formal"],
                   "target_dchi2_fixed_pair_vs_none": s["target_dchi2_fixed_pair_vs_none"],
                   "regression_z": s["regression"]["z_target_vs_prediction"]}
            for name, ks in sets.items():
                nb = np.array([s["controls_beta_hat"][k] for k in ks])
                ib = np.array([s["injected_beta_hat"][k] for k in ks])
                rec[name] = block(bt, nb, ib)
            oc["scenarios"][sn] = rec
        out["configs"][cn] = oc
    json.dump(out, open(HERE.parent / "results.json", "w"), indent=1)

    for cn, oc in out["configs"].items():
        print(cn, oc["control_sets"], {k: (round(v["z_robust"], 2), v["target_percentile"]) for k, v in oc["blue_index_400_450"].items()})
        for sn, r in oc["scenarios"].items():
            line = f"  {sn:32s} Tp={r['pair_teff']:5d} bpred={r['beta_G_predicted']:.3f} bt={r['target_beta_hat']:+.4f}"
            for name in ("all", "matched", "core"):
                b = r[name]
                line += (f" | {name[:3]} exc={b['excess_z_robust']:+.1f} pct={b['target_percentile_in_null']:.2f}"
                         f" excl_rz={b['exclusion_z_robust']:+.1f} p_emp={b['exclusion_p_empirical']:.3f}")
            print(line)


if __name__ == "__main__":
    main()
