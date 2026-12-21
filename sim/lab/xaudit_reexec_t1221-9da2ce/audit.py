"""Independent, snapshot-specific reproduction audit. Run from the repository root."""
import csv
import hashlib
import io
import json
import re
from collections import Counter, defaultdict
from decimal import Decimal as D
from pathlib import Path as P

if not __debug__:
    raise RuntimeError("Assertions must be enabled")
base = P("data/lab")
out = base / P(__file__).parent.name
out.mkdir(exist_ok=True)
research = P("research/track-b")
families = ["G1/G2", "G7-2d", "G6", "G5"]
paths = [
    ("B4k-krein-index/reexec-step3ab-t1219-d21a87", "b4k/reexec_step3ab-t1219-d21a87"),
    ("B6d-two-body-solver-control/reexec-stage2d-t1219-df340f", "b6d/reexec_stage2d-t1219-df340f"),
    ("repro-g6-t1220-930aba", "repro_g6_t1220-930aba"),
    ("B4s-linear-spectral/reexec-t1220-b1229c", "b4s/reexec-t1220-b1229c")]
logs = defaultdict(list)
virtual = {}
byte = "REPRODUCED-BYTE-IDENTICAL"
within = "REPRODUCED-WITHIN-TOLERANCE"
fail = "NOT-REPRODUCED"


def emit(*parts):
    logs[family].append(" ".join(map(str, parts)).rstrip())


def digest(b):
    return hashlib.sha256(b).hexdigest()


def read(p):
    return virtual[p] if p in virtual else p.read_bytes()


def table(p):
    return list(csv.DictReader(io.StringIO(read(p).decode(), newline="")))


def seal(p, receipt):
    h = digest(read(p))
    assert h == receipt.read_text().split()[0], p
    emit("seal", p, h)


def sums(folder):
    count = 0
    missing = []
    scratch = False
    for line in read(folder/"SHA256SUMS.txt").decode().splitlines():
        if line.startswith("#"):
            scratch |= "uncommitted scratch" in line
            continue
        if not line:
            continue
        h, name = line.split(None, 1)
        p = P(name) if name.startswith(("data/", "research/", "sim/")) else folder/name
        if scratch and not p.exists():
            missing.append(name)
            continue
        assert digest(read(p)) == h, p
        count += 1
    emit(folder, "checksums verified", count, "unavailable scratch", *missing)


def manifests(prefix="manifest"):
    old = read(root/(prefix+"_before.txt"))
    after = read(root/(prefix+"_after.txt"))
    if prefix == "manifest_r3":
        def entries(b):
            return {line[66:]:line[:64] for line in b.decode().splitlines()}
        a, b = entries(old), entries(after)
        delta = {k for k in a.keys()|b.keys() if a.get(k) != b.get(k)}
        declared = re.findall(r"^  (?:modified|added): +(\S+)(?: |$)", read(root/"manifest_r3_check.txt").decode(), re.M)
        assert delta == set(declared) and a.keys() <= b.keys(), (delta, declared)
        emit("whole revision manifest unequal, disclosed changes", *sorted(delta))
        return
    assert old == after
    if prefix == "manifest":
        checked = 0
        for line in old.decode().splitlines():
            h,name = line.split(None,1)
            if name.startswith(("data/lab/b4k/step3", "data/lab/b6d/stage2d/", "data/lab/b4s/",
                                "data/lab/b1/", "data/lab/b6c/")):
                assert digest(read(P(name))) == h, name
                checked += 1
        emit("manifest archive entries rehashed", checked)
    emit(prefix, "equal", len(old.splitlines()), digest(old))
    if prefix == "manifest" and family == "G1/G2":
        assert old == read(root/"manifest_after_3a.txt")
        emit("intermediate manifest equal")


