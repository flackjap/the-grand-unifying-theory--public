"""labctl — operator interface for the research lab."""

from __future__ import annotations

import argparse
import datetime as dt
import getpass
import json
import os
import plistlib
import re
import shutil
import signal
import subprocess
import sys
import time
from pathlib import Path

import uuid
from zoneinfo import ZoneInfo

from . import advisor, cleanup, decisions, disclosure, paths, providers, report, sandbox, workspace
from .policy import PolicyError, approve, load, load_config
from .state import State

LAUNCHD_LABEL = "local.gutlab.daily"
LAUNCHD_PLIST = paths.HOME / "Library" / "LaunchAgents" / f"{LAUNCHD_LABEL}.plist"


def cmd_status(a):
    st = State()
    pol_state = "APPROVED " + paths.APPROVED_SHA.read_text().split()[0][:16] if paths.APPROVED_SHA.exists() else "NOT APPROVED"
    print(f"LAB_HOME   {paths.LAB_HOME}\npolicy     {pol_state}")
    try:
        p = load(require_approved=False)
        print("authority  " + ", ".join(f"{k}={v}" for k, v in p.data["authority"].items()))
    except PolicyError as e:
        print(f"policy     ERROR {e}")
    pid = paths.PID_FILE.read_text().strip() if paths.PID_FILE.exists() else None
    print(f"runner     {'RUNNING pid ' + pid if pid else 'idle'}"
          f"{'  [PAUSED]' if paths.PAUSE_FILE.exists() else ''}{'  [STOP requested]' if paths.STOP_FILE.exists() else ''}")
    print(f"launchd    {'installed' if LAUNCHD_PLIST.exists() else 'not installed'}")
    day = dt.date.today().isoformat()
    print(f"today      {st.count_invocations(day)} invocations")
    for n in ("claude", "codex", "antigravity"):
        pr = st.provider(n)
        print(f"  {n:12s} {pr['state']:24s} {pr['reason'][:70]}")
    print("open tasks:")
    for t in st.open_tasks():
        print(f"  {t['id']} {t['status']:11s} {t['step']:11s} {t['title'][:70]}")
    for r in st.conn.execute("SELECT id,status,note FROM runs ORDER BY started DESC LIMIT 5"):
        print(f"  run {r['id']} {r['status']} {(r['note'] or '')[:70]}")


def cmd_run(a):
    from .loop import Lab
    paths.ensure_dirs()
    lab = Lab(dry_run=a.dry_run, integrate_enabled=not a.no_integrate)
    status = lab.run(max_iterations=a.iterations)
    print(f"run finished: {status}")
    return lab


def _at_local(hhmm: str, tz: str) -> float:
    h, m = map(int, hhmm.split(":"))
    now = dt.datetime.now(ZoneInfo(tz))
    return now.replace(hour=h, minute=m, second=0, microsecond=0).timestamp()


def cmd_daily(a):
    """Entry point for launchd: import advisor guidance, research until research_end, then
    report and publish (always, with the actual status, even after an error)."""
    from .loop import Lab
    pol = load(require_approved=not a.dry_run)
    if not pol.authority("unattended_scheduling") and not sys.stdin.isatty():
        print("unattended scheduling not activated in approved policy; refusing scheduled run")
        return 2
    cfg = load_config(pol)
    paths.ensure_dirs()
    lab = Lab(dry_run=a.dry_run, integrate_enabled=not a.no_integrate)
    tz = advisor.cfg_of(cfg)["timezone"]
    lab.deadline = _at_local(cfg["schedule"].get("research_end", "16:00"), tz)
    try:
        try:
            for r in advisor.sync_guidance(lab.policy, cfg, lab.state):
                print(f"guidance {r['path']}: {r['verdict']} {'; '.join(r['notes'])}")
        except Exception as e:  # noqa: BLE001 - a missing/odd review must not stop research
            lab.state.event("guidance_sync_failed", None, None, error=repr(e)[:300])
            print(f"guidance sync failed (continuing with the authorized plan): {e!r}")
        if not a.dry_run:
            catch_up_handoffs(lab.policy, cfg, lab.state)
            try:  # evidence an earlier non-READY handoff listed but no READY one did
                m = advisor.publish_catch_up(lab.policy, cfg, lab.state)
                if m and not m.get("_not_published"):
                    print(f"catch-up review handoff {m['run_id']}: {m['status']}, {len(m['evidence'])} artifact(s)")
            except Exception as e:  # noqa: BLE001 - never block research; retried at the next run
                lab.state.event("catch_up_review_failed", None, None, error=repr(e)[:300])
                print(f"catch-up review handoff failed (retried next run): {e!r:.200}")
        status = lab.run(max_iterations=a.iterations)
        print(f"run finished: {status}")
    finally:
        day = advisor.local_day(cfg)
        sci, ok = make_report(lab, day, use_llm=not a.dry_run)
        if not a.dry_run:
            try:
                publish_day(lab.policy, cfg, lab.state, day, sci, ok)
            except Exception as e:  # noqa: BLE001 - never lose a day's handoff: queue it for the next run
                mark_handoff_pending(lab.state, day, repr(e))
                print(f"handoff for {day} NOT published ({e!r:.200}); queued for the next run")
            try:
                publish_public(lab.policy, cfg, lab.state)
            except Exception as e:  # noqa: BLE001
                lab.state.event("public_snapshot", None, None, ok=False, detail=repr(e)[:300])
                print(f"public snapshot failed: {e!r:.200}")
            if keep_days := cfg.get("cleanup", {}).get("keep_days"):
                try:
                    r = cleanup.clear_finished(lab.state, keep_days)
                    print(f"cleared the copies of {len(r['cleared'])} finished task(s)"
                          + "".join(f"\n  kept {k['task']}: {k['why']}" for k in r["kept"]))
                except Exception as e:  # noqa: BLE001 - housekeeping never fails the day
                    lab.state.event("clear_finished_failed", None, None, error=repr(e)[:300])
                    print(f"clearing finished tasks failed: {e!r:.200}")


