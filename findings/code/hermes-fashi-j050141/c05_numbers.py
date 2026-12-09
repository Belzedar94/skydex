"""C05: every derived number quoted in the note, from the source values (sources in CHECKS.md)."""
import math
from astropy.coordinates import SkyCoord
import astropy.units as u
gal = SkyCoord(75.434003, 50.129957, unit="deg")          # galaxy centre (visual, Oct vetting)
hi = SkyCoord(75.42447, 50.12829, unit="deg")             # FASHI DR2 centroid
at = SkyCoord(75.4325, 50.133461, unit="deg")             # AT 2017fuj (TNS)
star = SkyCoord(75.43404326770973, 50.128690233191485, unit="deg")  # Gaia DR3 256579422121181312
plx = 2.7615277006887005
D = 84.0  # Mpc, FASHI DR2 'distance'
kpc_per_arcsec = D * 1e3 / 206264.8
print("galaxy centre sexagesimal:", gal.to_string("hmsdms", sep=":", precision=1))
print("galaxy l,b: %.3f %+.3f" % (gal.galactic.l.deg, gal.galactic.b.deg))
print("AT 2017fuj sexagesimal:", at.to_string("hmsdms", sep=":", precision=2))
print("galaxy - HI offset: %.1f arcsec" % gal.separation(hi).arcsec)
print("galaxy - star offset: %.2f arcsec, PA %.0f deg" % (gal.separation(star).arcsec, gal.position_angle(star).deg))
print("star distance: %.0f pc" % (1000 / plx))
s = gal.separation(at).arcsec
print("AT - galaxy: %.1f arcsec, PA %.0f deg, %.2f kpc projected" % (s, gal.position_angle(at).deg, s * kpc_per_arcsec))
print("1.5 arcmin = %.1f kpc ; 30 arcsec = %.1f kpc" % (90 * kpc_per_arcsec, 30 * kpc_per_arcsec))
print("W50/2 = %.1f km/s" % (382.18 / 2))
ebv_sf = 0.6246; RG = 2.740
AG = RG * ebv_sf
mu = 5 * math.log10(D * 1e6) - 5
print("A_G = %.3f ; mu = %.3f" % (AG, mu))
for m in (17.47, 17.52, 17.55):
    print("  G=%.2f -> M_G = %.2f" % (m, m - mu - AG))
print("  distance error 6.3 Mpc -> dmu = %.2f" % (5 / math.log(10) * 6.3 / 84.0))
jd_last_nd, jd_disc, jd_late = 2457833.25730, 2457961.68530, 2458015.42840
print("gap last non-detection (Gaia LC 2017-03-20 18:10) -> discovery: %.1f d" % (jd_disc - jd_last_nd))
print("gap TNS last non-det (JD 2457833.2559954) -> TNS disc (2457961.6839931): %.1f d" % (2457961.6839931 - 2457833.2559954))
print("decline: %.2f-%.2f mag in %.1f d" % (19.67 - 17.55, 19.69 - 17.52, jd_late - jd_disc))
S14, S144 = 4.0, 14.2623510573417
alpha = math.log(S14 / S144) / math.log(1400 / 144)
print("spectral index 144 MHz - 1.4 GHz: %.3f" % alpha)
Dcm = D * 3.0857e24
L14 = 4 * math.pi * Dcm**2 * S14 * 1e-26   # erg/s/Hz
print("L1.4 = %.2e erg/s/Hz = %.2e W/Hz ; SFR(Murphy+11, 6.35e-29) = %.2f Msun/yr" % (L14, L14 * 1e-7, 6.35e-29 * L14))
lot = SkyCoord(75.4364242458811, 50.1310010766249, unit="deg"); nv = SkyCoord("05h01m44.61s", "+50d07m51.1s")
print("LoTSS offset %.1f arcsec ; NVSS offset %.1f arcsec" % (gal.separation(lot).arcsec, gal.separation(nv).arcsec))
w = SkyCoord(75.36208, 50.11297, unit="deg")  # 2MASX J05012690+5006467 approx (2MASX VII/233 row: 75.362122 +50.112995)
w = SkyCoord(75.362122, 50.112995, unit="deg")
print("2MASX J05012690+5006467 - galaxy: %.1f arcsec = %.2f arcmin" % (gal.separation(w).arcsec, gal.separation(w).arcmin))
print("logM_HI check 2.356e5 D^2 S: %.3f" % math.log10(2.356e5 * D**2 * 8.82656))
