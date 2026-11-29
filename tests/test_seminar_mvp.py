"""Focused verification of the seminar audit and its public command."""

import csv
import hashlib
import json
import subprocess
import sys
import tempfile
import unittest
from collections import Counter
from decimal import Decimal
from pathlib import Path

import numpy as np

ROOT = Path(__file__).resolve().parents[1]
SCRIPTS = ROOT / "scripts"
sys.path.insert(0, str(SCRIPTS))

from seminar_mvp.cohorts import FIELDS, GROUPS, Participant, aggregate, define_cohorts, read_input
from seminar_mvp.contrast import audit_cohort, design_and_contrast, svd_diagnostics


def synthetic_row(site="A", group=("1", "1"), age="10", anatomy="ok"):
    return Participant(site, group, None if age is None else Decimal(age), True, False, anatomy)


class CohortTests(unittest.TestCase):
    def test_missing_covariates_and_edge_bins(self):
        rows = [
            synthetic_row(age="10"), synthetic_row(age="12.0"),
            synthetic_row(site="", group=("", "2"), age=None, anatomy="missing"),
        ]
        cohorts, flow, bounds = define_cohorts(rows)
        self.assertEqual(bounds, (Decimal("10.2"), Decimal("11.8")))
        self.assertEqual(flow["age_window"], {"included": 0, "age_missing": 1, "outside_window": 2})
        self.assertEqual(flow["anatomical_sensitivity"]["anatomy_missing"], 1)
        sites, ages, summaries, bins = aggregate(cohorts)
        self.assertEqual(bins, [10, 12])
        self.assertEqual(summaries["complete"]["n_with_incomplete_covariates"], 1)
        self.assertEqual(summaries["complete"]["missing_covariates"],
                         {"age": 1, "site": 1, "diagnosis": 1, "sex": 0})
        present = [row for row in ages if row["cohort"] == "complete" and row["n"]]
        self.assertEqual({row["age_lower"] for row in present}, {10, 12, None})
        self.assertTrue(any(row["n"] == 0 for row in sites))
        result, _, _ = audit_cohort(cohorts["complete"], ["A"])
        self.assertEqual((result["matrix_n"], result["excluded_covariates"]), (2, 1))

    def test_degenerate_and_empty_diagnostics(self):
        degenerate, support, shares = audit_cohort([synthetic_row()], ["A", "B"])
        self.assertEqual(degenerate["status"], "degenerate_contrast")
        self.assertEqual(degenerate["singleton_sites"], ["A"])
        self.assertEqual(len(support), 2 * 4 * 3)
        self.assertFalse(shares)
        absent, support, shares = audit_cohort([synthetic_row(age=None)], ["A"])
        self.assertEqual(absent["status"], "no_complete_covariates")
        self.assertFalse(support or shares)