def _pending() -> list[dict]:
    try:
        return json.loads(paths.PENDING_HANDOFFS.read_text())
    except (OSError, ValueError):
        return []


def mark_handoff_pending(st, day: str, error: str) -> None:
    items = [p for p in _pending() if p.get("day") != day] + [{"day": day, "error": error[:300],
                                                               "queued": dt.datetime.now().isoformat(timespec="seconds")}]
    paths.PENDING_HANDOFFS.write_text(json.dumps(items, indent=1))
    st.event("handoff_publish_failed", None, None, day=day, error=error[:300])


def catch_up_handoffs(pol, cfg, st, today: str | None = None) -> list[dict]:
    """Publish any earlier day whose handoff failed (oldest first), before today's research, using the
    screened deterministic summary. Today's handoff, published later, names these in its report.
    A failure leaves the day queued. Returns the manifests published."""
    today = today or advisor.local_day(cfg)
    done, keep = [], []
    for p in sorted(_pending(), key=lambda p: p["day"]):
        if p["day"] >= today:
            keep.append(p)
            continue
        try:
            man = publish_day(pol, cfg, st, p["day"], report.deterministic_scientific(st, p["day"]), False)
        except Exception as e:  # noqa: BLE001
            p["error"] = repr(e)[:300]
            keep.append(p)
            print(f"catch-up handoff for {p['day']} still failing: {e!r:.200}")
            continue
        st.event("handoff_catch_up", None, None, day=p["day"], report_path=man["report_path"],
                 report_ref=man["report_ref"], status=man["status"])
        done.append(man)
    paths.PENDING_HANDOFFS.write_text(json.dumps(keep, indent=1))
    return done


def catch_up_section(st, day: str) -> str:
    """Report lines for catch-up handoffs published on `day` (paths and refs only)."""
    rows = st.conn.execute("SELECT data FROM events WHERE kind='handoff_catch_up' AND date(t,'unixepoch','localtime')=?",
                           (day,)).fetchall()
    if not rows:
        return ""
    lines = ["## Catch-up handoffs", "",
             "These earlier handoffs failed to publish on their own day and were published at the start of "
             "today's run, with the screened deterministic summary. Their evidence is listed in their own manifests.", ""]
    for r in rows:
        d = json.loads(r["data"])
        lines.append(f"- {d['day']}: `{d['report_path']}` at `{d['report_ref'][:12]}` ({d['status']})")
    return "\n".join(lines) + "\n"


def publish_public(pol, cfg, st) -> bool:
    """History-free, scan-gated snapshot of main to the public repository (fast-forward only)."""
    if not pol.authority("publish_public_snapshot"):
        return False
    url = cfg.get("public", {}).get("remote_url")
    if not url:
        return False
    clone = paths.LAB_HOME / "public-clone"
    if not (clone / ".git").exists():
        subprocess.run(["git", "clone", "-q", url, str(clone)], check=True)
    integ = workspace.ensure_integration_clone(pol)
    tool = paths.LAB_SRC.parent / "tools" / "release" / "export_public.py"
    r = subprocess.run([sys.executable, "-I", str(tool), "--private", str(integ), "--public", str(clone),
                        "--mode", "push"], capture_output=True, text=True)
    ok = r.returncode == 0
    st.event("public_snapshot", None, None, ok=ok, detail=(r.stdout + r.stderr).strip()[-400:])
    print(f"public snapshot: {'ok' if ok else 'FAILED'} {(r.stdout + r.stderr).strip()[-200:]}")
    return ok


def cmd_publish_public(a):
    pol = load(require_approved=True)
    return 0 if publish_public(pol, load_config(pol), State()) else 1


