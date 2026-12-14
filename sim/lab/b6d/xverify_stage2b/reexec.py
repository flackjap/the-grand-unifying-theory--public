"""Run from the repository root after the verification preregistration is committed."""

import argparse
import csv
import math
import os
import subprocess
from pathlib import Path
from time import monotonic

SOURCE = "sim/lab/b6d/stage2b/e7_two_body_b6d_bc2.cpp"
REFERENCE = Path("data/lab/b6d/stage2b/ladder.csv")


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("prereg_commit", help="Commit containing the frozen protocol and digest")
    args = parser.parse_args()
    prereg = "research/track-b/B6d-two-body-solver-control/xverify-stage2b/PREREG_XVERIFY"
    for suffix in (".md", ".sha256.txt"):
        path = prereg + suffix
        committed = subprocess.check_output(["git", "show", f"{args.prereg_commit}:{path}"], timeout=10)
        if committed != Path(path).read_bytes():
            raise SystemExit(f"Preregistration differs from {args.prereg_commit}: {path}")
    with REFERENCE.open(newline="") as stream:
        reader = csv.DictReader(stream)
        ck_fields = reader.fieldnames[3:-2]
        reference = {(row["id"], row["kind"], float(row["R"]), row["cap"]): row for row in reader}

    scratch = Path(os.environ["LAB_SCRATCH"]) / "xverify-stage2b"
    scratch.mkdir(parents=True, exist_ok=True)
    binary = scratch / "e7bc2"
    deadline = monotonic() + 900

    def run(command, log):
        remaining = deadline - monotonic()
        if remaining <= 0:
            raise TimeoutError("Aggregate compute cap reached")
        with log.open("w") as stream:
            subprocess.run(command, stdout=stream, stderr=subprocess.STDOUT, check=True,
                           timeout=min(300, remaining))

    run(["g++", "-O3", "-std=c++17", "-Wall", "-o", str(binary), SOURCE], scratch / "build.log")
    failed = False
    with (scratch / "reexec.csv").open("w", newline="") as stream:
        writer = csv.writer(stream, lineterminator="\n")
        writer.writerow(("grid", "kind", "R", "cap", "field", "rerun", "archived", "match"))
        for grid, step in (("G_ref", "0.25"), ("G_h16", "0.16")):
            final = {}
            for separation in (0, 23, 24, 25):
                kind = "two" if separation else "single0"
                log = scratch / f"{grid}-{separation}.log"
                command = [str(binary), "one", grid, "64", "80", step, kind, str(separation),
                           "1000000", "1e-11", "5000,1000000", "bc=two"]
                run(command, log)
                records = list(csv.reader(log.read_text().splitlines()))
                s1, = [row for row in records if row and row[0] == "S1"]
                checkpoints = [row[1:] for row in records if row and row[0] == "CK"]
                assert {row[0] for row in checkpoints} == {"5000", "1000000"} and len(checkpoints) == 2
                for checkpoint in checkpoints:
                    observed = dict(zip(ck_fields, checkpoint, strict=True))
                    observed.update(S1_omega=s1[1], S1_C_1d=s1[4])
                    cap = observed["cap"]
                    if cap == "1000000":
                        final[separation] = observed
                    expected = reference[grid, kind, separation, cap]
                    for field, value in observed.items():
                        if field == "wall_s":
                            continue
                        old = expected[field]
                        match = "IDENTICAL"
                        if value != old:
                            try:
                                close = math.isclose(float(value), float(old), rel_tol=1e-9)
                            except ValueError:
                                close = False
                            match = "WITHIN_TOLERANCE" if close else "DIFFERS"
                            failed |= not close
                        writer.writerow((grid, kind, separation, cap, field, value, old, match))
            assert all(row["converged"] == "1" for row in final.values())
            c, omega = (float(final[24][key]) for key in ("S1_C_1d", "S1_omega"))

            def energy(r):
                total = float(final[r]["E_tot"]) - 2 * float(final[0]["E_tot"])
                charge = float(final[r]["Q_tot"]) - 2 * float(final[0]["Q_tot"])
                return total - omega * (1 - c / r) * charge

            x3 = (energy(23) - energy(25)) / (2 * float(final[24]["F_ext"]))
            deviation = 100 * abs(x3 - 1)
            expected = {"G_ref": "1.9015", "G_h16": "1.9263"}[grid]
            match = f"{deviation:.4f}" == expected and deviation > 1.9
            failed |= not match
            writer.writerow((grid, "cell", 24, 1000000, "X3_deviation_pct", deviation, expected,
                             "MATCH" if match else "DIFFERS"))
            print(f"{grid}: X3 deviation {deviation:.8f}%")
    return int(failed)


if __name__ == "__main__":
    raise SystemExit(main())
