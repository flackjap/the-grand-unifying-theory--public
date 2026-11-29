"""Authorization policy: load the owner-approved copy, verify its hash, answer questions.

The runner never writes the approved copy except through `approve()`, which demands an
interactive TTY and a typed confirmation phrase. Workers cannot reach LAB_HOME/approved.
"""

from __future__ import annotations

import fnmatch
import hashlib
import shutil
import sys
import tomllib
from dataclasses import dataclass
from pathlib import Path

from . import paths


class PolicyError(RuntimeError):
    pass


def sha256_file(p: Path) -> str:
    return hashlib.sha256(p.read_bytes()).hexdigest()


def glob_match(path: str, pattern: str) -> bool:
    """fnmatch with '**' meaning any depth (fnmatch '*' already crosses '/')."""
    if pattern.endswith("/**"):
        base = pattern[:-3]
        return path == base or path.startswith(base + "/") or fnmatch.fnmatchcase(path, pattern)
    return fnmatch.fnmatchcase(path, pattern)


@dataclass
class Policy:
    data: dict
    sha: str
    source: Path

    # ---- authority -------------------------------------------------------
    def authority(self, key: str) -> bool:
        return bool(self.data.get("authority", {}).get(key, False))

    # ---- gates -----------------------------------------------------------
    @property
    def closed_gates(self) -> list[str]:
        return list(self.data["gates"]["closed"])

    @property
    def open_tracks(self) -> list[str]:
        return list(self.data["gates"]["open_tracks"])

    # ---- context ---------------------------------------------------------
    def context_set(self, name: str) -> dict:
        cs = self.data.get("context_sets", {}).get(name)
        if cs is None:
            raise PolicyError(f"unknown context set {name!r}")
        return cs

    def fetch_allowed(self, ref: str) -> bool:
        return any(glob_match(ref, p) for p in self.data["git"]["fetch_allow"])

    # ---- paths -----------------------------------------------------------
    def classify_path(self, path: str) -> str:
        p = self.data["paths"]
        if any(glob_match(path, g) for g in p["immutable"]):
            return "immutable"
        if any(glob_match(path, g) for g in p["owner_only"]):
            return "owner_only"
        if any(glob_match(path, g) for g in p["writable"]):
            return "writable"
        return "not_writable"

    def merge_eligible_path(self, path: str) -> bool:
        return any(glob_match(path, g) for g in self.data["merge"]["eligible_paths"])

    def needs_cross_provider(self, path: str) -> bool:
        return any(glob_match(path, g) for g in self.data["merge"].get("require_cross_provider_for", []))

    # ---- ceilings / egress ------------------------------------------------
    @property
    def ceilings(self) -> dict:
        return self.data["ceilings"]

    def egress(self, provider: str) -> tuple[list[str], list[str]]:
        e = self.data["egress"]
        return list(e["common"]) + list(e.get(provider, [])), list(e["deny_always"])


def load(require_approved: bool = True) -> Policy:
    """Load the approved policy. With require_approved=False (tests, dry runs before
    approval) fall back to the repository copy but mark it unapproved via sha='UNAPPROVED'."""
    if paths.APPROVED_POLICY.exists() and paths.APPROVED_SHA.exists():
        want = paths.APPROVED_SHA.read_text().split()[0]
        got = sha256_file(paths.APPROVED_POLICY)
        if want != got:
            raise PolicyError(f"approved policy hash mismatch ({got[:12]} != {want[:12]}); refusing to run")
        return Policy(tomllib.loads(paths.APPROVED_POLICY.read_text()), got, paths.APPROVED_POLICY)
    if require_approved:
        raise PolicyError("no owner-approved policy; run `labctl approve-policy` interactively")
    return Policy(tomllib.loads(paths.POLICY_SRC.read_text()), "UNAPPROVED", paths.POLICY_SRC)


PHRASE = "I APPROVE THIS LAB POLICY"


def approve(src: Path) -> str:
    """Owner-only: copy `src` to the approved location after interactive confirmation."""
    if not (sys.stdin.isatty() and sys.stdout.isatty()):
        raise PolicyError("approve-policy requires an interactive terminal (owner action)")
    tomllib.loads(src.read_text())  # must parse
    digest = sha256_file(src)
    print(f"Policy file: {src}\nSHA-256:     {digest}\n")
    print("Authority switches:")
    data = tomllib.loads(src.read_text())
    for k, v in data.get("authority", {}).items():
        print(f"  {k:24s} = {v}")
    typed = input(f'\nType exactly "{PHRASE}" to approve: ')
    if typed.strip() != PHRASE:
        raise PolicyError("confirmation phrase mismatch; nothing approved")
    paths.APPROVED.mkdir(parents=True, exist_ok=True)
    shutil.copyfile(src, paths.APPROVED_POLICY)
    paths.APPROVED_SHA.write_text(f"{digest}  policy.toml\n")
    return digest


def load_config(policy: Policy) -> dict:
    """Operational config, clamped to policy ceilings."""
    cfg = tomllib.loads(paths.CONFIG_FILE.read_text())
    c = policy.ceilings
    s = cfg["schedule"]
    s["window_hours"] = min(s["window_hours"], c["hours_per_day"])
    s["iterations"] = min(s["iterations"], c["iterations_per_day"])
    s["invocations"] = min(s["invocations"], c["invocations_per_day"])
    s["concurrency"] = min(s["concurrency"], c["max_concurrency"])
    inv = cfg["invocation"]
    inv["timeout_minutes"] = min(inv["timeout_minutes"], c["invocation_timeout_minutes"])
    inv["retries"] = min(inv["retries"], c["max_retries_per_invocation"])
    cfg["per_provider_daily"] = dict(c["per_provider_invocations_per_day"])
    cfg["max_revisions"] = c["max_revisions_per_task"]
    return cfg