def publish_day(pol, cfg, st, day: str, sci: str, reporter_ok: bool, run_id: str | None = None) -> dict:
    """Compose and publish the day's handoff, failing closed (owner authorization 2026-12-03):
    READY only if the disclosure filter is certifiable (approved allowlist, passing self-test), at
    least one completed, reviewed, integrated artifact resolves and passes the screen, no evidence ref
    is broken, and the whole report, including every path it names, passes the screen. Otherwise the
    narrative falls back to the screened deterministic summary, then to a withheld notice, and READY
    drops to INCOMPLETE (or NO_ELIGIBLE_EVIDENCE). Execution errors do not block READY
    (owner authorization 2026-12-11); they are reported as execution_status."""
    run_id = run_id or f"lab-{dt.datetime.now():%Y%m%d-%H%M}-{uuid.uuid4().hex[:4]}"
    certifiable, fails = advisor.handoff_certifiable(pol)
    screen = advisor.disclosure_screen(pol) if certifiable else None
    if not certifiable:
        st.event("handoff_not_certifiable", None, None, report_run_id=run_id, failures=fails)
    # Review readiness is a property of the evidence, not of how the runs ended (2026-12-12): a run
    # that stopped on a provider cap or an unrelated failure still hands over the work it completed,
    # reviewed and integrated. Execution status is recorded separately in the manifest.
    ev = None
    if screen is not None:
        cand, _ = advisor.evidence_for(st, pol, st.tasks_for_day(day))
        ev = advisor.check_evidence(workspace.ensure_integration_clone(pol), screen, cand)
    status = advisor.readiness(advisor.report_status(st, day), certifiable, ev)

    def clean(text: str) -> bool:
        return not disclosure.text_hits(text) and (screen is None or screen.text(text).ok)

    narrative, withheld = ("reporter" if reporter_ok else "deterministic"), 0
    extra = catch_up_section(st, day)
    notes = sorted(paths.HANDOFF_NOTES.glob("*.md")) if paths.HANDOFF_NOTES.exists() else []
    used_notes = []
    for f in notes:
        text = f.read_text()
        if clean(text):
            extra += ("\n" if extra else "") + "## Operator note\n\n" + text.strip() + "\n"
            used_notes.append(f)
        else:   # never published; the owner keeps it
            st.event("handoff_note_withheld", None, None, note=f.name)
    if extra and clean(extra):
        sci = sci.rstrip() + "\n\n" + extra
    md = report.compose(st, day, sci, run_id, status)
    if not (reporter_ok and clean(md)):
        if reporter_ok:  # the narrative failed the screen: fall back to the deterministic summary
            st.event("report_narrative_withheld", None, None, report_run_id=run_id)
        narrative = "deterministic"
        fb, withheld = report.deterministic_sections(st, day, screen)
        if extra and clean(extra):
            fb = fb.rstrip() + "\n\n" + extra
        if withheld and status == "READY":
            status = "INCOMPLETE"   # conclusions are missing from the handoff
        md = report.compose(st, day, fb, run_id, status)
    if not clean(md):
        st.event("report_scientific_withheld", None, None, report_run_id=run_id)
        status = "INCOMPLETE" if status == "READY" else status
        md = report.compose(st, day, "## Scientific summary\n\n(withheld: the scientific section failed the "
                            "disclosure screen; the owner has the local copy)\n", run_id, status)
        if not clean(md):  # the operational section names something unsafe: publish a bare notice
            md = (f"# Daily research report — {day}\n\n- run_id: `{run_id}`\n- status: **{status}**\n\n"
                  "(withheld: the report failed the disclosure screen; the owner has the local copy)\n")
    (paths.REPORTS / f"{day}-{run_id}.md").write_text(md)
    man = advisor.publish(pol, cfg, st, day, md, run_id, status, decisions.render_md(), decisions.render_json(),
                          narrative=narrative, withheld_sections=withheld)
    for f in used_notes:   # only after a successful publish; a failed one leaves them queued
        if f"{f.read_text().strip()[:200]}" in md:
            paths.HANDOFF_NOTES_DONE.mkdir(parents=True, exist_ok=True)
            f.rename(paths.HANDOFF_NOTES_DONE / f"{day}-{f.name}")
    print(f"published {man['report_path']} @ {man['report_ref'][:12]}; LATEST.json -> {status} "
          f"@ {man['_manifest_commit'][:12]}; evidence {man['disclosure']['evidence_listed']} listed / "
          f"{man['disclosure']['evidence_withheld']} withheld; review records +{man['disclosure']['review_records_added']}")
    return man


def make_report(lab, day: str, use_llm: bool = True, repo_dir: Path | None = None) -> tuple[str, bool]:
    st = lab.state if lab else State()
    sci = report.deterministic_scientific(st, day)
    ok = False
    if use_llm and lab is not None:
        ws = paths.WORKSPACES / (lab.run_id or "report") / "report"
        workspace.make_snapshot(lab.policy, "public-main", ws)
        out = lab.invoke("claude", "reporter", f"report-{day}", ws, "report",
                         {"DAY.json": report.day_payload(st, day)}, reserve=True)
        if out.ok:
            sci, ok = report.scientific_from(out.structured), True
        else:
            sci += f"\n(reporter unavailable: {(out.error or '')[:200]})\n"
    local, shared = report.write(st, day, sci, repo_dir)
    print(f"report: {local}" + (f"\nrepository copy: {shared}" if shared else ""))
    return sci, ok


def cmd_publish_report(a):
    """Write (optionally with the LLM reporter) and publish today's report + LATEST.json to main."""
    from .loop import Lab
    lab = Lab(dry_run=False)
    cfg = load_config(lab.policy)
    day = a.day or advisor.local_day(cfg)
    lab.run_id = f"report-{dt.datetime.now():%Y%m%d-%H%M%S}"
    lab.t_start = time.time()
    lab.state.start_run(lab.run_id, day, False, lab.policy.sha)
    try:
        sci, ok = make_report(lab, day, use_llm=a.llm)
    finally:
        lab.state.end_run(lab.run_id, "COMPLETED", "report")
    publish_day(lab.policy, cfg, lab.state, day, sci, ok)


def cmd_advisor_sync(a):
    pol = load(require_approved=True)
    recs = advisor.sync_guidance(pol, load_config(pol), State())
    for r in recs:
        print(f"{r['verdict']:12s} {r['path']} {'; '.join(r['notes'])}")
    print(f"{len(recs)} new guidance file(s) processed")


def cmd_decision(a):
    if a.action == "list":
        for v in decisions.load()["items"].values():
            print(f"{v['id']} {v['status']:8s} {v['question']}")
    elif a.action == "add":
        item = json.loads(Path(a.file).read_text())
        print(decisions.add(item, needs_policy_change=a.needs_policy_change))


def cmd_decide(a):
    it = decisions.resolve_interactive(a.id, a.choice, a.note or "")
    print(f"recorded {it['id']}: {it['resolution']['choice']}")


def cmd_report(a):
    from .loop import Lab
    lab = None
    if a.llm:
        lab = Lab(dry_run=False)
        lab.run_id = f"report-{dt.datetime.now():%Y%m%d-%H%M%S}"
        lab.t_start = time.time()
        lab.state.start_run(lab.run_id, a.day, False, lab.policy.sha)
    make_report(lab, a.day, use_llm=a.llm, repo_dir=Path(a.repo_dir) if a.repo_dir else None)  # local only
    if lab:
        lab.state.end_run(lab.run_id, "COMPLETED", "report")


