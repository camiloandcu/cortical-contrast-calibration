import unittest
from decimal import Decimal

import numpy as np
from numpy.testing import assert_allclose, assert_array_equal

from scripts.cortical_benchmark.combat import harmonize
from scripts.cortical_benchmark.controls import audit_designs, ols_control
from scripts.cortical_benchmark.design import Population, SHORT, WIDE, build_design
from scripts.cortical_benchmark.generation import (
    SIGNS, bootstrap_draw, create_scenario, derive_seed, fit_reference,
)
from scripts.cortical_benchmark.inference import bootstrap_intervals, bootstrap_study
from scripts.cortical_benchmark.models import FitFailure, gls, ols
from scripts.seminar_mvp.cohorts import GROUPS, Participant


class CorticalBenchmarkTest(unittest.TestCase):
    def setUp(self):
        rows = [
            Participant(site, group, Decimal(age), True, False, "missing")
            for site, ages in (("a", (11, 14, 18, 20, 23)),
                               ("b", (9, 13, 16, 19, 21)),
                               ("c", (10, 15, 17, 20, 22)))
            for group in GROUPS for age in ages
        ]
        self.population = Population.from_rows(rows)
        self.design = build_design(self.population, (WIDE, SHORT))
        rng = np.random.default_rng(32)
        self.y = (2.5 + self.design.joint @ rng.normal(0, 0.08, (self.design.joint.shape[1], 68))
                  + np.array([0.07, 0.11, 0.10])[self.design.sites, None]
                  * rng.normal(size=(len(rows), 68)))

    def test_ols_joint_inference_and_designs(self):
        self.assertLess(ols_control(self.design)["maximum_interval_error"], 1e-10)
        audits, matrices, hashes = audit_designs(self.population)
        self.assertEqual(len(matrices), 18)
        self.assertEqual(set(matrices), set(hashes))
        self.assertIn("age2:female:asd", audits["observed_quadratic"]["models"]["H1"])
        self.assertNotIn("age:female:asd", audits["observed_quadratic"]["models"]["H0"])

    def test_gls_refits_with_final_weights_and_reports_unconverged_regions(self):
        w, l, site = self.design.joint, self.design.contrast, self.design.sites
        result = gls(w, self.y, l, site)
        self.assertTrue(np.all(result.status == "ok"))
        for region in (0, 15, 67):
            weight = 1 / np.sqrt(result.site_variance[site, region])
            beta = np.linalg.lstsq(weight[:, None] * w, weight * self.y[:, region], rcond=None)[0]
            inverse = np.linalg.pinv(weight[:, None] * w)
            assert_allclose(result.estimate.point[:, region], l @ beta, atol=1e-10)
            assert_allclose(result.estimate.standard_error[:, region],
                            np.linalg.norm(l @ inverse, axis=1), atol=1e-10)
        failed = gls(w, self.y, l, site, max_iterations=1)
        self.assertIn("max_iterations", failed.status)
        self.assertTrue(np.isnan(failed.estimate.point[:, failed.status != "ok"]).all())

    def test_combat_shape_and_rank_failures_are_explicit(self):
        d = self.design
        matrix, _ = d.protection("H0")
        adjusted = harmonize(self.y, matrix, d.sites)
        self.assertEqual(adjusted.shape, self.y.shape)
        self.assertTrue(np.isfinite(adjusted).all())
        with self.assertRaisesRegex(FitFailure, "expected_68_regions"):
            harmonize(self.y[:, :3], matrix, d.sites)
        with self.assertRaisesRegex(FitFailure, "rank_incompatible"):
            ols(np.column_stack((matrix, matrix[:, 0])), self.y, d.contrast)
        with self.assertRaisesRegex(FitFailure, "combat_max_iterations"):
            harmonize(self.y, matrix, d.sites, max_iterations=0)

    def test_estimable_contrast_can_fail_software_rank_requirement(self):
        rows = [
            Participant(site, (diagnosis, sex), Decimal(age), True, False, "missing")
            for site, sex in (("a", "1"), ("b", "2"))
            for diagnosis in ("1", "2") for age in (10, 12, 14, 16, 18, 20, 22)
        ]
        audits, _, _ = audit_designs(Population.from_rows(rows))
        audit = audits["observed_linear"]
        self.assertTrue(audit["contrasts"][0]["diagnostics"][0]["estimable"])
        self.assertEqual(audit["software_status"]["E1"], "rank_incompatible")
        self.assertFalse(audit["accepted"])

    def test_a_d_pair_and_bootstrap_streams(self):
        d = self.design
        reference, result = fit_reference(d, self.y)
        residuals = (self.y - result.mean) / reference.relative_scale[d.sites]
        a = create_scenario("A04", "control", d, self.population, reference, residuals)
        restricted = create_scenario("D02", "control", d, self.population, reference, residuals)
        assert_array_equal(a.draw(3)[restricted.design_indices], restricted.draw(3))
        truth = 0.15 * SIGNS * reference.sigma * (3.8 / 8.4)
        assert_allclose(restricted.truth()[0], truth, atol=1e-12)
        with self.assertRaisesRegex(ValueError, "Reserved"):
            create_scenario("E01", "evaluation",
                            d, self.population, reference, residuals)
        with self.assertRaisesRegex(ValueError, "Reserved"):
            bootstrap_study(d, self.y, "control", "E01", 1, 1)
        phase_keys = [derive_seed(phase, "A04", 1, 1, "bootstrap-error")
                      for phase in ("control", "pilot", "evaluation", "reserve")]
        self.assertEqual(len(set(phase_keys)), 4)
        draw = bootstrap_draw(reference, result, d, "control", "A04", 1, 1)
        assert_array_equal(draw, bootstrap_draw(reference, result, d, "control", "A04", 1, 1))

    def test_bootstrap_gate_and_interval_centers(self):
        estimate = np.broadcast_to(2.0, (3, 1, 68))
        values = np.broadcast_to(np.linspace(1, 2, 20)[:, None, None, None],
                                 (20, *estimate.shape)).copy()
        values[-1, 0, 0, 1] = np.inf
        values[:2, 0, 0, 2] = np.nan
        plugin = np.broadcast_to(1.5, (1, 68))
        basic, corrected, valid = bootstrap_intervals(estimate, values, plugin)
        self.assertEqual(valid[0, 0, 1], 19)
        self.assertTrue(np.isfinite(corrected[0, :, 0, 1]).all())
        self.assertTrue(np.isnan(corrected[0, :, 0, 2]).all())
        assert_allclose(basic - corrected, np.where(np.isfinite(basic), 0.5, np.nan))

    def test_reference_failure_retains_valid_conventional_estimates(self):
        self.y[:, 0] = self.y[0, 0]
        result = bootstrap_study(self.design, self.y, "control", "A04", 1, 3)
        self.assertEqual(result.reference_failure, "reference_gls_failed")
        self.assertTrue(np.isfinite(result.observed.point[0, :, 1:]).all())
        self.assertTrue(np.isfinite(result.observed.conventional[0, :, :, 1:]).all())
        self.assertTrue(np.isnan(result.points).all())
        self.assertTrue(np.all(result.status == "not_attempted"))

    def test_bootstrap_keeps_convergence_and_site_parameters_for_each_fit(self):
        result = bootstrap_study(self.design, self.y, "control", "A04", 1, 3)
        self.assertEqual(result.status.shape, (3, 3, 68))
        self.assertTrue(np.all(result.status == "ok"))
        self.assertTrue(np.all(result.iterations > 0))
        self.assertEqual(result.site_variance.shape, (3, 3, 3, 68))
        self.assertTrue(np.all(result.site_variance > 0))
        self.assertTrue(np.isfinite(result.site_location).all())


if __name__ == "__main__":
    unittest.main()
