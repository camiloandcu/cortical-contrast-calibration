"""Run or resume the authorized A01–A04 technical pilot on Linux."""

import argparse
import os
import sys
from pathlib import Path


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--input", type=Path, required=True)
    parser.add_argument("--controls", type=Path, required=True)
    args = parser.parse_args()
    for variable in ("OPENBLAS_NUM_THREADS", "OMP_NUM_THREADS", "MKL_NUM_THREADS",
                     "BLIS_NUM_THREADS", "VECLIB_MAXIMUM_THREADS"):
        os.environ[variable] = "1"
    root = Path(__file__).resolve().parent.parent
    if __package__ in (None, ""):
        sys.path.insert(0, str(root))
    from scripts.cortical_benchmark.pilot import run

    try:
        run(args.input, root / "data" / "derived" / "cortical-pilot", args.controls)
    except KeyboardInterrupt as error:
        print(f"Pilot interrupted: {error}", file=sys.stderr)
        return 130
    except (ValueError, OSError, MemoryError) as error:
        print(f"Pilot stopped: {error}", file=sys.stderr)
        return 1
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