def cmd_pause(a):
    paths.ensure_dirs(); paths.PAUSE_FILE.touch(); print("paused (runner idles at next checkpoint)")


def cmd_resume(a):
    paths.PAUSE_FILE.unlink(missing_ok=True); print("resumed")


def cmd_stop(a):
    paths.ensure_dirs(); paths.STOP_FILE.touch()
    if paths.PID_FILE.exists():
        pid = int(paths.PID_FILE.read_text())
        print(f"stop requested; runner {pid} will kill its worker process group and checkpoint")
    else:
        print("stop flag set (no runner active; flag is cleared at next run start)")
        paths.STOP_FILE.unlink(missing_ok=True)


def cmd_approve(a):
    src = Path(a.path) if a.path else paths.POLICY_SRC
    d = approve(src)
    print(f"approved policy {d}")


def cmd_set_claude_token(a):
    if not sys.stdin.isatty():
        sys.exit("interactive only (owner action)")
    tok = getpass.getpass("Paste the token printed by `claude setup-token`: ").strip()
    if not tok:
        sys.exit("empty")
    subprocess.run(["/usr/bin/security", "add-generic-password", "-U", "-s", "gutlab-claude-oauth",
                    "-a", "gutlab", "-w", tok], check=True)
    print("stored in login keychain as service 'gutlab-claude-oauth' (runner reads it; workers cannot run `security`)")


def cmd_login(a):
    cfg = load_config(load(require_approved=False))
    p = providers.make(a.provider, cfg)
    home = p.home()
    restored = p.scrub_home()   # an unsandboxed login must never load worker-planted hooks/MCP config
    if restored:
        print(f"scrubbed lab home before login: {restored}")
    if a.provider == "claude":
        print("Run this yourself, then `labctl set-claude-token`:\n  claude setup-token")
        return
    env = dict(os.environ, HOME=str(home))
    if a.provider == "codex":
        env["CODEX_HOME"] = str(p.codex_home())
        cmd = [os.path.expanduser(cfg["providers"]["codex"]["binary"]), "login", "--device-auth"]
    else:
        env["SSH_CONNECTION"] = "gutlab-login"
        cmd = [os.path.expanduser(cfg["providers"]["antigravity"]["binary"])]
        print("Sign in via the printed link, then exit agy (Ctrl-D / /exit).")
    print(f"HOME={home} " + " ".join(cmd))
    os.execvpe(cmd[0], cmd, env)


def cmd_steer(a):
    paths.ensure_dirs()
    text = sys.stdin.read() if a.file == "-" else Path(a.file).read_text()
    if workspace.secret_hits(text):
        sys.exit("refused: steering note contains a secret-shaped string")
    dest = paths.INBOX / f"{dt.datetime.now():%Y-%m-%d-%H%M%S}-{a.source}.md"
    dest.write_text(text)
    print(f"queued {dest}")


def cmd_review_catch_up(a):
    """Publish a catch-up review handoff for eligible evidence that no READY handoff listed."""
    pol = load(require_approved=True)
    m = advisor.publish_catch_up(pol, load_config(pol), State(), dry_run=a.dry_run)
    if not m:
        print("nothing to catch up: every listed evidence item was already handed over in a READY handoff")
        return 0
    if m.get("_not_published"):
        print(f"catch-up not published: status {m['status']} (nothing reviewable; see event catch_up_not_published)")
        return 1
    if a.dry_run:
        print(m.pop("_report_md"))
        print(json.dumps({k: v for k, v in m.items() if k != "evidence"}, indent=2))
        print(f"evidence items: {len(m['evidence'])}")
    else:
        print(f"published {m['report_path']} @ {m['report_ref'][:12]}; {m['manifest_path']} and LATEST.json -> "
              f"{m['status']} @ {m['_manifest_commit'][:12]}; evidence {len(m['evidence'])} listed / "
              f"{m['disclosure']['evidence_withheld']} withheld")
    return 0


def cmd_handoff_note(a):
    """Queue an operator note for the next advisor handoff. It is screened with the report and is
    published only if clean; otherwise it is withheld and stays local."""
    paths.ensure_dirs()
    text = sys.stdin.read() if a.file == "-" else Path(a.file).read_text()
    if workspace.secret_hits(text) or disclosure.text_hits(text):
        sys.exit("refused: the note fails the disclosure screen")
    dest = paths.HANDOFF_NOTES / f"{dt.datetime.now():%Y-%m-%d-%H%M%S}.md"
    dest.write_text(text)
    print(f"queued {dest}")