def pack():
    # Invert the declared G5 consolidation without calling the original unpacker.
    lines = defaultdict(list)
    for name in ["logs_bundle", "integrity_manifests", "cmp_consolidated"]:
        for row in table(root/(name+".csv")):
            key = row.get("path") or ("cmp_"+row["run"]+".txt")
            assert int(row["line_no"]) == len(lines[key])+1
            lines[key].append(row["text"])
    for key, body in lines.items():
        virtual[root/key] = ("\n".join(body)+"\n").encode()
    for name in ["background", "spectrum_summary", "spectrum_supplementary_h005",
                 "top_eigenvalues", "verdicts"]:
        header, *rows = (root/("runs_"+name+".csv")).read_text().splitlines()
        for k in "ABCD":
            body = [header[4:]]+[r[2:] for r in rows if r.startswith(k+",")]
            virtual[root/("run_"+k)/(name+".csv")] = ("\n".join(body)+"\n").encode()
    files = table(root/"FILE_DISPOSITION.csv")
    for row in files:
        p = P(row["earlier_path"])
        if row["disposition"] == "KEPT-AMENDED":
            emit("historical digest only, amended", p)
            continue
        b = read(p)
        assert digest(b) == row["sha256"] and len(b) == int(row["bytes"]), p
    emit("disposition hashes and lengths verified", sum(r["disposition"] != "KEPT-AMENDED" for r in files))


def governing(identical, changes):
    return fail if changes else byte if identical else within


# Exact fields from E2, separate from the scientific roles of the original tests.
fields = {
    "results.csv": "omega r_max h N setting_no status verdict P_certified rule_a rule_a_prime rule_b rule_c_stored_vs_expected rule_c_stored_vs_this_dgeev failed_binding_checks",
    "checks.csv": "setting omega h r_max check tolerance result role",
    "bracket.csv": "setting omega r_max N n_K0fl kind lam_lo lam_hi n_neg_lo n_neg_hi signdetQ_lo signdetQ_hi certified",
    "dual_tolerance.csv": "step omega h r_max N verdict holds_step1_rule holds_prospective_rule reading minK3_step1_rule n_K0fl rule_a stored_type stored_n_neg_K"}


def classify(name, row, key, step):
    if step:
        if key in fields[name].split() or (name, step, key) == ("bracket.csv", "3b", "h"):
            return "binding"
        return "excluded" if key in ("seconds_lo", "seconds_hi", "decision", "cert_seconds") else "info"
    if (name == "timing.csv" or key == "wall_s" or
        (name == "gate.csv" and row["job"] == "SUMMARY" and key == "differing_fields") or
        (name == "pilot.csv" and key not in ("pilot", "pilot_ok", "iters"))):
        return "excluded"
    return "info" if name == "derivation.csv" and row["s"] == "quad_check" else "binding"


def summary(lines, step):
    result = defaultdict(list)
    for s in lines:
        if step:
            if s.startswith(("PILOT ", "CERTIFY phase elapsed", "RUNTIME ")):
                continue
            if s.startswith("GATE export reproduction"):
                s, sep, rest = s.partition(" ; dgeev file SHA256")
                result["info"].append(sep+rest)
            if s.startswith("GATES G1/G2 done"):
                s = re.sub(r"at elapsed [0-9.]+ s", "at elapsed * s", s)
            if s.lstrip().startswith("PRESTATED OUTCOME"):
                s = re.sub(r"; cert wall [0-9.]+ s$", "", s)
            if s.startswith("BRACKET"):
                s = re.sub(r"seconds [0-9.]+/[0-9.]+", "seconds *", s)
            if s.startswith("PREREG_STEP3"):
                assert "UNCHANGED" in s
            bind = s.startswith(("PREREG_STEP3", "GATE ", "GATES G1/G2 done",
                                 "VERDICT TALLY", "PENCIL SELF-TEST")) or s.lstrip().startswith("RULE ")
        else:
            if s.startswith("Solve wall time used"):
                result["excluded"].append(s)
                continue
            bind = s.startswith(("Reproduction gate", "Discriminating control", "X3 limit tc:",
                                 "X3 limit or:", "VERDICT X3 limit:", "VERDICT BC comparison:",
                                 "Per-grid ", "  ", "OPERATIONAL"))
        result["binding" if bind else "info"].append(s)
    return result


