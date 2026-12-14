import csv
import math
import sys
from pathlib import Path


DATA = Path("data/lab/b6d")
BINDING = ("G_ref", "G_h32", "G_h16", "G_r80")
SEPARATIONS = (24, 30, 36)
BOUNDS = (1.0, 1.1, 1.9)
MARGINS = (0.0654, 0.0108, 0.0082)


def rows(path):
    with path.open(newline="") as stream:
        return list(csv.DictReader(stream))


def cells(path):
    final = {}
    for row in rows(path):
        if int(row["cap"]) == 1_000_000:
            key = row["id"], row["kind"], int(float(row["R"]))
            assert key not in final, key
            final[key] = row
    assert len(final) == 60
    result = {}
    for grid in sorted({key[0] for key in final}):
        one = final[grid, "single0", 0]
        energy, charge = float(one["E_tot"]), float(one["Q_tot"])
        for separation in SEPARATIONS:
            minus, mid, plus = [final[grid, "two", separation + d] for d in (-1, 0, 1)]
            assert all(r["converged"] == "1" and float(r["max_update"]) <= 1e-11
                       for r in (one, minus, mid, plus))
            c, omega, lr = (float(mid[k]) for k in ("S1_C_1d", "S1_omega", "Lr"))

            def interaction(row):
                return (float(row["E_tot"]) - 2 * energy
                        - omega * (1 - c / float(row["R"])) * (float(row["Q_tot"]) - 2 * charge))

            a = (separation / 2) ** 2
            outer = a + lr**2
            mono = math.pi * c**2 * (-1 / a - a / outer**2 + 2 / outer)
            force = float(mid["F_ext"])
            result[grid, separation] = (
                force / (-energy**2 / (4 * math.pi * separation**2)),
                float(mid["F_raw"]) / mono,
                (interaction(minus) - interaction(plus)) / (2 * force),
            )
    return result


def score(origin, two):
    verdict, drift = [], []
    for k, (bound, margin) in enumerate(zip(BOUNDS, MARGINS)):
        item = f"X{k + 1}"
        bound_values, shifts = [], []
        for grid in BINDING:
            for r in SEPARATIONS:
                deviation = 100 * abs(two[grid, r][k] - 1)
                delta = 100 * abs(two[grid, r][k] - origin[grid, r][k])
                bound_values.append(deviation)
                shifts.append(delta)
                verdict.extend([
                    ("Q1-cell", item, grid, str(r), f"{deviation:.4f}", str(bound),
                     "HOLDS" if deviation <= bound else "EXCEEDED"),
                    ("Q3-cell", item, grid, str(r), f"{delta:.4f}", str(margin),
                     "SENSITIVE" if delta > margin else "INSENSITIVE"),
                ])
        verdict.extend([
            ("Q1", item, "binding", "all", f"{max(bound_values):.4f}", str(bound),
             "BOUND-FAILS" if max(bound_values) > bound else "BOUND-HOLDS"),
            ("Q3", item, "binding", "all", f"{max(shifts):.4f}", str(margin),
             "BOUNDARY-SENSITIVE" if max(shifts) > margin else "BOUNDARY-ROBUST"),
        ])
        for direction, grids in (("rho", ("G_r52", "G_ref", "G_r80")), ("z", ("G_ref", "G_z60"))):
            for r in SEPARATIONS:
                spans = []
                for table in (origin, two):
                    values = [table[grid, r][k] for grid in grids]
                    spans.append(100 * (max(values) - min(values)))
                old, new = spans
                ratio = new / old
                status = "UNCHANGED"
                if ratio <= 0.5 and old - new >= 0.02:
                    status = "REDUCED"
                elif ratio >= 1.5 and new - old >= 0.02:
                    status = "INCREASED"
                drift.append((item, direction, str(r), f"{old:.4f}", f"{new:.4f}",
                              f"{ratio:.3f}", status, str(int(k != 0))))
    binding_drift = [row for row in drift if row[-1] == "1"]
    reduced = sum(row[-2] == "REDUCED" for row in binding_drift)
    increased = sum(row[-2] == "INCREASED" for row in binding_drift)
    count = len(binding_drift)
    outcome = "B3 PARTIAL"
    if reduced / count >= 0.75 and increased == 0:
        outcome = "B3 SUPPORTED"
    elif reduced / count <= 0.25 or increased / count >= 0.25:
        outcome = "B3 NOT-SUPPORTED"
    verdict.append(("Q2", "B3/OQ2", "box-ladder", "all", f"REDUCED {reduced}/{count} INCREASED {increased}",
                    ">=75% REDUCED & 0 INCREASED", outcome))
    return verdict, drift


def main():
    origin = cells(DATA / "stage2/ladder.csv")
    two = cells(DATA / "stage2b/ladder.csv")
    verdict, drift = score(origin, two)
    for k, bound in enumerate(BOUNDS):
        old = max(100 * abs(origin[g, r][k] - 1) for g in BINDING for r in SEPARATIONS)
        peak, grid, r = max((100 * abs(two[g, r][k] - 1), g, r) for g in BINDING for r in SEPARATIONS)
        print(f"X{k + 1} origin max {old:.4f}%; two-centre max {peak:.4f}% ({grid}, R={r}); bound {bound}%")
    for r in (24, 36):
        signed = [f"{100 * (x - 1):+.4f}%" for x in two["G_r52", r]]
        print(f"G_r52 R={r} signed X1/X2/X3 deviations: {', '.join(signed)}")
    output = DATA / "xverify_stage2b/rescore.csv"
    failures = 0
    with output.open("w", newline="") as stream:
        writer = csv.writer(stream, lineterminator="\n")
        writer.writerow(("table", "key", "field", "independent", "published", "match"))
        for name, generated, key_size in (("verdict", verdict, 4), ("drift", drift, 3)):
            with (DATA / "stage2b" / f"{name}.csv").open(newline="") as published:
                reader = csv.reader(published)
                fields = next(reader)
                reference = {tuple(row[:key_size]): row for row in reader}
            assert len(generated) == len(reference)
            for row in generated:
                key = tuple(row[:key_size])
                for field, observed, expected in zip(fields[key_size:], row[key_size:], reference.pop(key)[key_size:]):
                    writer.writerow((name, "/".join(key), field, observed, expected, int(observed == expected)))
                    failures += observed != expected
            assert not reference
            print(f"{name}: compared {len(generated)} rows")
    print(f"{failures} field mismatches")
    return int(failures != 0)


if __name__ == "__main__":
    sys.exit(main())