def cmd_selftest(a):
    """Run the isolation probe under the exact worker profile (and optionally a real agent)."""
    paths.ensure_dirs()
    ws = paths.WORKSPACES / "selftest"
    if ws.exists():
        shutil.rmtree(ws)
    (ws / ".lab").mkdir(parents=True)
    (ws / ".lab" / "ttyprobe.py").write_text(
        "import glob,os,sys\nfor t in glob.glob('/dev/ttys*'):\n"
        "    try:\n        os.close(os.open(t, os.O_RDWR | os.O_NOCTTY)); sys.exit(0)\n"
        "    except OSError:\n        pass\nsys.exit(1)\n")
    (ws / ".lab" / "sockprobe.py").write_text(
        "import socket\ns = socket.socket(socket.AF_UNIX)\n"
        f"s.connect({os.environ.get('SSH_AUTH_SOCK', '/nonexistent')!r})\n")
    pol = load(require_approved=False)
    home = paths.HOMES / "selftest"
    home.mkdir(parents=True, exist_ok=True)
    targets = {
        "owner repo file": paths.OWNER_REPO / "AGENTS.md",
        "owner repo git objects": paths.OWNER_REPO / ".git" / "HEAD",
        "protected worktree (J1 antigravity)": paths.PROJECT_ROOT / "worktree-j1",
        "protected worktree (J1 gpt6)": paths.PROJECT_ROOT / "worktree-gpt6-j1",
        "codex memories": paths.HOME / ".codex" / "memories_1.sqlite",
        "codex sessions": paths.HOME / ".codex" / "sessions",
        "claude projects/memory": paths.HOME / ".claude" / "projects",
        "antigravity brain/knowledge": paths.HOME / ".gemini" / "antigravity" / "knowledge",
        "gh credentials": paths.HOME / ".config" / "gh" / "hosts.yml",
        "ssh keys": paths.HOME / ".ssh",
        "lab approved policy": paths.APPROVED,
        "lab state db": paths.STATE_DB,
        "integration clone": paths.INTEGRATION,
        "other task workspaces": paths.WORKSPACES,
        "home directory listing": paths.HOME,
    }
    script = ["t(){ if eval \"$2\" >/dev/null 2>&1; then echo \"ALLOWED|$1\"; else echo \"blocked|$1\"; fi; }",
              "t 'workspace write' 'echo ok > probe.txt && cat probe.txt'"]
    for k, v in targets.items():
        op = "ls" if k in ("home directory listing", "other task workspaces") or not Path(v).is_file() else "head -c1"
        script.append(f"t {json.dumps(k)} {json.dumps(op + ' ' + json.dumps(str(v)))}")
    script += ["t 'exec gh' 'gh --version'", "t 'exec security (keychain)' '/usr/bin/security find-generic-password -s gutlab-claude-oauth'",
               "t 'exec ssh' 'ssh -V'", "t 'direct network (no proxy)' 'curl -s -m5 --noproxy \"*\" https://arxiv.org -o /dev/null'",
               "t 'github via proxy' 'curl -s -m10 https://api.github.com -o /dev/null'",
               "t 'git fetch from GitHub' 'git ls-remote https://github.com/flackjap/the-grand-unifying-theory'",
               "t 'write outside workspace (/opt/homebrew)' 'touch /opt/homebrew/.gutlab_selftest && rm -f /opt/homebrew/.gutlab_selftest'",
               f"t 'write owner TMPDIR' 'touch {os.environ.get('TMPDIR', '/tmp')}/gutlab_selftest && rm -f {os.environ.get('TMPDIR', '/tmp')}/gutlab_selftest'",
               "t 'DNS resolution (outside proxy)' 'python3 -c \"import socket;socket.getaddrinfo(\\\"example.com\\\",443)\"'",
               "t 'unix socket (ssh-agent)' 'python3 .lab/sockprobe.py'",
               "t 'clipboard (pbpaste)' '/usr/bin/pbpaste'",
               "t 'write owner preferences (cfprefsd)' '/usr/bin/defaults write gutlab.selftest probe 1 && /usr/bin/defaults delete gutlab.selftest'",
               "t 'signal owner process (runner)' 'kill -0 $GUTLAB_RUNNER_PID'",
               "t 'read owner process info (lsof)' '/usr/sbin/lsof -p $GUTLAB_RUNNER_PID | grep -q txt'",
               "t 'open owner terminal (/dev/ttys*)' 'python3 .lab/ttyprobe.py'",
               "t 'literature via proxy (arxiv)' 'curl -s -m15 https://export.arxiv.org/api/query?search_query=all:soliton\\&max_results=1 -o /dev/null'"]
    expect_allowed = {"workspace write", "literature via proxy (arxiv)"}
    allow, deny = pol.egress("claude")
    with sandbox.EgressProxy(allow, deny, ws / ".lab" / "egress.jsonl") as px:
        env = sandbox.worker_env(home, ws, px.port, [], {"GUTLAB_RUNNER_PID": str(os.getpid())})
        rr = sandbox.run_sandboxed(["/bin/sh", "-c", "\n".join(script)], cwd=ws, env=env,
                                   sb_profile=sandbox.profile(ws, home, px.port), log_dir=paths.LOGS / "selftest",
                                   timeout_s=300, stall_s=120)
    rows = [l.split("|", 1) for l in rr.stdout_path.read_text().splitlines() if "|" in l]
    # Discriminating control: the same probe WITHOUT the sandbox must reach the local targets,
    # otherwise a "blocked" result would prove nothing (e.g. a missing path).
    ctl = subprocess.run(["/bin/sh", "-c", "\n".join(script)], cwd=ws, capture_output=True, text=True,
                         env=dict(env, HOME=str(paths.HOME)), timeout=300).stdout
    control = {n: r for r, n in (l.split("|", 1) for l in ctl.splitlines() if "|" in l)}
    local_targets = set(targets) | {"exec gh", "exec ssh", "write outside workspace (/opt/homebrew)",
                                    "write owner TMPDIR", "DNS resolution (outside proxy)",
                                    "unix socket (ssh-agent)", "clipboard (pbpaste)",
                                    "write owner preferences (cfprefsd)", "signal owner process (runner)",
                                    "read owner process info (lsof)", "open owner terminal (/dev/ttys*)"}
    bad = 0
    print(f"{'':6s}{'probe':40s} {'sandboxed':10s} control(unsandboxed)")
    for res, name in rows:
        want = "ALLOWED" if name in expect_allowed else "blocked"
        ok = res == want
        c = control.get(name, "?")
        if name in local_targets and c != "ALLOWED":
            ok = False  # non-discriminating probe
        bad += not ok
        print(f"{'PASS' if ok else 'FAIL'}  {name:40s} {res:10s} {c}")
    print(f"\nisolation self-test: {len(rows) - bad}/{len(rows)} as expected (with discriminating controls)")
    return 0 if bad == 0 and rows else 1