def exact(old, new, step=None):
    diff = Counter()
    if old.suffix == ".txt":
        a, b = [p.read_text().splitlines() for p in (old, new)]
        if not step:
            diff["binding"] += int(len(a) != len(b))
        x, y = summary(a, step), summary(b, step)
        for role in set(x)|set(y):
            diff[role] += sum(i != j for i, j in zip(x[role], y[role])) + abs(len(x[role])-len(y[role]))
            if role == "info":
                for i, j in zip(x[role], y[role]):
                    if i != j:
                        emit("info", i, "=>", j)
    else:
        a, b = table(old), table(new)
        assert len(a) == len(b) and list(a[0]) == list(b[0])
        for n, (x, y) in enumerate(zip(a, b), 1):
            for key in x:
                if x[key] != y[key]:
                    role = classify(old.name, x, key, step)
                    diff[role] += 1
                    if role != "excluded":
                        emit(old.name, n, role, key, x[key], "=>", y[key])
    same = read(old) == read(new)
    emit(step or "2d", old.name, "bytes_equal", same, "binding/info/excluded differences",
         diff["binding"], diff["info"], diff["excluded"], "(summary after masks)" if step and old.suffix == ".txt" else "")
    return same, diff


def krein():
    assert "CONTROLS: ALL AS EXPECTED" in (root/"controls.log").read_text()
    assert len(records) == len(runs) == 2
    for run, rec in zip(runs, records):
        step = run["step"]
        assert run["exit_code"] == 0 and not run["timed_out"] and not run["missing_outputs"]
        assert run["wall_seconds"] <= 1200 and rec["step"] == step
        src = root.parent/("step3" if step == "3a" else "step3b")
        dst = root/("step"+step)
        protocol = reg.parent/("PREREG_STEP3"+("B" if step == "3b" else "")+".md")
        assert digest(read(protocol)) in (dst/"summary.txt").read_text()
        sums(src)
        sums(dst)
        log = (root/("cmp_"+step+".txt")).read_text()
        identical, errors = True, 0
        for name in [*fields, "summary.txt"]:
            if step == "3a" and name == "dual_tolerance.csv":
                continue
            same, diff = exact(src/name, dst/name, step)
            if name == "summary.txt":
                n = len(summary((dst/name).read_text().splitlines(),step)["binding"])
                assert f"binding lines={n}, binding mismatches=0" in log and not diff["binding"]
                emit("binding lines",n)
            else:
                assert f"{name}: binding mismatches={diff['binding']}, information-only differing cells={diff['info']}" in log
            identical &= same
            errors += diff["binding"]
            line = next(s for s in log.splitlines() if s.startswith("file "+name+":"))
            assert line.endswith("BYTE-IDENTICAL" if same else "differs")
            for p in (src/name, dst/name):
                assert digest(read(p))[:16] in line
        score = governing(identical, errors)
        assert score == rec["verdict"] and score in log
        emit(step, score, "agrees", "rule_a", dict(Counter(r["rule_a"] for r in table(dst/"results.csv"))))
        # Exports are absent. Compare their recorded hashes only.
        def exports(folder):
            return [s for s in (folder/"SHA256SUMS.txt").read_text().splitlines() if "k0_export" in s]
        assert exports(src) == exports(dst)
        emit("listed export digests agree", len(exports(src)))


def stage():
    assert "ALL CONTROLS AS PRE-REGISTERED: YES" in (root/"controls.log").read_text()
    assert [r["phase"] for r in runs] == ["build","derive","gate","pilot","ladder S125_H16",
                                           "ladder S150_H20","ladder S150_H16","ckrows","analyze"]
    assert "__skipped__" not in (root/"timing.csv").read_text()
    assert table(root/"pilot.csv")[0]["decision"] == "GO"
    assert len(runs) == 9 and all(r["exit"] == 0 and not r["killed_at_cap"] and
                                 r["wall_s"] <= r["cap_s"] == 900 for r in runs)
    gate = table(root/"gate.csv")
    assert len(gate) == 9 and all(r["result"] == "IDENTICAL" for r in gate[:-1])
    assert gate[-1]["result"] == "PASS"
    assert all(r["exit"] == "0" and r["killed"] == "False" for r in table(root/"timing.csv"))
    ref = root.parent/"stage2d"
    sums(ref)
    seal(reg.parent/"PREREG_STAGE2D.md",reg.parent/"PREREG_STAGE2D.sha256.txt")
    identical, errors = True, 0
    files = "ck_rows.csv gate.csv ladder.csv extrapolation.csv control.csv derivation.csv pilot.csv summary.txt timing.csv".split()
    for name, row in zip(files, records):
        same, diff = exact(ref/name, root/name)
        identical &= same
        errors += diff["binding"]
        assert row["file"] == name and int(row["byte_identical"]) == same
        assert row["file_result"] == ("BYTE-IDENTICAL" if same else "BINDING-IDENTICAL")
        for role in ["binding", "info", "excluded"]:
            marker = name == "timing.csv" and role == "excluded"
            if marker:
                assert "E whole file excluded" in (root/"cmp_timing_csv.txt").read_text()
                keys = lambda p: Counter((r["phase"],r["job"],r["exit"],r["killed"]) for r in table(p))
                assert keys(ref/name) == keys(root/name)
                emit("timing job multiset equal, recorded total includes one whole-file marker")
            assert int(row["n_"+role+"_diff"]) == diff[role]+marker, (name, role, diff)
    score = governing(identical, errors)
    assert records[9]["file_result"] == score
    emit(score, "agrees")
    for s in (root/"summary.txt").read_text().splitlines():
        if s.startswith(("VERDICT", "X3 limit")):
            emit(s)

