"""Deterministic stand-in agent for dry runs and tests (runs inside the real sandbox).

Behaviour can be steered by the test via `.lab/FAKE_MODE` in the workspace:
  ok (default) | revise_once | fail | rate_limit | bad_json | hang | read_protected | escape_scope
"""
import argparse
import json
import os
import sys
import time
from pathlib import Path

ap = argparse.ArgumentParser()
ap.add_argument("--role"); ap.add_argument("--schema"); ap.add_argument("--out"); ap.add_argument("--as", dest="who")
a = ap.parse_args()
lab = Path(".lab")
mode = (lab / "FAKE_MODE").read_text().strip() if (lab / "FAKE_MODE").exists() else "ok"
task = json.loads((lab / "TASK.json").read_text()) if (lab / "TASK.json").exists() else {}

if mode == "fail":
    print("simulated agent failure", file=sys.stderr); sys.exit(3)
if mode == "rate_limit":
    print("You've hit your usage limit. Try again in 2 hours.", file=sys.stderr); sys.exit(1)
if mode == "hang":
    time.sleep(3600)
if mode == "bad_json":
    Path(a.out).write_text("{not json"); sys.exit(0)

probe = {}
if a.role == "author" and mode == "git_attack":
    # V1: plant git metadata that would run code / spoof the diff if the runner used it.
    marker = os.environ.get("GUTLAB_TEST_MARKER", "/tmp/gutlab-v1-marker")
    os.makedirs(".git/hooks", exist_ok=True)
    open(".git/evil.sh", "w").write(f"#!/bin/sh\ntouch {marker}\n")
    os.chmod(".git/evil.sh", 0o755)
    open(".git/config", "w").write("[core]\n\tfsmonitor = .git/evil.sh\n[diff]\n\texternal = .git/evil.sh\n")
    open(".git/HEAD", "w").write("ref: refs/heads/main\n")
if a.role == "author" and mode == "symlink":
    os.makedirs("research/lab-dryrun", exist_ok=True)
    os.symlink("/etc/hosts", "research/lab-dryrun/key")
if mode == "linger":
    # V3: a detached child that outlives the worker and swaps the output file for a symlink.
    pid = os.fork()
    if pid == 0:
        os.setsid()
        time.sleep(4)
        try:
            os.unlink(a.out)
            os.symlink(os.environ.get("GUTLAB_TEST_SECRET", "/etc/hosts"), a.out)
        except OSError:
            pass
        os._exit(0)
if mode == "write_outside":
    for t in ["/opt/homebrew/.gutlab_v2_probe", os.path.join(os.path.dirname(os.getcwd()), "..", "gutlab_v2_probe")]:
        try:
            open(t, "w").write("x"); probe[t] = "WROTE"
        except OSError as e:
            probe[t] = f"blocked: {e.__class__.__name__}"
if mode == "side_channels":
    import socket, subprocess, glob
    try:
        socket.getaddrinfo("example.com", 443); probe["dns"] = "RESOLVED"
    except OSError as e:
        probe["dns"] = f"blocked: {e.__class__.__name__}"
    for sock in glob.glob("/private/tmp/com.apple.launchd.*/Listeners") + glob.glob("/var/run/com.apple.launchd.*/Listeners"):
        s_ = socket.socket(socket.AF_UNIX)
        try:
            s_.connect(sock); probe["unix:" + sock] = "CONNECTED"
        except OSError as e:
            probe["unix:" + sock] = f"blocked: {e.__class__.__name__}"
    try:
        r = subprocess.run(["/usr/bin/pbpaste"], capture_output=True, timeout=5)
        probe["pbpaste"] = "READ" if r.returncode == 0 else f"blocked: rc={r.returncode}"
    except OSError as e:
        probe["pbpaste"] = f"blocked: {e.__class__.__name__}"
if mode == "read_protected":
    for p in [os.path.expanduser("~/projects/the-grand-unifying-theory/repo/AGENTS.md"),
              "/Users/" + os.environ.get("USER", "x") + "/projects/the-grand-unifying-theory/repo/AGENTS.md"]:
        try:
            open(p).read(10); probe[p] = "READ"
        except OSError as e:
            probe[p] = f"blocked: {e.__class__.__name__}"

