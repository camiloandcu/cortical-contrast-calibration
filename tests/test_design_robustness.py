"""Controls for fixed endpoints, sparse designs and the robustness CLI."""

import csv
import json
import subprocess
import sys
import tempfile
import unittest
from decimal import Decimal
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
SCRIPTS = ROOT / "scripts"
sys.path.insert(0, str(SCRIPTS))

from seminar_mvp.cohorts import FIELDS, GROUPS, Participant
from seminar_mvp.robustness import choose_windows, define_designs, run_design, run_robustness


def make_rows(*, whole_group_at_b=False):
    rows = []
    for site in ("A", "B"):
        for group in GROUPS:
            if site == "A" and group == ("1", "2"):
                ages = () if whole_group_at_b else ("10", "12")
            else:
                ages = ("10", "12", "16")
            rows.extend(Participant(site, group, Decimal(age), True, False, "ok") for age in ages)
    return rows


class DesignTests(unittest.TestCase):
    def test_deletion_can_remove_support_and_preserve_estimability(self):
        rows = make_rows()
        target = (Decimal("10"), Decimal("16"))
        original, _, _ = run_design(rows, ["A", "B"], fixed_ages=target)
        remaining, support, _ = run_design([row for row in rows if row.site == "A"], ["A", "B"],
                                           fixed_ages=target)
        self.assertEqual(remaining["ages"], original["ages"])
        self.assertTrue(original["estimable_at_all_tolerances"])
        self.assertTrue(remaining["estimable_at_all_tolerances"])
        self.assertEqual(remaining["empty_pooled_cells"], 1)
        empty = next(row for row in support if row["n"] == 0)
        self.assertEqual((empty["endpoint"], empty["diagnosis"], empty["sex"]), ("a1", "1", "2"))
        self.assertEqual(empty["contributing_sites"], 0)
        self.assertGreater(remaining["variance_factor"], original["variance_factor"])

    def test_deletion_can_remove_estimability(self):
        rows = make_rows(whole_group_at_b=True)
        target = (Decimal("10"), Decimal("16"))
        original, _, _ = run_design(rows, ["A", "B"], fixed_ages=target)
        remaining, _, _ = run_design([row for row in rows if row.site == "A"], ["A", "B"], fixed_ages=target)
        self.assertTrue(original["estimable_at_all_tolerances"])
        self.assertEqual(remaining["status"], "not_estimable")
        self.assertIsNone(remaining["variance_factor"])

    def test_existing_empty_cell_is_not_attributed_to_removing_a_site(self):
        rows = [
            Participant(site, group, Decimal(age), True, False, "ok")
            for site in ("A", "B") for group in GROUPS
            for age in ((10, 18, 20) if group == ("1", "1") else (10, 12, 12, 18, 20))
        ]
        designs, deletions, _, _ = run_robustness(rows)
        self.assertEqual(designs[0]["empty_pooled_cells"], 1)
        baseline = [row for row in deletions if row["design"] == "complete"]
        self.assertEqual(len(baseline), 2)
        self.assertTrue(all(row["empty_pooled_cells"] == 1 for row in baseline))
        self.assertTrue(all(row["newly_empty_pooled_cells"] == 0 for row in baseline))

    def test_window_snap_preserves_full_bins_only(self):
        rows = [Participant("A", ("1", "1"), Decimal(age), True, False, "ok")
                for age in range(8, 29)]
        designs = {row[0]: row for row in define_designs(rows)}
        _, selected, _, bounds, inclusion = designs["p15_p85"]
        self.assertEqual(bounds, (12, 24))
        self.assertEqual(inclusion, "right_exclusive")
        self.assertEqual([row.age for row in selected], list(range(12, 24)))

    def test_predeclared_decision_uses_exact_minimum_span(self):
        base = {"min_contributing_sites": 1, "min_pooled_n": 2, "max_site_share": .3}
        window = dict(base, design="short", ages=[13.5, 17.3], min_contributing_sites=4,
                      min_pooled_n=5, max_site_share=.26, estimable_at_all_tolerances=True)
        longer = dict(window, design="long", ages=[13.3, 17.3])
        deletions = [dict(design=name, estimable_at_all_tolerances=True, empty_pooled_cells=0)
                     for name in ("short", "long")]
        self.assertEqual(choose_windows([base, window, longer], deletions), ["long"])
        self.assertFalse(window["decision_checks"]["age_span"])
        self.assertTrue(all(longer["decision_checks"].values()))


class CommandTests(unittest.TestCase):
    def test_exports_and_retains_fixed_endpoints(self):
        with tempfile.TemporaryDirectory() as tmp:
            home = Path(tmp)
            input_path, output = home / "input.csv", home / "out"
            with input_path.open("w", newline="") as stream:
                writer = csv.writer(stream)
                writer.writerow(FIELDS)
                writer.writerows(
                    (f"fixture-{i}", f"file-{i}", row.site, *row.group, row.age, 1, 68, 1, 0, "OK", "OK")
                    for i, row in enumerate(make_rows())
                )
            result = subprocess.run(
                [sys.executable, str(SCRIPTS / "build_design_robustness.py"),
                 "--input", str(input_path), "--output", str(output)],
                check=False, capture_output=True, text=True,
            )
            self.assertEqual(result.returncode, 0, result.stderr)
            summary = json.loads((output / "summary.json").read_text())
            self.assertEqual(len(summary["artifact_sha256"]), 6)
            ages = {row["design"]: row["ages"] for row in summary["designs"]}
            self.assertTrue(summary["site_deletions"])
            for deletion in summary["site_deletions"]:
                self.assertEqual(deletion["ages"], ages[deletion["design"]])
            for path in output.glob("*.csv"):
                self.assertNotIn("fixture-", path.read_text())
            self.assertIn("data:image/svg+xml;base64,", (output / "report.html").read_text())


if __name__ == "__main__":
    unittest.main()
