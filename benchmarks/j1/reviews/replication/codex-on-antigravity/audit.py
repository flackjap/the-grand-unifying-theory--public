"""Independent limiting-case checks and byte comparison of replay tables."""
import csv
import math
import sys
from pathlib import Path
import json

frozen, replay = map(Path, sys.argv[1:])


def rows(name):
    with (replay / name).open(newline="") as stream:
        return list(csv.DictReader(stream))


def slope(xs, ys):
    x_mean = sum(xs) / len(xs)
    y_mean = sum(ys) / len(ys)
    return sum((x - x_mean) * (y - y_mean) for x, y in zip(xs, ys)) / sum(
        (x - x_mean) ** 2 for x in xs
    )


fits = rows("tier2_ir_fits.csv")
for size in (8, 16, 32):
    k = [2 * math.pi * n / size for n in range(1, min(4, size // 2 - 1) + 1)]
    base = slope(list(map(math.log, k)), [math.log(2 * math.sin(x / 2)) for x in k])
    for model, degree in (("R2-A", 1), ("R2-B", 3), ("R2-C", 2)):
        row = next(r for r in fits if r["model"].startswith(model) and
                   int(r["L"]) == size and r["dir"] == "[100]")
        assert abs(float(row["z_fit"]) - degree * base) < 1e-10, row
    kh2 = (2 * math.sin(math.pi / size)) ** 2
    print(f"L={size}: analytic [100] fitted z={base:.10f}, {2*base:.10f}, {3*base:.10f}; "
          f"ADM trace omega^2={-kh2 + 2*kh2**2:.10f}")

controls = rows("gate_j1e_controls.csv")
for prefix, count, degree in (("Control_a", 2, 1), ("Control_b1", 3, 2),
                              ("Control_c", 2, 1)):
    row = next(r for r in controls if r["control_id"].startswith(prefix) and r["L"] == "32")
    assert int(row["n_phys"]) == count
    assert float(row["z_ci_lo"]) <= degree * base <= float(row["z_ci_hi"])
    if prefix == "Control_c":
        assert row["observed_outcome"] == "FAIL_EMERGENCE"
for row in rows("gate_j1e_conservation.csv"):
    residuals = list(row.values())[-3:-1]
    assert max(map(float, residuals)) <= 1e-6, row

sweep = rows("gate_j1c_perturbations.csv")
for label in sorted({r["model"] for r in sweep}):
    subset = [r for r in sweep if r["model"] == label]
    print(label, "rows", len(subset), "distinct seeds", len({r["seed"] for r in subset}))
    assert {float(r["eps_over_J"]) for r in subset} == {0.01, 0.03, 0.10}
    assert all(len({tuple(r[key] for key in ("s_E1", "s_Enn", "s_B2", "s_nnn", "s_gb"))
                    for r in subset if float(r["eps_over_J"]) == eps}) >= 3
               for eps in (0.01, 0.03, 0.10))

for original in sorted(frozen.iterdir()):
    if original.suffix in {".csv", ".json"}:
        regenerated = replay / original.name
        if original.name == "summary.json":
            first, second = (json.loads(path.read_text()) for path in (original, regenerated))
            for summary in (first, second):
                del summary["wall_time_sec"]
            assert first == second
            print("MATCH excluding wall_time_sec", original.name)
            continue
        status = "MATCH" if regenerated.read_bytes() == original.read_bytes() else "DIFFER"
        print(status, original.name)