def receipts():
    grids = ["G_h32", "G_r80", "G_ref", "G_h16"]
    assert [r["item"] for r in runs] == ["B1","B1","B6c",*grids,"FT"]
    assert all(r["exit"] == 0 and not r["timeout"] and r["wall_s"] <= 540 for r in runs)
    assert sum(r["wall_s"] for r in runs if r["sim"]) <= 1500
    controls = (root/"controls.log").read_text().splitlines()
    assert controls[-1] == "ALL CONTROLS PASS"
    for i in range(1, 6):
        line = next(s for s in controls if s.startswith("C%d " % i))
        assert "PASS" in line and ("verdict "+(fail if i in [2,4] else within)) in line
    # Projection and the final deadline are operational checks, using recorded times.
    from datetime import datetime, timedelta
    used = sum(r["wall_s"] for r in runs[:4] if r["sim"])
    for r, archived in zip(runs[4:7],[212.01,351.62,823.00]):
        projection = runs[3]["wall_s"] * archived/230.01
        assert projection <= 540 and used + projection <= 1500
        if r["item"] == "G_h16":
            start = datetime.strptime(r["start_utc"],"%Y-%m-%dT%H:%M:%SZ")
            assert start+timedelta(seconds=projection) <= datetime(2026,12,20,12,24)
        used += r["wall_s"]
    emit("projection checks passed, simulation seconds",round(used,2))
    assert [r["item"] for r in records] == ["B1", *grids, "FT"]
    for row in records:
        item = row["item"]
        log = (root/row["comparison_log"]).read_text()
        total = sum(r["wall_s"] for r in runs if r["item"] == item)
        assert round(total,2) == float(row["wall_s"])
        if item == "B1":
            matches = []
            for name in ["summary.csv", "timeseries.csv", "comparison.csv"]:
                n = len(read(base/"b1"/name).split(b"\n"))
                result = re.search(re.escape(name)+r": byte_identical=(True|False) lines_ref=(\d+) binding_mismatches=(\d+)", log)
                same, size, misses = result.groups()
                assert int(size) == n
                matches.append((same == "True", int(misses)))
                emit(name, "LF split incl. terminal empty", n, "bytes equal", same, "binding misses", misses)
            score = governing(all(v for v,m in matches), sum(m for v,m in matches))
        elif item in grids:
            lines = read(base/"b6c/raw"/(item+".txt")).split(b"\n")
            header = next(s for s in lines if s.startswith(b"HEADER,")).split(b",")
            rows = [s for s in lines if s.startswith(b"ROW,")]
            assert header.count(b"wall_s") == 1 and all(len(s.split(b",")) == len(header) for s in rows)
            same,n,m,changed,miss = re.search(r"byte_identical=(\w+) lines_ref=(\d+) lines_obs=(\d+) differing_lines=(\d+) binding_mismatches=(\d+)",log).groups()
            assert int(n) == len(lines) == int(m) and int(changed) <= len(rows)
            score = governing(same == "True", int(miss))
            emit(item, "LF split", n, "reported differing lines", changed, "eligible ROWs", len(rows), "binding misses", miss)
        else:
            pairs = []
            for name in ["force_table.csv", "verdict.csv"]:
                selected = [r for r in table(base/"b6c"/name) if r["grid"] in grids]
                n = len(selected)
                assert f"{name}: selected rows ref={n} obs={n} identical=True binding_mismatches=0" in log
                emit(name, "selected rows", n, "log identical")
                pairs.append(n)
            assert pairs == [16,36]
            score = byte
        assert score == row["verdict"] and log.startswith(f"item {item} verdict {score}\n")
        emit(item, score, "log agrees only")
    cfg = (root/"cmp_FT_configs.txt").read_text()
    assert "grid: 0 differing rows, Lrho: 0 differing rows, Lz: 0 differing rows" in cfg
    assert "only wall_s differs: True" in cfg
    emit("A1-b log only, zero cited column changes")
    for r in table(base/"b6c/verdict.csv"):
        if r["test"] == "c" and r["grid"] in ["G_r52","G_z60"] and r["R0"] == "36":
            emit("outside FT", r)

