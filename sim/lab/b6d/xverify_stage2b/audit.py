import csv
import hashlib
import math
from pathlib import Path

SOURCE = Path("data/lab/b6d/stage2b")
OUTPUT = SOURCE.parent / "xverify_stage2b"


def read(name):
    with (SOURCE / name).open(newline="") as stream:
        return list(csv.DictReader(stream))


def write(name, header, rows):
    with (OUTPUT / name).open("w", newline="") as stream:
        writer = csv.writer(stream, lineterminator="\n")
        writer.writerow(header)
        writer.writerows(rows)


def coefficients():
    points = {"lateral": [(63.875, z, 1, 0) for z in (0, 19, 73)],
              "top": [(rho, 80, 0, 1) for rho in (0, 21, 60)],
              "bottom": [(rho, -80, 0, -1) for rho in (0, 21, 60)]}
    result = []
    for face, samples in points.items():
        for rho, z, nr, nz in samples:
            distances = [math.hypot(rho, z - centre) for centre in (-18, 18)]
            normals = [nr * rho + nz * (z - centre) for centre in (-18, 18)]
            kernels = [1 / d for d in distances]
            derivatives = [n / d**3 for n, d in zip(normals, distances)]
            equal = sum(derivatives) / sum(kernels)
            for qa, qb in ((1, 1), (1, 2)):
                exact = (qa * derivatives[0] + qb * derivatives[1]) / (qa * kernels[0] + qb * kernels[1])

                def tail(offset):
                    return sum(q / math.hypot(rho + nr * offset, z + nz * offset - centre)
                               for q, centre in ((qa, -18), (qb, 18)))

                previous = math.inf
                for step in (0.04, 0.02, 0.01):
                    estimate = -(tail(step) - tail(-step)) / (2 * step * tail(0))
                    error = abs(exact - estimate)
                    assert error < previous
                    previous = error
                    result.append((face, rho, z, qa, qb, step, exact, estimate, error, equal - exact))
                assert previous < 1e-8
    write("kappa_check.csv", ("face", "rho", "z", "charge_a", "charge_b", "step", "analytic",
                             "centred_fd", "abs_error", "equal_coefficient_bias"), result)
    print(f"V1 {len(result)} checks; finest max error {max(row[-2] for row in result if row[5] == 0.01):.3g}")


def controls():
    maxima = {}
    receipts = {}
    for row in read("control.csv"):
        if row["id"] in ("K1", "K2"):
            receipts[row["id"]] = row
            continue
        peak = max(float(row[f"max_{face}"]) for face in ("lateral", "bottom", "top"))
        assert peak == float(row["max_all"])
        maxima[row["id"], row["operator"]] = peak
    p = math.log2(maxima["G_ref", "two"] / maxima["G_c125", "two"])
    ratio = maxima["G_ref", "origin"] / maxima["G_ref", "two"]
    assert 1.6 <= p <= 2.4 and ratio >= 10
    assert receipts["K1"]["Lrho"] == f"p_tc={p:.4f}"
    assert receipts["K2"]["Lrho"] == f"ratio_or_over_tc={ratio:.3f}"
    assert all(row["max_all"] == "PASS" for row in receipts.values())
    print(f"V4 K1={p:.9f}; K2={ratio:.9f}; PASS")
    gate = read("gate.csv")
    assert len(gate) == 11 and gate[-1]["result"] == "PASS"
    assert all(row["result"] == "IDENTICAL" and not row["differing_fields"] for row in gate[:-1])
    print("V4 archival gate receipt: 10/10 IDENTICAL")
    final = [row for row in read("ladder.csv") if row["cap"] == "1000000"]
    assert len(final) == 60 and all(row["converged"] == "1" and row["solver_conv"] == "1" for row in final)
    print(f"V2 stopping rule: {len(final)}/60 final solves flagged converged")


def digests():
    result = []
    for line in (SOURCE / "SHA256SUMS.txt").read_text().splitlines()[:9]:
        expected, name = line.split()
        data = (SOURCE / name).read_bytes()
        raw = hashlib.sha256(data).hexdigest()
        normalised = data.replace(b"\r\n", b"\n").replace(b"\n", b"\r\n")
        crlf = hashlib.sha256(normalised).hexdigest()
        result.append((name, expected, raw, crlf, data.count(b"\r\n"),
                       int(raw == expected), int(crlf == expected)))
    write("digests.csv", ("file", "manifest_sha256", "raw_sha256", "crlf_sha256", "raw_crlfs",
                         "raw_match", "crlf_match"), result)
    assert all(row[-2:] == ((0, 1) if row[0].endswith(".csv") else (1, 0)) for row in result)
    print("V5 2 raw text matches and 7 CRLF-only CSV matches")


if __name__ == "__main__":
    coefficients()
    controls()
    digests()
