"""Check the clock, independent observing events and denominators in the report."""

import unittest

import numpy as np
import pandas as pd

from analyze import OUT, clock, phase


class GroundReplay(unittest.TestCase):
    def test_tess_only_clock(self):
        period, epoch, _ = clock()
        self.assertAlmostEqual(period, 28.81389147, places=7)
        self.assertAlmostEqual(epoch, 2459337.14195844, places=6)
        cycles, hours = phase(epoch + np.array([-5, 0, 62]) * period)
        np.testing.assert_array_equal(cycles, [-5, 0, 62])
        np.testing.assert_allclose(hours, 0, atol=1e-8)

    def test_same_image_optical_visits(self):
        pairs = pd.read_csv(OUT / "matched-sub_ref.csv")
        core = pairs[pairs.hours.abs() <= 2]
        self.assertTrue(core.image.is_unique)
        self.assertEqual(len(core), 29)
        visits = core.groupby("cycle")[["neighbor", "target", "contrast"]].median()
        self.assertEqual(len(visits), 10)
        self.assertTrue((visits.neighbor > visits.target).all())
        self.assertAlmostEqual(visits.neighbor.median(), 12.01846, places=4)
        self.assertAlmostEqual(visits.target.median(), -2.02826, places=4)
        self.assertAlmostEqual(visits.contrast.median(), 13.63715, places=4)

    def test_resolved_infrared_event(self):
        tab = pd.read_csv(OUT / "vista-differential.csv")
        event = tab[tab.hours.abs() <= 2].sort_values("mjdobs")
        self.assertEqual(len(event), 2)
        self.assertEqual(event.cycle.nunique(), 1)
        self.assertEqual(set(event.ext), {5, 8})
        np.testing.assert_allclose(event.loss_pct, [15.7936, 12.6435], atol=0.001)
        controls = pd.read_csv(OUT / "vista-event-controls.csv")
        self.assertEqual(set(event.catid), set(controls.catid))
        self.assertTrue((controls.groupby("catid").sourceid.nunique() == 10).all())
        self.assertTrue((event.ambiguous_match == 0).all())

    def test_archive_coverage_and_timing_sensitivity(self):
        sky = pd.read_csv(OUT / "skymapper-coverage.csv")
        self.assertGreater(sky.hours.abs().min(), 2)
        fits = pd.read_csv(OUT / "vista-timing-sensitivity.csv")
        self.assertEqual(set(fits.omit_sector), {38, 64, 65, 99, 101})
        self.assertTrue(((fits.h_min > 0) & (fits.h_max < 2)).all())
