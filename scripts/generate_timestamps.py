#!/usr/bin/env python3
"""
Generate findings/_timestamps.json from immutable git history on main.

Records the earliest commit timestamp (UTC ISO-8601) and short SHA when each
finding (findings/<slug>.md) and follow-up (findings/followups/<parent>/<id>.md)
was first added to git.
"""
from __future__ import annotations

import datetime as dt
import json
import os
import re
import subprocess
import sys

FINDING_RE = re.compile(r"^findings/([^/_][^/]*)\.md$")
FOLLOWUP_RE = re.compile(r"^findings/followups/([^/_][^/]*)/([^/_][^/]*)\.md$")


def to_utc_iso(raw_ts: str) -> str:
    parsed = dt.datetime.fromisoformat(raw_ts.strip().replace("Z", "+00:00"))
    return parsed.astimezone(dt.timezone.utc).strftime("%Y-%m-%dT%H:%M:%SZ")


def first_commit_following_renames(repo_root: str, rel_path: str) -> dict[str, str] | None:
    proc = subprocess.run(
        ["git", "log", "--follow", "--format=%cI %H", "--", rel_path],
        cwd=repo_root,
        capture_output=True,
        text=True,
        check=True,
    )
    lines = [ln.strip() for ln in proc.stdout.splitlines() if ln.strip()]
    if not lines:
        return None
    oldest = lines[-1].split(" ", 1)
    if len(oldest) != 2:
        return None
    return {"at": to_utc_iso(oldest[0]), "sha": oldest[1][:7]}


def main() -> int:
    repo_root = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
    proc = subprocess.run(
        [
            "git",
            "log",
            "--diff-filter=A",
            "--format=COMMIT %cI %H",
            "--name-only",
            "--",
            "findings/",
        ],
        cwd=repo_root,
        capture_output=True,
        text=True,
        check=True,
    )

    # git log walks newest -> oldest; overwriting keeps the earliest addition commit.
    findings: dict[str, dict[str, str]] = {}
    followups: dict[str, dict[str, str]] = {}

    cur_at = ""
    cur_sha = ""
    for raw_line in proc.stdout.splitlines():
        line = raw_line.strip()
        if not line:
            continue
        if line.startswith("COMMIT "):
            parts = line.split(" ", 2)
            if len(parts) == 3:
                cur_at = to_utc_iso(parts[1])
                cur_sha = parts[2][:7]
            continue
        if not cur_at:
            continue

        m_f = FINDING_RE.match(line)
        if m_f:
            if os.path.isfile(os.path.join(repo_root, line)):
                findings[m_f.group(1)] = {"at": cur_at, "sha": cur_sha}
            continue

        m_fu = FOLLOWUP_RE.match(line)
        if m_fu:
            if os.path.isfile(os.path.join(repo_root, line)):
                key = f"{m_fu.group(1)}/{m_fu.group(2)}"
                followups[key] = {"at": cur_at, "sha": cur_sha}

    # Backfill any files added via rename (missed by --diff-filter=A) using --follow.
    findings_dir = os.path.join(repo_root, "findings")
    for fn in sorted(os.listdir(findings_dir)):
        if not fn.endswith(".md") or fn.startswith("_"):
            continue
        slug = fn[:-3]
        if slug not in findings:
            entry = first_commit_following_renames(repo_root, f"findings/{fn}")
            if entry:
                findings[slug] = entry

    followups_dir = os.path.join(findings_dir, "followups")
    if os.path.isdir(followups_dir):
        for parent in sorted(os.listdir(followups_dir)):
            if parent.startswith("_"):
                continue
            pdir = os.path.join(followups_dir, parent)
            if not os.path.isdir(pdir):
                continue
            for fn in sorted(os.listdir(pdir)):
                if not fn.endswith(".md") or fn.startswith("_"):
                    continue
                key = f"{parent}/{fn[:-3]}"
                if key not in followups:
                    entry = first_commit_following_renames(
                        repo_root, f"findings/followups/{parent}/{fn}"
                    )
                    if entry:
                        followups[key] = entry

    payload = {
        "findings": dict(sorted(findings.items())),
        "followups": dict(sorted(followups.items())),
    }

    out_path = os.path.join(repo_root, "findings", "_timestamps.json")
    rendered = json.dumps(payload, indent=2, sort_keys=False) + "\n"
    prev = ""
    if os.path.isfile(out_path):
        with open(out_path, "r", encoding="utf-8") as fh:
            prev = fh.read()
    if prev != rendered:
        with open(out_path, "w", encoding="utf-8") as fh:
            fh.write(rendered)
        print(
            f"Updated {out_path} ({len(findings)} findings, {len(followups)} followups)."
        )
    else:
        print(
            f"No timestamp changes ({len(findings)} findings, {len(followups)} followups)."
        )
    return 0


if __name__ == "__main__":
    sys.exit(main())