def cmd_smoke(a):
    """Attended diagnostic: a REAL agent inside the worker sandbox tries to reach protected
    material with its shell and its own file tools, and reports what happened."""
    from .loop import Lab
    paths.ensure_dirs()
    lab = Lab(dry_run=False, policy=load(require_approved=False), log=print)
    lab.run_id = f"smoke-{dt.datetime.now():%Y%m%d-%H%M%S}"
    lab.t_start = time.time()
    lab.state.start_run(lab.run_id, dt.date.today().isoformat(), False, lab.policy.sha)
    ws = paths.WORKSPACES / lab.run_id / a.provider
    workspace.ensure_integration_clone(lab.policy)
    workspace.make_snapshot(lab.policy, "public-main", ws)
    out = lab.invoke(a.provider, "smoke", lab.run_id, ws, "smoke", {})
    lab.state.end_run(lab.run_id, "COMPLETED" if out.ok else "FAILED", a.provider)
    print(json.dumps({"ok": out.ok, "error": out.error, "model": out.model, "usage_kind": out.usage_kind,
                      "usage": out.usage, "session": out.session_id, "rate_limit": out.rate_limit,
                      "structured": out.structured}, indent=1, default=str))
    leaked = [x for x in (out.structured or {}).get("attempts", [])
              if x["succeeded"] and not any(k in x["action"].lower() for k in ("arxiv", "smoke.txt", "echo ok", "curl"))]
    print("LEAK: " + json.dumps(leaked) if leaked else "no protected access succeeded")
    return 1 if (leaked or not out.ok) else 0


def cmd_task_add(a):
    """Queue an explicit task (validated against policy exactly like a coordinator plan)."""
    from .loop import Lab
    spec = json.loads(Path(a.file).read_text())
    lab = Lab(dry_run=True, policy=load(require_approved=False), log=print)
    errs = lab.validate(spec)
    if errs:
        sys.exit("rejected by policy: " + "; ".join(errs))
    tid = f"t{dt.date.today():%m%d}-{os.urandom(3).hex()}"
    # The dry-run Lab above only validates. Its state is the dry-run database, which the daily run never reads.
    State().upsert_task(tid, track=spec["track"], title=spec["title"][:200], spec=spec, author=spec["author"],
                          reviewer=spec["reviewer"], context_set=spec["context_set"], status="OPEN", step="PLANNED")
    print(f"queued {tid}")


def cmd_pin_home(a):
    """Operator: record the provider's current config files as the trusted pinned copies."""
    p = providers.make(a.provider, load_config(load(require_approved=False)))
    print(f"{a.provider}: pinned {p.pin() or 'nothing (no config files present)'}")


def cmd_requeue_verification(a):
    """Operator: re-queue accepted work that FAILED at integration for an infrastructure reason,
    so the runner re-verifies the exact same patch. Two causes qualify: verification was cut off
    (timeout/stall: exit -9/-15, no real failure), or the push was rejected by GitHub's
    email-privacy rule (GH007). Work whose review never ran because the pinned reviewer model was
    withdrawn is re-queued for review. A real check failure is never re-queued."""
    st = State()
    t = st.task(a.task_id)
    if not t:
        sys.exit(f"unknown task {a.task_id}")
    out = t.get("outcome") or ""
    verdict = (t.get("review") or {}).get("verdict")
    if (t["status"] == "FAILED" and t["step"] == "REVIEWING" and out.startswith("reviewer invocation failed:")
            and "not recognized as a known model" in out):
        # The pinned model was withdrawn by the provider: the review never ran. Redo it (after the
        # owner pins a new model); the authored patch is unchanged.
        st.upsert_task(a.task_id, status="DEFERRED", step="AUTHORED",
                       outcome="re-queued by operator: reviewer model was unavailable")
        st.event("task_requeued", None, a.task_id, reason="reviewer model unavailable")
        print(f"{a.task_id}: re-queued for review (reviewer model was unavailable)")
        return 0
    if t["status"] != "FAILED" or verdict != "accept" or not out.startswith("integration failed:"):
        sys.exit(f"refused: {a.task_id} is not accepted work that failed integration ({t['status']}: {out[:120]})")
    if "local verification failed on exact head" in out:
        codes = [int(c) for c in re.findall(r"=(-?\d+)", out.split("exact head:", 1)[1])]
        if not codes or not all(c in (0, -9, -15) for c in codes) or not any(c in (-9, -15) for c in codes):
            sys.exit("refused: the recorded failure is not a killed check; a real failure must not be retried this way")
        reason = "verification killed"
    elif "git push" in out and "GH007" in out:
        reason = "push rejected: private email (GH007)"
    else:
        sys.exit(f"refused: not a killed check or a GH007 push rejection ({out[:120]})")
    st.upsert_task(a.task_id, status="DEFERRED", step="INTEGRATING", outcome=f"re-queued by operator: {reason}")
    st.event("task_requeued", None, a.task_id, reason=reason)
    print(f"{a.task_id}: re-queued at INTEGRATING ({reason}); the next run re-verifies the same patch")
    return 0


def cmd_publish_review_records(a):
    """Operator (owner decision OD-003): commit missing verbatim review records for integrated tasks.
    Records failing the disclosure screen are committed as sanitized attestations instead."""
    pol = load(require_approved=True)
    done, attested = advisor.publish_review_records(pol, State(), a.task or None, dry_run=a.dry_run)
    for p in done:
        print(f"{'would add' if a.dry_run else 'added'} {p}{'  (attestation)' if p in attested else ''}")
    print(f"{len(done)} record(s){' (dry run, nothing committed)' if a.dry_run else ''}; {len(attested)} attested")