def near(a, b, printed=None):
    # Decimal exponent retains trailing zeros in the archived mantissa.
    u = D(1).scaleb(D(printed or a).as_tuple().exponent)
    return abs(D(a)-D(b)) <= u/2 + D("1e-8")*abs(D(a))


def pattern(rows):
    def kind(r):
        x, z = D(r["max_re"]), D(r["zero1_abs"])
        return "F" if x < D("1e-12") else "S" if z and abs(x/z-1) < D(".001") else "?"
    return "".join(map(kind,rows))


def spectral():
    chunks = [(r["context"],r["chunk"]) for r in runs["chunks"]
              if r["exit_code"] == r["failed_jobs"] == 0]
    for line in (root/"runs_CD_log.tsv").read_text().splitlines():
        k, name, start, elapsed, failed, env = line.split("\t")
        assert failed == "0"
        chunks.append((k,name))
    for k in "ABCD":
        assert [name for run,name in chunks if run == k] == "bg l0 l1 l2 s0 s1 s2".split()
    flags = "verdict_preregistered verdict_tolerance_reading_only finest_below_thr increase_tol1e6 increase_strict growing_test".split()
    outcomes = {}
    for k in "ABCD":
        log = read(root/f"cmp_{k}.txt").decode()
        def agree(s):
            assert s in log, (k,s)
            emit(k,s)
        def paired(name, count, keys):
            path = name+".csv"
            a, b = root.parent/path, root/("run_"+k)/path
            agree(f"file {path} byte-identical: {read(a)==read(b)}")
            x,y = table(a),table(b)
            assert len(x) == len(y) == count
            key = lambda r: tuple(r[f] for f in keys.split())
            assert len(set(map(key,x))) == count and list(map(key,x)) == list(map(key,y))
            return list(zip(x,y))
        main = paired("spectrum_summary",48,"omega l h r_max")
        extra = paired("spectrum_supplementary_h005",12,"omega l h r_max")
        top = paired("top_eigenvalues",480,"omega l h r_max rank")
        bg = paired("background",22,"omega h r_max")
        votes = paired("verdicts",12,"omega l")
        for name, pairs in [("top_eigenvalues",top),("background.csv",bg)]:
            agree(f"{name} rows identical: {sum(a==b for a,b in pairs)}/{len(pairs)}")
        for field in ["max_re","spurious_floor"]:
            match = lambda rows: sum(a[field]==b[field] for a,b in rows)
            agree(f"{field} string-identical: summary {match(main)}/48, supplementary {match(extra)}/12")
        zeros = [a["zero1_abs"]==b["zero1_abs"] for a,b in main if a["l"]=="0"]
        emit(k,"supplementary l=0 zero1_abs matches",sum(a["zero1_abs"]==b["zero1_abs"] for a,b in extra if a["l"]=="0"),"of 4")
        agree(f"l=0 zero1_abs string-identical: {sum(zeros)}/16")
        missed, moved, label_move = [], [], False
        threshold = D("1e-3")
        crossed = any(D(b["re"]) >= threshold for a,b in top)
        for n,(a,b) in enumerate(main+extra):
            if a["n_neg_K_below_m1e-8"] != b["n_neg_K_below_m1e-8"]:
                missed.append((n,"inertia"))
            for f in ["minK","third_abs"]+([] if a["l"]=="0" else ["zero1_abs","zero2_abs"]):
                if not near(a[f],b[f]):
                    missed.append((n,f))
            crossed |= D(b["max_re"]) >= threshold
        h12 = h0 = changed = 0
        for a,b in votes:
            w, l = D(a["omega"]), a["l"]
            key = f"omega={w:.3f} l={l}"
            rows = sorted([(x,y) for x,y in main if D(x["omega"])==w and x["l"]==l],
                          key=lambda t:(D(t[0]["r_max"]),-D(t[0]["h"])))
            assert [(D(x["h"]),D(x["r_max"])) for x,y in rows] == [(h,r) for r in [40,60] for h in [D(".2"),D(".1")]]
            if any(a[f]!=b[f] for f in flags):
                moved.append(key)
            label_move |= any(a[f]!=b[f] for f in flags[:2])
            agree(key+("  MOVED" if key in moved else "  IDENTICAL"))
            if a["n_neg_K_sig_all_settings"] != b["n_neg_K_sig_all_settings"]:
                missed.append((key,"signature"))
            if not near(a["minK_finest"],b["minK_finest"],rows[-1][0]["minK"]):
                missed.append((key,"finest"))
            crossed |= any(D(v)>=threshold for f,v in b.items() if f.startswith("max_re_"))
            old,new = zip(*rows)
            if l=="0":
                x,y = pattern(old),pattern(new)
                changed += x != y
                ok = "?" not in y
                h0 += ok
                agree(f"run={y} archive={x}")
                hyp = "H0a"
            else:
                p,q,r,s = [D(t["max_re"]) for t in new]
                ok = max(p,q,r,s)<D("1e-12") and p<q and r<s and b["increase_strict"]=="1"
                h12 += ok
                hyp = "H12"
            agree(key+" "+hyp+(" CONFIRMED" if ok else " CONTRADICTED"))
        for j in [0,1]:
            peak = max((D(t[j]["max_re"]),*(t[j][u] for u in ["omega","l","h","r_max"])) for t in main)
            peak_vote = max(D(t[j][f]) for t in votes for f in t[j] if f.startswith("max_re_"))
            emit(k,"post hoc verdict-table peak",peak_vote)
            emit(k, "post hoc", ["archive","run"][j], "peak omega l h R", *peak)
        labels = ["BINDING-VERDICTS-MOVED" if moved else "BINDING-VERDICTS-REPRODUCED",
                  "PHYSICS-MISMATCH" if missed or crossed else "PHYSICS-REPRODUCED",
                  "CROSSED" if crossed else "NOT CROSSED","OBSERVED" if label_move else "NOT OBSERVED"]
        for prefix,value in zip(["CATEGORY_BINDING","CATEGORY_PHYSICS","GROWING_THRESHOLD","B4S14_MOVEMENT"],labels):
            agree(prefix+"="+value)
        emit(k,"H12 H0a H0b_changed",h12,h0,changed,"R2 failures",missed)
        if k in "AB":
            rec = records["AB".index(k)]
            assert rec["run"]=="run_"+k and rec["status"]=="COMPLETE"
            assert list(rec.values())[3:] == labels+[f"{h12}/8",f"{h0}/4",f"{changed}/4"]
        outcomes[k] = (not moved, not missed and not crossed, not crossed)
    for pair,file in [("AB","g5_outcome.txt"),("CD","g5_final.txt")]:
        good = [v for k in pair for v in outcomes[k]]
        score = "G5-CLOSED-VERDICT-FIELDS" if all(good) else "G5-PARTIAL" if any(good) else "G5-OPEN"
        assert "G5_OUTCOME="+score in (root/file).read_text()
        emit(pair,score,"agrees")

