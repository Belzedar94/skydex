"""Rebuild the TIC 66955501 eclipse timings from six public archive products."""

import argparse
from hashlib import sha256
import json
from pathlib import Path
from types import SimpleNamespace
from urllib.request import urlopen

import numpy as np
import pandas as pd
from astropy.utils import iers

from tess import reconstruct, projected_delay
from timing import fit_ground, prepare, timing_kernel
from ztf import prepare as prepare_ztf

HERE = Path(__file__).resolve().parent
iers.conf.auto_download = False
iers.conf.auto_max_age = None


def fetch_inputs(inputs, cache):
    cache.mkdir(parents=True, exist_ok=True)
    for item in inputs:
        path = cache / item["file"]
        if path.exists():
            body = path.read_bytes()
        else:
            with urlopen(item["url"], timeout=90) as response:
                body = response.read()
        actual = sha256(body).hexdigest()
        if actual != item["sha256"]:
            raise ValueError(
                f"{path.name}: archive bytes differ from sources.json ({actual})"
            )
        if not path.exists():
            path.write_bytes(body)


def reduce_survey(survey, observations, clock, config, scales):
    rows = []
    for year, observations_in_year in observations.groupby("year"):
        for conjunction in ["both", "1", "2"]:
            timing = fit_ground(
                observations_in_year, conjunction, int(year), survey, clock
            )
            if timing is None or not timing["usable"]:
                continue
            dates, weights = timing_kernel(
                observations, SimpleNamespace(**timing), clock
            )
            if not np.isfinite(weights).all():
                continue
            row = {
                "survey": survey,
                "year": int(year),
                "conjunction": conjunction,
                **{
                    k: timing[k]
                    for k in (
                        "bjd_effective",
                        "shift_min",
                        "sigma68_min",
                        "n_frames",
                        "n_nights",
                    )
                },
            }
            for name, column in [("true", "orbit_min"), ("wrong", "control_min")]:
                geometry = SimpleNamespace(**config[f"{name}_orbit"])
                delay = projected_delay(geometry, dates - 2457000)
                row[column] = float(weights @ delay) * scales[name]
            rows.append(row)
    return rows


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--cache", type=Path, default=Path("cache"))
    parser.add_argument("--output", type=Path, default=Path("reduced"))
    parser.add_argument(
        "--compare",
        type=Path,
        help="Check all usable timings against a published season-timings.csv",
    )
    args = parser.parse_args()
    config = json.loads((HERE / "sources.json").read_text())
    fetch_inputs(config["inputs"], args.cache)
    args.output.mkdir(parents=True, exist_ok=True)
    clock, scales = reconstruct(args.cache, config)
    pd.DataFrame({"phase": clock.phase, "flux": clock.model}).to_csv(
        args.output / "template.csv", index=False
    )
    (args.output / "scales.json").write_text(json.dumps(scales, indent=2) + "\n")
    # The ground reductions read a serialized CSV template, as in the original run.
    parsed = pd.read_csv(args.output / "template.csv")
    clock.phase, clock.model = parsed.phase.to_numpy(), parsed.flux.to_numpy()
    rows = []
    for product in ["sub_ref", "red"]:
        obs = prepare(product, args.cache, clock)
        seasons = reduce_survey("ASAS-SN", obs, clock, config, scales)
        if product == "sub_ref":
            rows.extend(seasons)
        else:
            pd.DataFrame(seasons).to_csv(
                args.output / "direct-timings.csv", index=False
            )
    obs, metadata = prepare_ztf(args.cache / "ztf.csv", config["target"], clock)
    rows.extend(reduce_survey("ZTF", obs, clock, config, scales))
    frame = pd.DataFrame(rows)
    frame.to_csv(args.output / "season-timings.csv", index=False)
    if args.compare:
        keys = ["survey", "year", "conjunction"]
        expected = (
            pd.read_csv(args.compare, dtype={"conjunction": str})
            .set_index(keys)
            .sort_index()
        )
        actual = frame.set_index(keys).sort_index()
        pd.testing.assert_index_equal(actual.index, expected.index)
        for column in ["n_frames", "n_nights"]:
            np.testing.assert_array_equal(actual[column], expected[column])
        for column in ["shift_min", "sigma68_min", "orbit_min", "control_min"]:
            np.testing.assert_allclose(
                actual[column], expected[column], rtol=0, atol=1e-5
            )
        np.testing.assert_allclose(
            actual.bjd_effective, expected.bjd_effective, rtol=0, atol=2e-6
        )
        print(f"Matched {len(actual)} published seasonal measurements")
    print(frame[frame.conjunction == "both"].groupby("survey").size().to_string())
    print("ZTF retained exposures:", metadata["used_after_clipping"])


if __name__ == "__main__":
    main()