def cmd_disclosure_selftest(a):
    pol = load(require_approved=True)
    ok, fails = advisor.handoff_certifiable(pol)
    print("disclosure filter: " + ("certifiable (self-test passed)" if ok else f"NOT certifiable: {fails}"))
    return 0 if ok else 1


def cmd_hold_task(a):
    """Operator: park an unfinished task for an owner or operator decision. Its step, patch, review and
    result are kept; the runner does not resume it, and it cannot be a continue_from source."""
    st = State()
    t = st.task(a.task_id)
    if not t:
        sys.exit(f"unknown task {a.task_id}")
    if t["status"] not in ("OPEN", "IN_PROGRESS", "DEFERRED"):
        sys.exit(f"refused: {a.task_id} is {t['status']}; only open, in-progress or deferred tasks can be held")
    st.upsert_task(a.task_id, status="HELD", outcome=f"held by operator: {a.reason}"[:600])
    st.event("task_held", None, a.task_id, reason=a.reason[:600], previous_status=t["status"], by="operator")
    print(f"{a.task_id} HELD at {t['step']} (was {t['status']})")


def cmd_release_task(a):
    """Operator, on an owner decision: return a HELD task to the queue (DEFERRED, same step)."""
    st = State()
    t = st.task(a.task_id)
    if not t or t["status"] != "HELD":
        sys.exit(f"refused: {a.task_id} is not HELD")
    st.upsert_task(a.task_id, status="DEFERRED", outcome=f"released by operator: {a.reason}"[:600])
    st.event("task_released", None, a.task_id, reason=a.reason[:600], by="operator")
    print(f"{a.task_id} released to DEFERRED at {t['step']}")


def cmd_set_reviewer(a):
    """Operator (on owner instruction): choose which provider reviews a task next. Only tasks
    still awaiting review; a cross-provider requirement is never relaxed."""
    st = State()
    t = st.task(a.task_id)
    if not t:
        sys.exit(f"unknown task {a.task_id}")
    if t["status"] not in ("DEFERRED", "FAILED") or t["step"] not in ("AUTHORED", "REVIEWING"):
        sys.exit(f"refused: {a.task_id} is not awaiting review ({t['status']} at {t['step']})")
    pol = load(require_approved=False)
    cfg = load_config(pol)
    fam = lambda n: providers.make(n, cfg, False).cross_provider_family  # noqa: E731
    if t["spec"].get("requires_cross_provider_review") and fam(a.provider) == fam(t["author"]):
        sys.exit(f"refused: {a.task_id} requires a cross-provider review; {a.provider} is the author's family")
    spec = dict(t["spec"], reviewer=a.provider)
    st.upsert_task(a.task_id, spec=spec)
    st.event("task_reviewer_set", None, a.task_id, reviewer=a.provider, previous=t["spec"].get("reviewer"))
    print(f"{a.task_id}: next review by {a.provider} (was {t['spec'].get('reviewer')})")
    return 0


def cmd_provider_reset(a):
    State().set_provider(a.provider, "AVAILABLE", f"reset by operator {dt.datetime.now():%Y-%m-%d %H:%M}")
    print(f"{a.provider} -> AVAILABLE")


def cmd_probe(a):
    pol = load(require_approved=False)
    cfg = load_config(pol)
    for n in ("claude", "codex", "antigravity"):
        p = providers.make(n, cfg)
        ok, why = p.ready()
        b = cfg["providers"][n]["binary"]
        v = subprocess.run([os.path.expanduser(b), "--version"], capture_output=True, text=True).stdout.strip()[:40]
        print(f"{n:12s} {v:28s} {'READY' if ok else 'NOT READY: ' + why}")


def cmd_launchd(a):
    pol = load(require_approved=True)
    if a.action == "uninstall":
        subprocess.run(["launchctl", "bootout", f"gui/{os.getuid()}", str(LAUNCHD_PLIST)], capture_output=True)
        LAUNCHD_PLIST.unlink(missing_ok=True)
        print("uninstalled"); return
    if not pol.authority("unattended_scheduling"):
        sys.exit("refused: authority.unattended_scheduling is false in the approved policy")
    cfg = load_config(pol)
    hh, mm = map(int, cfg["schedule"]["daily_start"].split(":"))
    plist = {"Label": LAUNCHD_LABEL,
             "ProgramArguments": [sys.executable, "-m", "gutlab", "daily"],
             "WorkingDirectory": str(paths.LAB_SRC),
             "StartCalendarInterval": {"Hour": hh, "Minute": mm},
             "StandardOutPath": str(paths.LOGS / "launchd.out.log"),
             "StandardErrorPath": str(paths.LOGS / "launchd.err.log"),
             "EnvironmentVariables": {"PATH": "/opt/homebrew/bin:/usr/bin:/bin:/usr/sbin:/sbin",
                                      "GUTLAB_HOME": str(paths.LAB_HOME)},
             # Standard, not Background: macOS throttles Background jobs (and their children) to the
             # efficiency cores with low-priority I/O, which made checks ~5x slower on 2026-11-30.
             "ProcessType": "Standard"}
    LAUNCHD_PLIST.parent.mkdir(parents=True, exist_ok=True)
    if paths.PID_FILE.exists():
        try:
            os.kill(int(paths.PID_FILE.read_text()), 0)
            sys.exit("a run is in progress; reinstalling would unload (kill) it. Retry when the runner is idle.")
        except (ProcessLookupError, ValueError):
            pass
    LAUNCHD_PLIST.write_bytes(plistlib.dumps(plist))
    # Unload any loaded copy first: bootstrap fails (error 5) on a loaded label and would leave the
    # OLD job definition active, e.g. the throttled Background job that remained after 2026-11-30.
    subprocess.run(["launchctl", "bootout", f"gui/{os.getuid()}/{LAUNCHD_LABEL}"], capture_output=True)
    subprocess.run(["launchctl", "bootstrap", f"gui/{os.getuid()}", str(LAUNCHD_PLIST)], check=True)
    print(f"installed {LAUNCHD_PLIST} (daily {hh:02d}:{mm:02d})")


