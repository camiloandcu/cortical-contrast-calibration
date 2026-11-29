"""Reproduce SD3 locally. This command cannot run the pilot or evaluation."""

import argparse
import json
import platform
from pathlib import Path
from sys import path, stderr

import numpy as np
import scipy

if __package__ in (None, ""):
    path.insert(0, str(Path(__file__).resolve().parent.parent))

from scripts.cortical_benchmark.controls import run_controls, source_checksums
from scripts.cortical_benchmark.design import read_abide


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--input", type=Path, required=True)
    parser.add_argument("--output", type=Path, required=True)
    parser.add_argument("--compare-upstream", action="store_true",
                        help="also compare with neuroCombat 0.2.12 and pandas 3.1.1")
    args = parser.parse_args()
    if args.output.exists():
        parser.error("use a new output directory")
    try:
        population, regions, outcomes, source = read_abide(args.input, outcomes=True)
        result, matrices, parameters = run_controls(population, outcomes,
                                                     compare_upstream=args.compare_upstream)
    except (ImportError, ValueError, RuntimeError, np.linalg.LinAlgError) as error:
        print(f"SD3: {error}", file=stderr)
        return 1
    args.output.mkdir(parents=True)
    np.savez_compressed(args.output / "private_matrices.npz", **matrices)
    if parameters:
        np.savez_compressed(args.output / "local_reference_parameters.npz", **parameters)
    result.update(
        source_sha256=source,
        phase="control",
        protocol_revision="5a349d4",
        core_sha256=source_checksums(),
        regions=regions,
        versions={"Python": platform.python_version(), "NumPy": np.__version__,
                  "SciPy": scipy.__version__},
    )
    report = json.dumps(result, ensure_ascii=False, indent=2, sort_keys=True, allow_nan=False)
    (args.output / "summary.json").write_text(report + "\n", encoding="utf-8")
    if not result["accepted"]:
        print("SD3: design restrictions require review; see summary.json", file=stderr)
        return 1
    print(f"SD3: {len(matrices)} verified matrices, {result['generator']['seeds_checked']} seeds")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