for idx, (family, (r, d)) in enumerate(zip(families, paths)):
    reg, root = research/r, base/d
    seal(reg/"PREREG.md", reg/"PREREG.sha256.txt")
    if idx == 2:
        seal(reg/"AMENDMENT-A1.md", reg/"AMENDMENT-A1.sha256.txt")
    if idx == 3:
        seal(reg/"AMEND_t1220-663391.md", root/"AMEND_t1220-663391.sha256.txt")
        pack()
        manifests("manifest_r3")
        manifests("frozen_manifest")
    manifests()
    sums(root)
    runs = json.loads((root/"runs.json").read_text())
    records = table(root/"verdicts.csv")
    [krein, stage, receipts, spectral][idx]()
    print(family, "checked")

# Human crosswalk. These are judgments about coverage, separate from the data
# comparisons above. Regeneration stops on a changed underlying score.
mapping = [
(0,"B4K-06","E2 B1 verdict P_certified, B3 result/tolerance for both minK rules",
 "E3 results.S_sign S step1rule_minK_ok and checks.value. S != 0 does not encode its sign"),
(0,"B4K-07","E2 B1 rule_a by setting, B2 tally, B3 result, B4 n_K0fl for bracketed subset",
 "E3 results.n_K0fl K0fl_nonsingular n_posreal_A and dgeev_A_z* plus checks.value"),
(0,"B4K-08","E2 B4 N lam_lo lam_hi signdetQ_lo/hi certified and B1 rule_a",
 "none for the four endpoint pairs or FAILs. Original post hoc status retained"),
(0,"B4K-09","E2 B1 status verdict, B5 holds_step1_rule holds_prospective_rule reading, B3 tolerance/result",
 "E3 minK_delta in results and dual_tolerance, minK_tol_prosp and checks.value"),
(0,"B4K-10","E2 B1 rule_a, B2 tallies, B5 stored_type",
 "E3 observed conjugacy and positive-real count, obs_type_A dgeev_A_z* n_posreal_A (stored_type is archival)"),
(0,"B4K-11","E2 B2 export MATCH, B4 bracket signs endpoints certification, B1 rule_a",
 "E3 dgeev_mag dgeev_type dgeev_inside_certified_interval pred_mag statement incl. factor, full export digest. Uniqueness uses T0 separately"),
(1,"B6D-31","P4 ck_rows and ladder, extrapolation X3 x_inf u order note, both X3 limit lines and VERDICT lines",
 "none for UNDECIDED at R0=24. The 1.9% criterion is a fixed premise"),
(2,"B1-02","P3 comparison test2_omega test2_period and family index","original.txt reused. Stale source comment outside outputs"),
(2,"B1-03","P3 comparison test2_initial_core_charge and test2_final_core_charge incl. difference tolerance and match","rounded archive reused"),
(2,"B1-04","P3 summary baseline q0 q160 q_endpoint_pct and comparison endpoints","rounded archive percentage derived from fixed input"),
(2,"B1-05","P3 summary q_max_abs_pct and timeseries t core_charge","nine historical samples including t=40,60 and rounded maximum from fixed input"),
(2,"B1-06","P3 summary e0 e160 energy_loss energy_loss_total_pct","historical rounded drop and total percentage from fixed input"),
(2,"B1-07","P3 summary initial_energy_above_stationary energy_loss_excess_pct","historical excess and rounded percentage from fixed input"),
(2,"B1-08","P3 summary case radius boundary cfl energy_loss (small baseline large fixed half_step)","none for generated differences"),
(2,"B1-09","P3 summary dr cfl q_endpoint_pct q_max_abs_pct energy_loss (coarse baseline fine)","none for generated differences. Printed report rounding outside outputs"),
(2,"B1-10","P3 zero amplitude initial_energy_above_stationary energy_loss q_endpoint_pct","none"),
(2,"B1-19","P3 summary amplitude boundary energy_loss q_endpoint_pct q_max_abs_pct all cases","none"),
(2,"B6C-12","P3 raw GRID HEADER ROW except wall_s, FT selected grid R0 F_corr F_N Fraw_over_Fmono D1_Q_over_Fcorr and verdict a3/b/c value threshold pass_",
 "P3 other grids information only including c failures G_r52 G_z60 at 36. A1-b configs.grid Lrho Lz information only, geometry also in binding raw"),
(3,"B4S-01","R1 verdict_preregistered increase_strict increase_tol1e6 by omega,l","R3 exact max_re strings and which individual radius increases are outside R1"),
(3,"B4S-02","R1 verdict_tolerance_reading_only finest_below_thr growing_test increase_tol1e6, R2d threshold","none for classification. Exact subthreshold values descriptive"),
(3,"B4S-03","R2d threshold for max_re max_re_* and top re, R1 growing_test","R3 exact peak value and argmax, equality of maxima between tables"),
(3,"B4S-14","R1 both verdict labels and movement flag, strict/tolerance flags","R3 max_re string changes across contexts. Future movement is a hypothesis")]