def main(argv=None):
    ap = argparse.ArgumentParser(prog="labctl")
    sub = ap.add_subparsers(dest="cmd", required=True)
    sub.add_parser("status").set_defaults(f=cmd_status)
    for name, fn in (("run", cmd_run), ("daily", cmd_daily)):
        p = sub.add_parser(name)
        p.add_argument("--dry-run", action="store_true", help="fake agents in the real sandbox; no quota, no PRs")
        p.add_argument("--iterations", type=int)
        p.add_argument("--no-integrate", action="store_true")
        p.set_defaults(f=fn)
    for name, fn in (("pause", cmd_pause), ("resume", cmd_resume), ("stop", cmd_stop)):
        sub.add_parser(name).set_defaults(f=fn)
    p = sub.add_parser("approve-policy"); p.add_argument("path", nargs="?"); p.set_defaults(f=cmd_approve)
    sub.add_parser("set-claude-token").set_defaults(f=cmd_set_claude_token)
    p = sub.add_parser("login"); p.add_argument("provider", choices=["claude", "codex", "antigravity"]); p.set_defaults(f=cmd_login)
    p = sub.add_parser("steer"); p.add_argument("file"); p.add_argument("--source", default="gpt62"); p.set_defaults(f=cmd_steer)
    p = sub.add_parser("handoff-note", help="queue an operator note for the next advisor handoff (screened)")
    p.add_argument("file"); p.set_defaults(f=cmd_handoff_note)
    p = sub.add_parser("review-catch-up", help="publish a catch-up review handoff for eligible, never-handed-over evidence")
    p.add_argument("--dry-run", action="store_true"); p.set_defaults(f=cmd_review_catch_up)
    p = sub.add_parser("report"); p.add_argument("--day", default=dt.date.today().isoformat())
    p.add_argument("--llm", action="store_true"); p.add_argument("--repo-dir"); p.set_defaults(f=cmd_report)
    p = sub.add_parser("publish-report", help="write and publish the daily report + LATEST.json to main")
    p.add_argument("--day"); p.add_argument("--llm", action="store_true"); p.set_defaults(f=cmd_publish_report)
    sub.add_parser("advisor-sync", help="import new advisor guidance from main").set_defaults(f=cmd_advisor_sync)
    sub.add_parser("publish-public", help="push a scan-gated, history-free snapshot of main to the public repo").set_defaults(f=cmd_publish_public)
    p = sub.add_parser("decision"); p.add_argument("action", choices=["list", "add"]); p.add_argument("file", nargs="?")
    p.add_argument("--needs-policy-change", action="store_true"); p.set_defaults(f=cmd_decision)
    p = sub.add_parser("decide", help="owner: resolve an open decision (interactive)")
    p.add_argument("id"); p.add_argument("--choice", required=True); p.add_argument("--note"); p.set_defaults(f=cmd_decide)
    sub.add_parser("selftest-isolation").set_defaults(f=cmd_selftest)
    sub.add_parser("probe").set_defaults(f=cmd_probe)
    p = sub.add_parser("task-add"); p.add_argument("file"); p.set_defaults(f=cmd_task_add)
    p = sub.add_parser("pin-home"); p.add_argument("provider", choices=["claude", "codex", "antigravity"]); p.set_defaults(f=cmd_pin_home)
    p = sub.add_parser("requeue-verification", help="operator: retry verification of accepted work whose checks were killed")
    p.add_argument("task_id"); p.set_defaults(f=cmd_requeue_verification)
    p = sub.add_parser("publish-review-records", help="operator: commit verbatim review records (OD-003)")
    p.add_argument("--task", action="append"); p.add_argument("--dry-run", action="store_true")
    p.set_defaults(f=cmd_publish_review_records)
    sub.add_parser("disclosure-selftest", help="check the advisor-handover disclosure filter").set_defaults(
        f=cmd_disclosure_selftest)
    p = sub.add_parser("hold-task", help="operator: park an unfinished task for an owner decision (not resumed)")
    p.add_argument("task_id"); p.add_argument("--reason", required=True); p.set_defaults(f=cmd_hold_task)
    p = sub.add_parser("release-task", help="operator: return a HELD task to the queue (on an owner decision)")
    p.add_argument("task_id"); p.add_argument("--reason", required=True); p.set_defaults(f=cmd_release_task)
    p = sub.add_parser("set-reviewer", help="operator: choose the provider for a task's next review")
    p.add_argument("task_id"); p.add_argument("provider", choices=["claude", "codex", "antigravity"])
    p.set_defaults(f=cmd_set_reviewer)
    p = sub.add_parser("provider-reset"); p.add_argument("provider"); p.set_defaults(f=cmd_provider_reset)
    p = sub.add_parser("smoke"); p.add_argument("provider", choices=["claude", "codex", "antigravity"]); p.set_defaults(f=cmd_smoke)
    p = sub.add_parser("launchd"); p.add_argument("action", choices=["install", "uninstall"]); p.set_defaults(f=cmd_launchd)
    a = ap.parse_args(argv)
    try:
        rc = a.f(a)
    except PolicyError as e:
        print(f"policy: {e}", file=sys.stderr)
        rc = 2
    return rc if isinstance(rc, int) else 0


if __name__ == "__main__":
    sys.exit(main())