class ContrastTests(unittest.TestCase):
    def test_full_rank_and_deficient_estimable_or_not_estimable(self):
        full = np.array([[2., 0.], [0., 4.], [0., 0.]])
        diagnostics, _, h = svd_diagnostics(full, np.array([1., 1.]))
        self.assertEqual(diagnostics[0]["rank"], 2)
        self.assertTrue(diagnostics[0]["estimable"])
        self.assertAlmostEqual(diagnostics[0]["variance_factor"], 5 / 16)
        np.testing.assert_allclose(h, [0.5, 0.25, 0])
        # A wide matrix has null directions even when every returned singular value is positive.
        deficient = np.array([[1., 0., 1.], [0., 1., 0.]])
        diagnostics, _, h = svd_diagnostics(deficient, np.array([1., 0., 1.]))
        self.assertTrue(all(row["estimable"] for row in diagnostics))
        self.assertEqual(diagnostics[0]["condition"], "infinite")
        np.testing.assert_allclose(h, [1, 0], atol=1e-12)
        diagnostics, _, h = svd_diagnostics(deficient, np.array([1., 0., -1.]))
        self.assertTrue(all(not row["estimable"] for row in diagnostics))
        self.assertTrue(all(row["variance_factor"] is None for row in diagnostics))
        self.assertIsNone(h)

    def test_site_reference_age_scale_and_column_scaling_preserve_h(self):
        rows = [synthetic_row(site, group, age) for site in ("A", "B")
                for group in GROUPS for age in ("9", "12", "16")]
        ages = [9, 16]
        weights = {"A": .5, "B": .5}
        w, contrast, _ = design_and_contrast(rows, ages, 12, 3, weights, "A")
        np.testing.assert_allclose(contrast, [0] * 7 + [7 / 3, 0], atol=1e-12)
        result, _, h = svd_diagnostics(w, contrast)
        self.assertTrue(result[0]["estimable"])
        w2, c2, _ = design_and_contrast(rows, ages, 10, 8, weights, "B")
        multipliers = np.linspace(.5, 2, w2.shape[1])
        alternate, _, h2 = svd_diagnostics(w2 * multipliers, c2 * multipliers)
        self.assertTrue(alternate[0]["estimable"])
        np.testing.assert_allclose(h, h2, atol=1e-12)
        np.testing.assert_allclose(w.T @ h, contrast, atol=1e-12)

    def test_site_intercept_can_make_contrast_non_estimable(self):
        rows = []
        for group in GROUPS:
            for age in ("10", "12", "14"):
                # The female ASD group's age behavior can coincide with an
                # extra site if each age in that group is exclusive to one site.
                site = f"exclusive-{age}" if group == ("1", "2") else "A"
                rows.append(synthetic_row(site, group, age))
        result, _, shares = audit_cohort(rows, ["A", "exclusive-10", "exclusive-12", "exclusive-14"])
        self.assertEqual(result["status"], "not_estimable")
        self.assertEqual(len(result["singleton_sites"]), 3)
        self.assertFalse(shares)


class CommandTests(unittest.TestCase):
    def test_real_command_round_trip_and_duplicate_rejection(self):
        with tempfile.TemporaryDirectory() as tmp:
            directory = Path(tmp)
            source = directory / "input.csv"
            records = [
                (f"subject-{i}", f"file-{i}", s, dx, sex, age, "1", "68", "1", "0", "OK", "OK")
                for i, (s, (dx, sex), age) in enumerate(
                    (s, g, a) for s in ("A", "B") for g in GROUPS for a in ("10", "14", "18")
                )
            ]
            with source.open("w", newline="") as stream:
                writer = csv.writer(stream)
                writer.writerow((*FIELDS, "lh_fixture_thickness_mm"))
                writer.writerows((*record, "DO NOT USE ME") for record in records)

            def run(output):
                return subprocess.run(
                    [sys.executable, str(SCRIPTS / "build_seminar_mvp.py"),
                     "--input", str(source), "--output", str(output)],
                    capture_output=True, text=True,
                )

            output = directory / "report"
            result = run(output)
            self.assertEqual(result.returncode, 0, result.stderr)
            summary = json.loads((output / "summary.json").read_text())
            self.assertEqual(len(summary["artifact_sha256"]), 14)
            self.assertEqual(summary["cohorts"]["complete"]["n"], len(records))
            self.assertEqual(summary["contrast"]["complete"]["status"], "estimable")
            for name, digest in summary["artifact_sha256"].items():
                self.assertEqual(hashlib.sha256((output / name).read_bytes()).hexdigest(), digest)
            for path in output.glob("*.csv"):
                self.assertNotIn("subject-", path.read_text())
            self.assertEqual((output / "report.html").read_text().count("data:image/svg+xml;base64,"), 3)
            self.assertNotEqual(run(output).returncode, 0)

            with source.open("a", newline="") as stream:
                csv.writer(stream).writerow((*records[0], "DO NOT USE ME"))
            with self.assertRaisesRegex(ValueError, "duplicado"):
                read_input(source)
            bad = directory / "bad"
            failure = run(bad)
            self.assertNotEqual(failure.returncode, 0)
            self.assertIn("duplicado", failure.stderr)
            self.assertNotIn(records[0][0], failure.stderr)
            self.assertFalse(bad.exists())


if __name__ == "__main__":
    unittest.main()
