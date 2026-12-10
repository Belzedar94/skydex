"""Compare fixed Gaia orbit predictions with independent ground-based spectra."""

import csv
import json
import math
import xml.etree.ElementTree as ET
from pathlib import Path


ROOT = Path(__file__).parent
SURVEY = ROOT
PRIMARY = "2824926954109916416"
SECONDARY = "2824926954109635968"
REF_EPOCH_JD = 2451545 + 17.5 * 365.25


def read_csv(path):
    with path.open() as handle:
        return list(csv.DictReader(handle))


def orbit_table(filename, kind):
    return {r["source_id"]: r for r in read_csv(SURVEY / filename)
            if r["solution_type"] == kind}


def predict(jd, orbit, k, gamma=0):
    period = float(orbit["period"])
    argument = math.radians(float(orbit["arg_periastron"]))
    e = float(orbit["eccentricity"])
    periastron = REF_EPOCH_JD + float(orbit["t_periastron"])
    mean = (2 * math.pi * (jd - periastron) / period + math.pi) % (2 * math.pi) - math.pi
    eccentric = mean
    for _ in range(24):
        eccentric -= (eccentric - e * math.sin(eccentric) - mean) / (1 - e * math.cos(eccentric))
    true = math.atan2(math.sqrt(1 - e**2) * math.sin(eccentric), math.cos(eccentric) - e)
    return gamma + k * (math.cos(true + argument) + e * math.cos(argument))


def remove_group_means(values, groupings):
    groups = {}
    for value, name in zip(values, groupings):
        groups.setdefault(name, []).append(value)
    means = {name: sum(group) / len(group) for name, group in groups.items()}
    return [value - means[name] for value, name in zip(values, groupings)]


def rms_with_offsets(residuals, groupings):
    centered = remove_group_means(residuals, groupings)
    return math.sqrt(sum(x * x for x in centered) / len(centered))


astro = orbit_table("gaia-orbit-elements.csv", "OrbitalAlternative")
combined = orbit_table("gaia-orbit-elements.csv", "AstroSpectroSB1")
gamma_k = orbit_table("gaia-orbit-velocities.csv", "AstroSpectroSB1")
a_amp = float(gamma_k[PRIMARY]["semi_amplitude_primary"])
b_amp = float(gamma_k[SECONDARY]["semi_amplitude_primary"])
marvels = read_csv(SURVEY / "sdss-marvels.csv")
primary_predictions = [predict(float(r["fcjd"]), astro[PRIMARY], a_amp) for r in marvels]
secondary_predictions = [predict(float(r["fcjd"]), astro[SECONDARY], b_amp) for r in marvels]
measured = [float(r["rv"]) / 1000 for r in marvels]
group = [r["plateid"] + "_" + r["beam"] for r in marvels]
plate = [r["plateid"] for r in marvels]
beam = [r["beam"] for r in marvels]
primary_residuals = [y - p for y, p in zip(measured, primary_predictions)]
secondary_residuals = [y - p for y, p in zip(measured, secondary_predictions)]
centred_rv = remove_group_means(measured, group)
centred_b_orbit = remove_group_means(secondary_predictions, group)
b_scale = sum(x * y for x, y in zip(centred_b_orbit, centred_rv)) / sum(x**2 for x in centred_b_orbit)
rescaled_b_residuals = [y - b_scale * p for y, p in zip(measured, secondary_predictions)]
marvels_checks = {
    "number_of_visits": len({r["fcjd"] for r in marvels}),
    "number_of_plates": len(set(plate)),
    "single_offset_rms_kms": rms_with_offsets(primary_residuals, ["all"] * len(marvels)),
    "per_beam_offset_rms_kms": rms_with_offsets(primary_residuals, beam),
    "per_plate_and_beam_offset_rms_kms": rms_with_offsets(primary_residuals, group),
    "constant_per_plate_and_beam_rms_kms": rms_with_offsets(measured, group),
    "secondary_orbit_per_plate_and_beam_rms_kms": rms_with_offsets(secondary_residuals, group),
    "secondary_orbit_free_scale_per_plate_and_beam_rms_kms": rms_with_offsets(rescaled_b_residuals, group),
}