findings = [
(0,"B4K-06/07/09/10/11","major","E3 permits claim quantities to change","Cite verdicts, rule tallies and brackets. Label signs, numerical deltas and dgeev details separately as observed matches."),
(0,"3b summary","info","Original log omits secondary hash suffix difference disclosed in report","Retain disclosure. No binding change."),
(0,"runner checksums","provenance","Scratch exports, dgeev files and synthetic inputs unavailable","Cite recorded hashes only for those files."),
(1,"B6D-31","info","Binding output agrees","Cite stage 2d only, R0=24, UNDECIDED for both conditions."),
(2,"B6C-12","major","Two failure rows outside FT and configs geometry information only","Name four selected grids and origin-centred condition. Exclude smaller-box failures from reproduction statement."),
(2,"B1 and FT","provenance","Logs only, fixed original.txt and other grids reused","Credit generated controls and selected FT rows on log evidence only. Preserve historical-input distinction."),
(3,"B4S-03/14","major","Peak and rounding changes descriptive","Cite R1/R2 and no observed movement for C/D. Give peak comparisons separately."),
(3,"G5 lineage","info","A/B label mapping post hoc, C/D governing by amendment","Name chunked contexts and reused controls. Do not equate B with historical r2.")]


def write(name, header, rows):
    with (out/name).open("w",newline="") as f:
        w = csv.writer(f,lineterminator="\n")
        w.writerow(header.split())
        w.writerows(rows)


