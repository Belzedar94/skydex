"""Recompute, from the four ADES files exactly as submitted to the MPC, the linear motion,
fit residuals, arc and median AB magnitude of each candidate (no network, standard library only)."""
import glob, math, os, re, statistics
from datetime import datetime

HERE = os.path.dirname(os.path.abspath(__file__))
for path in sorted(glob.glob(os.path.join(HERE, "PBR*_ades.psv"))):
    rows = [l.rstrip("\n").split("|") for l in open(path) if l.startswith("PBR")]
    t = [datetime.fromisoformat(r[9].replace("Z", "+00:00")).timestamp() / 3600.0 for r in rows]
    ra = [float(r[10]) for r in rows]; de = [float(r[11]) for r in rows]
    t0, ra0, de0 = t[0], ra[0], de[0]; c = math.cos(math.radians(de0))
    x = [(a - ra0) * c * 3600 for a in ra]; y = [(d - de0) * 3600 for d in de]; tt = [v - t0 for v in t]
    def fit(z):
        mt, mz = statistics.mean(tt), statistics.mean(z)
        b = sum((a - mt) * (q - mz) for a, q in zip(tt, z)) / sum((a - mt) ** 2 for a in tt)
        return b, mz - b * mt
    (vx, ax), (vy, ay) = fit(x), fit(y)
    res = [math.hypot(xi - (ax + vx * ti), yi - (ay + vy * ti)) for xi, yi, ti in zip(x, y, tt)]
    mags = {}
    for r in rows:
        m = re.search(r"(F\d+) AB ([\d.]+)", r[-1])
        if m: mags.setdefault(m.group(1), []).append(float(m.group(2)))
    print(f"{rows[0][0]}: n={len(rows)} arc={tt[-1]:.2f} h  rate=({vx:.3f}, {vy:.3f}) arcsec/h  "
          f"speed={math.hypot(vx, vy):.3f}  PA={math.degrees(math.atan2(vx, vy)) % 360:.1f} deg  "
          f"rms={math.sqrt(statistics.mean([r*r for r in res])):.3f} arcsec  "
          + "  ".join(f"{k} AB {statistics.median(v):.2f}" for k, v in mags.items()))
