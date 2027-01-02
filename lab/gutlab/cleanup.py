"""Clear the repository copies of finished tasks, after archiving what exists only there.

Every author and reviewer works in a full copy of the repository under `ws/<task>/`, and nothing
else removes them. Once a task is merged the runner reads only the small record files beside the
copies. REJECTED, FAILED and BLOCKED tasks can be continued from their folders, so they stay.

Archives are local (`preserved/finished-tasks/<task>/`). They can hold review texts that the
disclosure screen withheld, so they must never be committed.
"""

from __future__ import annotations

import hashlib
import io
import json
import os
import re
import shutil
import stat
import subprocess
import tarfile
import time
from pathlib import Path

from . import paths

_TASK = re.compile(r"t\d{4}-[0-9a-f]{6}")
_COPY = re.compile(r"(author|review)-r\d+-[0-9a-f]{6}")


def _blob(data: bytes) -> str:
    """The id git gives this content, so files can be compared with the history of main."""
    return hashlib.sha1(b"blob %d\0" % len(data) + data).hexdigest()


def _copies(task_dir: Path) -> list[Path]:
    if not task_dir.is_dir():
        return []
    return sorted(p for p in task_dir.iterdir() if _COPY.fullmatch(p.name) and p.is_dir() and not p.is_symlink())


def _not_finished(task_dir: Path, commit: str, repo: Path) -> str:
    """Why this task's copies must stay, or an empty string."""
    try:
        merged = json.loads((task_dir / "integration.json").read_text()).get("merged")
    except (OSError, ValueError):
        return "no readable merge record"
    if not merged:
        return "not merged"
    r = subprocess.run(["git", "merge-base", "--is-ancestor", commit, "refs/remotes/origin/main"], cwd=repo,
                       capture_output=True)
    return "" if r.returncode == 0 else "its commit is not on main"


def unique_files(task_dir: Path, on_main: set[str]) -> list[tuple[str, str, Path | None]]:
    """(content id, path, file) for everything in the copies that main does not have. Links are
    recorded by target and not followed. Anything unreadable raises, so the task is kept."""
    def fail(e):
        raise e
    out = []
    for copy in _copies(task_dir):
        for d, dirs, files in os.walk(copy, onerror=fail):
            for name in sorted(dirs + files):
                p = Path(d) / name
                rel, mode = str(p.relative_to(task_dir)), p.lstat().st_mode
                if stat.S_ISLNK(mode):
                    out.append((f"link:{os.readlink(p)}", rel, None))
                elif stat.S_ISREG(mode) and (sha := _blob(p.read_bytes())) not in on_main:
                    out.append((sha, rel, p))
    return out


def write_archive(dest: Path, files: list[tuple[str, str, Path | None]]) -> None:
    """Each distinct content once as blobs/<xx>/<id>, and a manifest that names every path."""
    done = set()
    with tarfile.open(dest / "files.tar.gz", "w:gz", compresslevel=6) as tf:
        for sha, _, p in files:
            if p is None or sha in done:
                continue
            data = p.read_bytes()
            info = tarfile.TarInfo(f"blobs/{sha[:2]}/{sha}")
            info.size, info.mode = len(data), 0o444
            tf.addfile(info, io.BytesIO(data))
            done.add(sha)
    rows = [f"{json.dumps(sha)[1:-1]}\t{p.stat().st_size if p else 0}\t{json.dumps(rel)}\n" for sha, rel, p in files]
    (dest / "MANIFEST.tsv").write_text("git_blob_sha1\tsize\tpath\n" + "".join(rows))


def verify_archive(dest: Path, files: list[tuple[str, str, Path | None]]) -> None:
    """Read everything back. Raises unless the archive holds exactly the expected contents."""
    found = set()
    with tarfile.open(dest / "files.tar.gz") as tf:
        for m in tf:
            sha = m.name.rsplit("/", 1)[-1]
            if _blob(tf.extractfile(m).read()) != sha:
                raise RuntimeError(f"archived content {sha} is damaged")
            found.add(sha)
    if found != {sha for sha, _, p in files if p is not None}:
        raise RuntimeError("the archive is incomplete")
    if len((dest / "MANIFEST.tsv").read_text().splitlines()) != len(files) + 1:
        raise RuntimeError("the manifest is incomplete")


def _archive(tid: str, files: list[tuple[str, str, Path | None]]) -> Path:
    base = paths.PRESERVED / "finished-tasks"
    base.mkdir(parents=True, exist_ok=True)
    n, dest = 1, base / tid
    while dest.exists():   # left by a removal that was interrupted: never overwrite it
        n, dest = n + 1, base / f"{tid}-{n + 1}"
    tmp = base / f".{dest.name}.partial"
    shutil.rmtree(tmp, ignore_errors=True)
    tmp.mkdir()
    try:
        write_archive(tmp, files)
        verify_archive(tmp, files)
        tmp.rename(dest)
    except BaseException:
        shutil.rmtree(tmp, ignore_errors=True)
        raise
    return dest


def _remove(copy: Path) -> None:
    for d, _, _ in os.walk(copy):   # agents leave read-only folders behind
        os.chmod(d, 0o700)
    shutil.rmtree(copy)


def clear_finished(state, keep_days: float, repo: Path | None = None, now: float | None = None) -> dict:
    """Archive and remove the copies of every task that is DONE, merged into main and untouched for
    `keep_days`. A problem with one task keeps that task and does not stop the others."""
    repo = repo or paths.INTEGRATION
    before = (now or time.time()) - keep_days * 86400
    rows = state.conn.execute("SELECT id, commit_sha FROM tasks WHERE status='DONE' AND commit_sha IS NOT NULL "
                              "AND updated < ? ORDER BY id", (before,)).fetchall()
    res, on_main = {"cleared": [], "kept": []}, None
    for tid, commit in rows:
        task_dir = paths.WORKSPACES / tid
        if not _TASK.fullmatch(tid) or not _copies(task_dir):
            continue
        try:
            why = _not_finished(task_dir, commit, repo)
            if why:
                res["kept"].append({"task": tid, "why": why})
                continue
            if on_main is None:
                out = subprocess.run(["git", "rev-list", "--objects", "refs/remotes/origin/main"], cwd=repo, check=True,
                                     capture_output=True, text=True).stdout
                on_main = {line.split(" ", 1)[0] for line in out.splitlines()}
            files = unique_files(task_dir, on_main)
            dest = _archive(tid, files)
            for copy in _copies(task_dir):
                _remove(copy)
        except Exception as e:  # noqa: BLE001 - keep this task, look at the next
            res["kept"].append({"task": tid, "why": repr(e)[:200]})
            continue
        state.event("workspace_cleared", None, tid, files=len(files), archive=str(dest))
        res["cleared"].append(tid)
    return res
