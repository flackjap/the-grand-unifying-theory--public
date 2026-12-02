"""Generate a controlled copy, run TEST 2 and tabulate the diagnostics."""

import csv
import os
from pathlib import Path
import re
import subprocess


SOURCE = Path("sim/e7_radial.cpp")
WORK = Path("sim/lab/b1").resolve()
DATA = Path("data/lab/b1")
CASES = [
    ("baseline", .05, 80, .25, .05, "outgoing"),
    ("coarse", .1, 80, .25, .05, "outgoing"),
    ("fine", .025, 80, .25, .05, "outgoing"),
    ("small", .05, 40, .25, .05, "outgoing"),
    ("large", .05, 160, .25, .05, "outgoing"),
    ("fixed", .05, 80, .25, .05, "fixed"),
    ("zero", .05, 80, .25, 0, "outgoing"),
    ("half_step", .05, 80, .125, .05, "outgoing"),
]


def generate():
    prefix, test = SOURCE.read_text().split("void run_radial_stability_test(", 1)
    source, _ = test.split("int main() {", 1)
    changes = [
        ("double T_end) {", "double T_end, double dr, double rmax, double courant, bool outgoing) {"),
        ("    const double dr = 0.05;\n    const double rmax = 80.0;\n", ""),
        ("const double dt = 0.25 * dr;", "const double dt = courant * dr;"),
        ("double cfl = dt / dr;", "double cfl = outgoing ? dt / dr : 0.0;"),
        ("nsteps / 8", "static_cast<int>(std::round(0.25 / dt))"),
        ("%6.1f", "%7.2f"),
        ("Q(r<20) = %.4f | E_tot = %.4f", "Q(r<20) = %.10f | E_tot = %.10f"),
        ("E_hat = %.4f, Q_hat = %.4f", "E_hat = %.10f, Q_hat = %.10f"),
    ]
    for old, new in changes:
        if source.count(old) != 1:
            raise ValueError(f"Expected one source match for {old!r}")
        source = source.replace(old, new)
    cases = [
        f'    std::cout << "CASE {name}\\n";\n'
        f"    run_radial_stability_test(profile, {amp}, 160.0, {dr}, {radius}, {cfl}, "
        f"{str(boundary == 'outgoing').lower()});"
        for name, dr, radius, cfl, amp, boundary in CASES
    ]
    return (prefix + "void run_radial_stability_test(" + source
            + "\nint main() {\n    auto profile = solve_mfls_for_sc(0.30);\n"
            + "\n".join(cases) + "\n}\n")


def tabulate(output):
    pattern = r"t = +([\d.]+).*?\|psi\(0\)\| = ([\d.]+).*?sigma\(0\) = ([\d.]+).*?Q\(r<20\) = ([\d.]+).*?E_tot = ([\d.]+)"
    with (DATA / "timeseries.csv").open("w") as raw, (DATA / "summary.csv").open("w") as summary:
        series = csv.writer(raw)
        results = csv.writer(summary)
        series.writerow(("case", "t", "psi_at_first_node", "sigma_at_first_node", "core_charge", "energy_with_tail"))
        results.writerow(("case", "dr", "radius", "cfl", "amplitude", "boundary", "q0", "q160",
                          "q_endpoint_pct", "q_max_abs_pct", "e0", "e160", "energy_loss",
                          "initial_energy_above_stationary", "energy_loss_total_pct", "energy_loss_excess_pct"))
        chunks = re.split(r"^CASE (\w+)\n", output, flags=re.M)
        if chunks[1::2] != [case[0] for case in CASES]:
            raise ValueError("Unexpected cases in executable output")
        for case, block in zip(CASES, chunks[2::2]):
            rows = [tuple(map(float, match)) for match in re.findall(pattern, block)]
            if [row[0] for row in rows] != [i / 4 for i in range(641)]:
                raise ValueError(f"Incomplete time series for {case[0]}")
            series.writerows((case[0], *row) for row in rows)
            q0, e0 = rows[0][-2:]
            q1, e1 = rows[-1][-2:]
            stationary = float(re.search(r"E_hat = ([\d.]+)", block)[1])
            excess = e0 - stationary
            loss = e0 - e1
            results.writerow((*case, q0, q1, 100 * (q1 - q0) / q0,
                              100 * max(abs(row[-2] - q0) for row in rows) / q0,
                              e0, e1, loss, excess, 100 * loss / e0,
                              100 * loss / excess if case[4] else ""))


def main():
    copy = WORK / "e7_control.cpp"
    binary = WORK / "e7_control"
    copy.write_text(generate())
    env = dict(os.environ, TMPDIR=str(WORK))
    try:
        subprocess.run(["c++", "-std=c++17", "-O3", str(copy), "-o", str(binary)], env=env, check=True)
        output = subprocess.check_output([str(binary)], text=True)
        tabulate(output)
    finally:
        binary.unlink(missing_ok=True)


if __name__ == "__main__":
    main()