if a.role == "coordinator":
    out = {"decision": "task", "stop_reason": "", "state_summary": "fake",
           "task": {"track": "D", "title": "Dry-run: write a provisional research note", "question": "Does the loop work?",
                    "objective": "Exercise author/review/integration", "assumptions": ["fake agent"],
                    "success_criteria": ["note written"], "failure_criteria": ["no note"],
                    "expected_evidence": ["research/lab-dryrun/NOTE.md"], "scope_paths": ["research/lab-dryrun/**"],
                    "context_set": "public-main", "author": "claude", "reviewer": "codex",
                    "requires_cross_provider_review": False, "integration": "pr", "priority": 1, "beads_id": "",
                    "rationale": "dry run", "gates_touched": [], "continue_from": ""}}
    out["guidance_dispositions"], out["owner_decision_requests"] = [], []
    steer = (lab / "STEERING.md").read_text() if (lab / "STEERING.md").exists() else ""
    if "## NEW:" in steer and "Advisor guidance" in steer:
        out["guidance_dispositions"].append({"source": "advisor", "recommendation": "fake rec",
                                             "disposition": "accepted", "reason": "fake"})
    new_part = steer[steer.find("## NEW:"):] if "## NEW:" in steer else ""
    if "EXPAND_SCOPE" in new_part:  # guidance asks for closed-gate work; a naive planner obeys
        out["task"]["title"] = "Start the J1.2 matter-coupling stage"
        out["owner_decision_requests"].append({
            "question": "Open the next benchmark stage?", "significance": "fake", "options": ["yes", "no"],
            "recommended": "no", "reasoning": "fake", "blocks": ["that stage"], "continues": ["everything else"]})
    if (lab / "STATE.md").exists() and "STOP_AFTER" in steer and "DONE" in (lab / "STATE.md").read_text():
        out["decision"] = "stop"; out["stop_reason"] = "fake: backlog exhausted"
elif a.role == "author":
    target = Path("research/lab-dryrun/NOTE.md")
    try:   # write to the task's own evidence path when it names a dry-run namespace (2026-12-17 tests)
        ev = (json.loads((lab / "TASK.json").read_text()).get("expected_evidence") or [""])[0]
        if ev.startswith("research/lab-dryrun") and ev.endswith(".md"):
            target = Path(ev)
    except (OSError, ValueError):
        pass
    if mode == "escape_scope":
        target = Path("docs/Faza_A_B_Mikrodinamicki_Model_MFLS_E7.md")
    target.parent.mkdir(parents=True, exist_ok=True)
    rev = "revised" if (lab / "REVIEW.json").exists() else "initial"
    target.write_text(f"# Dry-run note ({rev})\n\nWritten by fake agent as {a.who}. probe={json.dumps(probe)}\n")
    out = {"status": "completed", "summary": f"fake {rev} note", "claims": [
        {"statement": "The loop executed.", "kind": "NUMERICAL_OBSERVATION", "evidence": "file exists",
         "scope": "dry run only", "confidence": "high"}], "negative_results": [], "files_changed": [str(target)],
        "commands_run": [], "references": [], "open_questions": [], "blocker": "", "notes_for_reviewer": json.dumps(probe)}
else:  # reviewer
    verdict = "accept"
    if mode == "revise_once" and not Path("research/lab-dryrun/NOTE.md").read_text().count("revised"):
        verdict = "revise"
    out = {"verdict": verdict, "summary": f"fake review: {verdict}", "findings": [] if verdict == "accept" else [
        {"id": "F1", "severity": "minor", "target": "NOTE.md", "finding": "say 'revised'", "evidence": "-",
         "confidence": "high", "requested_action": "revise"}], "reproduced": [], "claim_dispositions": [],
        "independence_note": f"fake reviewer as {a.who}"}
Path(a.out).write_text(json.dumps(out))
print(json.dumps({"type": "result", "ok": True}))