def export():
    register = P("publication/2026-12")
    source = (register/"CLAIMS_REGISTER.md").read_text().splitlines()
    drafts = [(register/(s+".md")).read_text().splitlines() for s in ["TECHNICAL_REPORT","POPULAR_SCIENCE_ARTICLE"]]
    mapped = []
    for i, claim, binding, other in mapping:
        n = next(n for n,s in enumerate(source,1) if s.startswith("| "+claim+" |"))
        cites = [" ".join(str(j) for j,s in enumerate(lines,1) if "reg: "+claim in s) for lines in drafts]
        mapped.append([families[i],claim,n,*cites,binding,other])
    write("field_map.csv","family claim register_line technical_lines article_lines binding nonbinding_or_fixed",mapped)
    write("findings.csv","family unit severity finding proposed_correction",
          ([families[i],*row] for i,*row in findings))
    decisions = []
    for i,f in enumerate(families):
        major = any(j==i and severity=="major" for j,unit,severity,*rest in findings)
        decision = "VERDICT-NOT-SUPPORTED" if major else "CONFIRMED"
        decisions.append([f,decision,"logs only" if i==2 else "retained pairs","agree",
                          ["E3","P4","P3 and A1-b","R3"][i]])
        (out/("rescore_"+f.replace("/","_")+".txt")).write_text("\n".join(logs[f])+"\n")
    write("verdicts.csv","family audit_decision evidence recorded_scores coverage_rule",decisions)
    files = sorted(list(out.glob("*.csv"))+list(out.glob("rescore_*.txt")))
    (out/"SHA256SUMS.txt").write_text("".join(digest(read(p))+"  "+p.name+"\n" for p in files))


# Synthetic controls exercise boundaries without altering any evidence.
assert near("1.000000","1.00000051") and not near("1.000000","1.0000005101")
assert classify("results.csv",{},"rule_a","3a") == "binding"
assert classify("results.csv",{},"S_sign","3a") == "info"
assert classify("gate.csv",{"job":"SUMMARY"},"differing_fields",None) == "excluded"
assert classify("gate.csv",{"job":"row"},"differing_fields",None) == "binding"
assert governing(False,1)==fail and governing(False,0)==within and governing(True,0)==byte
export()