def unblended_secondary_check():
    gaia = read_csv(SURVEY / "gaia-rv-b.csv")
    valid = [row for row in gaia if row["source_id"] == SECONDARY and
             row["rv_validity_flag"] == "true" and row["rv_invalid_reason"] == "0" and
             int(row["radial_velocity_status"]) & ((1 << 55) | (1 << 56)) == 0]
    estimates = {}
    for template_sid in (PRIMARY, SECONDARY):
        x = [predict(float(r["obs_time_rv"]) + 2455197.5, astro[template_sid], 1)
             for r in valid]
        y = [float(r["radial_velocity"]) for r in valid]
        weights = [1 / float(r["radial_velocity_error"])**2 for r in valid]
        weight = sum(weights)
        mx = sum(w * p for p, w in zip(x, weights)) / weight
        my = sum(w * v for v, w in zip(y, weights)) / weight
        denom = sum(w * (p - mx)**2 for p, w in zip(x, weights))
        amplitude = sum(w * (p - mx) * (v - my) for p, v, w in zip(x, y, weights)) / denom
        residuals = [v - my - amplitude * (p - mx) for v, p in zip(y, x)]
        estimates[template_sid] = {
            "fitted_scale_kms": amplitude,
            "fit_chi2": sum(w * r**2 for r, w in zip(residuals, weights)),
            "n": len(valid),
        }
    return estimates


lamost = []
table = ET.parse(ROOT / "evidence" / "lamost-dr12-lrs-cone.xml").find(".//{*}TABLE")
fields = [field.attrib["name"] for field in table.findall("{*}FIELD")]
for tr in table.findall(".//{*}TR"):
    row = dict(zip(fields, (td.text for td in tr)))
    sid = row["gaia_source_id"]
    velocity = float(row["rv"])
    error = float(row["rv_err"])
    fitted = gamma_k[sid]
    predicted = predict(
        float(row["mjd"]) + 2400000.5, combined[sid],
        float(fitted["semi_amplitude_primary"]), float(fitted["center_of_mass_velocity"])
    )
    lamost.append({
        "source_id": sid, "date": row["obsdate"], "obsid": row["obsid"],
        "spectral_class": row["subclass"], "rv_kms": velocity, "error_kms": error,
        "gaia_predicted_rv_kms": predicted, "residual_over_lamost_error": (velocity - predicted) / error,
    })

amplitude_checks = {}
for sid in (PRIMARY, SECONDARY):
    row = astro[sid]
    fitted = gamma_k[sid]
    k = float(fitted["semi_amplitude_primary"])
    a0 = float(row["semi_major_axis"])
    e = float(row["eccentricity"])
    i = math.radians(float(row["inclination"]))
    period = float(row["period"])
    parallax = float(row["parallax"])
    angular_a1 = k * (period * 86400) * math.sqrt(1 - e**2) * parallax / (
        2 * math.pi * math.sin(i) * 149597870.7
    )
    amplitude_checks[sid] = {
        "photocenter_semimajor_axis_mas": a0,
        "rv_implied_primary_semimajor_axis_mas": angular_a1,
        "maximum_nominal_astrometric_rvs_shift_kms": .146 * a0 * (1 + e),
        "observed_rv_semiamplitude_kms": k,
    }

result = {
    "marvels": marvels_checks,
    "gaia_secondary_velocity_template_tests": unblended_secondary_check(),
    "lamost": lamost,
    "amplitude_checks": amplitude_checks,
}
(ROOT / "external-rv-checks.json").write_text(json.dumps(result, indent=2) + "\n")
print(json.dumps(result, indent=2))
