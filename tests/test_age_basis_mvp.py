"""Checks for the paired fixed-age basis audit."""

import csv
import json
import subprocess
import sys
import tempfile
import unittest
from decimal import Decimal
from pathlib import Path

import numpy as np

ROOT = Path(__file__).resolve().parents[1]
SCRIPTS = ROOT / "scripts"
sys.path.insert(0, str(SCRIPTS))

from seminar_mvp.age_basis import compare_bases
from seminar_mvp.cohorts import FIELDS, GROUPS, Participant
from seminar_mvp.contrast import design_and_contrast


def make_rows(ages):
    return [Participant(site, group, Decimal(age), True, False, "ok")
            for site in ("A", "B") for group in GROUPS for age in ages]


class AgeBasisTests(unittest.TestCase):
    def test_quadratic_is_orthogonal_and_correct_sign(self):
        rows = make_rows((10, 11, 14, 18))
        ages = (11, 14)
        values = [float(row.age) for row in rows]
        center, scale = float(np.mean(values)), float(np.std(values))
        w, contrast, terms = design_and_contrast(
            rows, ages, center, scale, {"A": .5, "B": .5}, "A", quadratic=True,
        )
        q = w[:, terms.index("age2")]
        np.testing.assert_allclose(w[:, :2].T @ q, [0, 0], atol=1e-12)
        weights = np.zeros(len(terms))
        values = np.array([(float(row.age)**2 if row.group == ("1", "2") else 0) for row in rows])
        weights[:] = np.linalg.lstsq(w, values, rcond=None)[0]
        self.assertAlmostEqual(contrast @ weights, 14**2 - 11**2)

    def test_linear_estimability_does_not_imply_quadratic_estimability(self):
        paired = compare_bases(make_rows((10, 14)), ["A", "B"], (Decimal(11), Decimal(12)), "test", "")
        self.assertTrue(paired["linear"]["stable"])
        self.assertFalse(paired["quadratic"]["stable"])
        self.assertIsNone(paired["variance_ratio"])

    def test_cli_same_rows_ages_and_artifacts(self):
        with tempfile.TemporaryDirectory() as tmp:
            home = Path(tmp)
            source, output = home / "input.csv", home / "out"
            with source.open("w", newline="") as stream:
                writer = csv.writer(stream)
                writer.writerow(FIELDS)
                writer.writerows(
                    (f"fixture-{i}", f"file-{i}", row.site, *row.group, row.age,
                     "1", "68", "1", "0", "OK", "OK")
                    for i, row in enumerate(make_rows((10, 12, 14, 16, 18, 20, 22, 24)))
                )
            result = subprocess.run(
                [sys.executable, str(SCRIPTS / "build_age_basis_mvp.py"),
                 "--input", str(source), "--output", str(output)], capture_output=True, text=True,
            )
            self.assertEqual(result.returncode, 0, result.stderr)
            summary = json.loads((output / "summary.json").read_text())
            self.assertEqual(len(summary["artifact_sha256"]), 5)
            self.assertEqual(len(summary["comparisons"]), 9)
            for row in summary["comparisons"]:
                for key in ("a0", "a1", "matrix_n", "removed_site"):
                    self.assertEqual(row["linear"][key], row["quadratic"][key])
                self.assertEqual(row["linear"]["support"], row["quadratic"]["support"])
            for path in output.glob("*.csv"):
                self.assertNotIn("fixture-", path.read_text())


if __name__ == "__main__":
    unittest.main()
