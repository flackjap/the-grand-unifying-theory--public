"""Owner-decision register (stable IDs OD-NNN).

Stored at $LAB_HOME/decisions.json and published daily (sanitized) on the reports branch as
docs/research/OWNER_DECISIONS.md + owner-decisions.json, so the advisor can relay open
questions to the owner.

* The coordinator (or a human) may ADD a decision and update its analysis.
* Only the owner RESOLVES one, via `labctl decide` in an interactive terminal with a typed
  confirmation (the same pattern as `approve-policy`). A resolution that needs new authority
  (e.g. opening a gate) is recorded as an owner decision but has no effect until the owner
  also changes and approves the policy; the register says so explicitly.
* Each decision names what it blocks and what can continue, so one pending decision never
  stops the whole lab.
"""

from __future__ import annotations

import datetime as dt
import json
import sys

from . import paths

FIELDS = ("question", "significance", "options", "recommended", "reasoning", "blocks", "continues")
CONFIRM = "I DECIDE"


def _file():
    return paths.LAB_HOME / "decisions.json"


def load() -> dict:
    f = _file()
    return json.loads(f.read_text()) if f.exists() else {"next": 1, "items": {}}


def save(d: dict) -> None:
    f = _file()
    tmp = f.with_suffix(".tmp")
    tmp.write_text(json.dumps(d, indent=2, ensure_ascii=False) + "\n")
    tmp.replace(f)


def add(item: dict, needs_policy_change: bool = False) -> str:
    missing = [k for k in FIELDS if not item.get(k)]
    if missing:
        raise ValueError(f"decision missing fields: {missing}")
    d = load()
    did = f"OD-{d['next']:03d}"
    d["next"] += 1
    d["items"][did] = {**{k: item[k] for k in FIELDS}, "id": did, "status": "OPEN",
                       "needs_policy_change": needs_policy_change,
                       "opened": dt.date.today().isoformat(), "resolution": None}
    save(d)
    return did


def match_option(it: dict, choice: str) -> str:
    """The choice must be one of the declared options: exact text (case-insensitive) or a 1-based index."""
    opts = it["options"]
    c = choice.strip()
    if c.isdigit() and 1 <= int(c) <= len(opts):
        return opts[int(c) - 1]
    for o in opts:
        if o.strip().lower() == c.lower():
            return o
    raise ValueError(f"choice {choice!r} is not one of the declared options: {opts}")


def resolve_interactive(did: str, choice: str, note: str) -> dict:
    if not (sys.stdin.isatty() and sys.stdout.isatty()):
        raise PermissionError("decide requires an interactive terminal (owner action)")
    d = load()
    it = d["items"].get(did)
    if not it or it["status"] != "OPEN":
        raise KeyError(f"{did} is not an open decision")
    choice = match_option(it, choice)
    print(f"{did}: {it['question']}\nOptions: {it['options']}\nChoice: {choice}\nNote: {note}")
    if it["needs_policy_change"]:
        print("NOTE: this decision needs new authority; it has no effect until the policy is changed and re-approved.")
    if input(f'Type exactly "{CONFIRM} {did}" to record: ').strip() != f"{CONFIRM} {did}":
        raise PermissionError("confirmation mismatch; nothing recorded")
    it.update(status="RESOLVED", resolution={"choice": choice, "note": note, "by": "owner",
                                             "at": dt.datetime.now().isoformat(timespec="seconds")})
    save(d)
    return it


def open_items() -> list[dict]:
    return [v for v in load()["items"].values() if v["status"] == "OPEN"]


def render_md() -> str:
    d = load()
    L = ["# Owner decisions register", "",
         "Maintained by the research lab. Decisions are resolved only by the owner through the lab's "
         "authorization mechanism (`labctl decide`, or a policy change approved with `labctl approve-policy`). "
         "A pending decision blocks only the work listed under it.", ""]
    for status in ("OPEN", "RESOLVED"):
        items = [v for v in d["items"].values() if v["status"] == status]
        L += [f"## {status.title()} ({len(items)})", ""]
        for v in items:
            L += [f"### {v['id']}: {v['question']}", "",
                  f"- **Significance:** {v['significance']}",
                  "- **Options:** " + "; ".join(v["options"]),
                  f"- **Recommended:** {v['recommended']} ({v['reasoning']})",
                  "- **Blocks:** " + "; ".join(v["blocks"]),
                  "- **Can continue meanwhile:** " + "; ".join(v["continues"]),
                  f"- **Needs a policy change:** {'yes' if v['needs_policy_change'] else 'no'}",
                  f"- Opened {v['opened']}" + (f"; resolved {v['resolution']['at']}: **{v['resolution']['choice']}**"
                                                f" ({v['resolution']['note']})" if v["resolution"] else ""), ""]
    return "\n".join(L) + "\n"


def render_json() -> str:
    return json.dumps(load()["items"], indent=2, ensure_ascii=False) + "\n"
