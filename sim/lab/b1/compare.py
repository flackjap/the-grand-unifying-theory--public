"""Compare the unmodified executable's rounded output with Phase A–B §4.1."""

import csv
from decimal import Decimal
from pathlib import Path
import re


DATA = Path("data/lab/b1")
ROWS = {
    0: "0.0022 0.21853 0.6007 8.211 324.38 121.37 0.3742 1.000000 1.000000",
    2: "0.0564 0.37612 0.5292 5.335 102.78 60.29 0.5866 1.000000 1.000000 -882.6",
    3: "0.1422 0.47403 0.4694 4.676 63.12 43.66 0.6917 1.000000 1.000000 -405.2",
    5: "0.3984 0.66397 0.3216 4.380 30.08 25.36 0.8431 1.000000 1.000000 -133.7",
    7: "0.6805 0.82982 0.1693 5.181 15.97 14.90 0.9334 1.000000 1.000000 -75.6",
    9: "0.9011 0.94858 0.0522 8.557 7.49 7.36 0.9821 1.000000 1.000000 -74.4",
}
COLUMNS = "sigma omega f0 rms charge energy energy_per_charge scalar_ratio virial_ratio backward_slope".split()


def compare(writer, index, metric, expected, observed):
    a, b = Decimal(expected), Decimal(observed)
    tolerance = sum(Decimal("0.5").scaleb(x.as_tuple().exponent) for x in (a, b))
    writer.writerow((index, metric, a, b, b - a, tolerance, abs(a - b) <= tolerance))


def main():
    archive = (DATA / "original.txt").read_text()
    _, table, slopes, dynamics = re.split(r"^=== TEST (?:1B?|2):", archive, flags=re.M)
    values = [line.split()[:9] for line in table.splitlines() if re.match(r"^\s+0\.\d+", line)]
    derivatives = re.findall(r"dQ/dw =\s+([+-][\d.]+)", slopes)
    assert len(values) == len(derivatives) == 10
    with (DATA / "comparison.csv").open("w") as file:
        writer = csv.writer(file)
        writer.writerow(("family_index", "metric", "reported", "observed", "difference", "tolerance", "within"))
        for index, expected in ROWS.items():
            actual = values[index] + [derivatives[index]]
            for metric, a, b in zip(COLUMNS, expected.split(), actual):
                compare(writer, index, metric, a, b)
        compare(writer, 7, "bare_mass_ratio", "0.9873", re.findall(r"ab=0.01\) = ([\d.]+)", slopes)[7])
        compare(writer, 2, "bare_mass_ratio", "0.9566", re.findall(r"ab=0.01\) = ([\d.]+)", slopes)[2])
        compare(writer, "", "eta_model", "0.0315", re.search(r"eta = ([\d.e+-]+)", slopes)[1])
        compare(writer, 3, "test2_omega", "0.474", re.search(r"omega_hat = ([\d.]+)", dynamics)[1])
        compare(writer, 3, "test2_period", "13.26", re.search(r"period T = ([\d.]+)", dynamics)[1])
        compare(writer, 3, "test2_perturbation_pct", "5", re.search(r"pert = \+([\d.]+)", dynamics)[1])
        samples = re.findall(r"t =\s+([\d.]+).*?Q\(r<20\) = ([\d.]+) \| E_tot = ([\d.]+)", dynamics)
        assert len(samples) == 9
        q0, e0 = map(Decimal, samples[0][1:])
        q1, e1 = map(Decimal, samples[-1][1:])
        compare(writer, 3, "test2_end_time", "160", samples[-1][0])
        compare(writer, 3, "test2_initial_core_charge", "69.584", str(q0))
        compare(writer, 3, "test2_final_core_charge", "69.584", str(q1))
    stationary = Decimal(re.search(r"E_hat = ([\d.]+)", dynamics)[1])
    loss = e0 - e1
    print("endpoint charge change (%):", 100 * (q1 - q0) / q0)
    print("maximum sampled charge excursion (%):", 100 * max(abs(Decimal(q) - q0) for _, q, _ in samples) / q0)
    print("energy loss, initial excess:", loss, e0 - stationary)
    print("energy loss as percent of initial total and excess:", 100 * loss / e0, 100 * loss / (e0 - stationary))
    print("max/min E and Q ratios:", Decimal(values[0][5]) / Decimal(values[9][5]),
          Decimal(values[0][4]) / Decimal(values[9][4]))
    print("periods:", Decimal(samples[-1][0]) / Decimal(re.search(r"period T = ([\d.]+)", dynamics)[1]))
    with (DATA / "comparison.csv").open() as file:
        checks = list(csv.DictReader(file))
    print(f"Rounding checks within tolerance: {sum(row['within'] == 'True' for row in checks)}/{len(checks)}")
    with (DATA / "timeseries.csv").open() as file:
        baseline = [row for row in csv.DictReader(file) if row["case"] == "baseline"]
    common = [(float(row["t"]), f"{float(row['core_charge']):.4f}", f"{float(row['energy_with_tail']):.4f}")
              for row in baseline if float(row["t"]) % 20 == 0]
    assert common == [(float(t), q, e) for t, q, e in samples]
    print("Copied baseline agrees with all archived charge and energy samples at archive precision.")
    q_initial = float(baseline[0]["core_charge"])
    peak = max(baseline, key=lambda row: abs(float(row["core_charge"]) - q_initial))
    print("Densely sampled baseline maximum charge excursion at t =", peak["t"])


if __name__ == "__main__":
    main()
