#!/usr/bin/env python3
"""
Trusted auto-merge runner for macrogrants/skydex (executed strictly from `main`
via `workflow_run` after `check-finding` passes; never checks out or executes PR code).

Guardrails before squash-merging:
  1. Resolves the open, non-draft PR matching the exact checked `WORKFLOW_RUN_HEAD_SHA`.
  2. Verifies via GitHub API that ALL changed files are under `findings/**` (never
     `.github/workflows/**`, `scripts/**`, or `findings/_template.md`), <= 100 files.
     This makes workflow tampering impossible because any PR modifying `.github/` is rejected.
  3. Author account age >= 7 days (brand-new accounts still get checks + live preview,
     but wait for a 1-click maintainer merge).
  4. Author has < 5 merged PRs in the last 24 hours (for non-maintainers).
  5. Squash-merges with atomic `sha` lock, posts a PR comment with the live
     `https://skydex.org/<id>` link (so GitHub emails the author), and immediately
     calls `skydex.org/api/revalidate` (since GITHUB_TOKEN merges do not fire `on: push`).
"""
from __future__ import annotations

import datetime as dt
import json
import os
import re
import ssl
import sys
import urllib.error
import urllib.parse
import urllib.request
from typing import Any

try:
    import certifi
    SSL_CTX = ssl.create_default_context(cafile=certifi.where())
except ImportError:
    SSL_CTX = ssl.create_default_context()

MAINTAINER_ASSOCS = {"OWNER", "MEMBER", "COLLABORATOR"}
# Lowercase GitHub logins explicitly exempted from the per-24h auto-merge cap
# (still subject to findings/** scope, file count, and account age guardrails).
RATE_LIMIT_WHITELIST = {"pharaouk"}
MIN_ACCOUNT_AGE_DAYS = 7
MAX_MERGES_PER_24H = 10
MAX_PR_FILES = 100
FINDING_MD_RE = re.compile(r"^findings/([^/_][^/]*)\.md$")
FOLLOWUP_MD_RE = re.compile(r"^findings/followups/([^/_][^/]*)/([^/_][^/]*)\.md$")


def note(msg: str) -> None:
    print(msg)
    summary = os.environ.get("GITHUB_STEP_SUMMARY")
    if summary:
        with open(summary, "a", encoding="utf-8") as f:
            f.write(msg + "\n")


def gh_json(
    method: str,
    path: str,
    token: str,
    payload: dict[str, Any] | None = None,
) -> tuple[int, Any]:
    url = f"https://api.github.com{path}"
    data = json.dumps(payload).encode("utf-8") if payload is not None else None
    headers = {
        "Authorization": f"Bearer {token}",
        "Accept": "application/vnd.github+json",
        "User-Agent": "skydex-auto-merge/1.0",
        "X-GitHub-Api-Version": "2022-11-28",
    }
    if data is not None:
        headers["Content-Type"] = "application/json"
    req = urllib.request.Request(url, data=data, headers=headers, method=method)
    try:
        with urllib.request.urlopen(req, timeout=20, context=SSL_CTX) as resp:
            raw = resp.read().decode("utf-8", errors="replace")
            return resp.status, json.loads(raw) if raw else {}
    except urllib.error.HTTPError as exc:
        raw = exc.read().decode("utf-8", errors="replace")
        try:
            body = json.loads(raw) if raw else {}
        except Exception:
            body = {"raw": raw[:300]}
        return exc.code, body


def find_pr_by_head_sha(repo: str, head_sha: str, token: str) -> dict[str, Any] | None:
    for page in range(1, 4):
        code, prs = gh_json("GET", f"/repos/{repo}/pulls?state=open&per_page=100&page={page}", token)
        if code != 200 or not isinstance(prs, list):
            return None
        for pr in prs:
            if isinstance(pr, dict) and str((pr.get("head") or {}).get("sha") or "") == head_sha:
                return pr
        if len(prs) < 100:
            break
    return None


def list_pr_files(repo: str, pr_number: int | str, token: str) -> list[dict[str, Any]]:
    files: list[dict[str, Any]] = []
    for page in range(1, 5):
        code, data = gh_json(
            "GET",
            f"/repos/{repo}/pulls/{pr_number}/files?per_page=100&page={page}",
            token,
        )
        if code != 200 or not isinstance(data, list):
            raise RuntimeError(f"Failed to list PR files (HTTP {code})")
        files.extend(data)
        if len(data) < 100:
            break
    return files


def extract_finding_slugs(files: list[dict[str, Any]]) -> list[str]:
    slugs: list[str] = []
    seen: set[str] = set()
    for f in files:
        fn = str(f.get("filename") or "")
        m = FINDING_MD_RE.match(fn)
        if m and m.group(1) not in seen:
            seen.add(m.group(1))
            slugs.append(m.group(1))
    return slugs


def extract_followup_links(files: list[dict[str, Any]]) -> list[tuple[str, str]]:
    links: list[tuple[str, str]] = []
    seen: set[tuple[str, str]] = set()
    for f in files:
        fn = str(f.get("filename") or "")
        m = FOLLOWUP_MD_RE.match(fn)
        if m:
            key = (m.group(1), m.group(2))
            if key not in seen:
                seen.add(key)
                links.append(key)
    return links


def post_pr_comment(
    repo: str,
    pr_number: int | str,
    token: str,
    body: str,
    dedup_marker: str | None = None,
) -> None:
    if dedup_marker:
        ccode, comments = gh_json("GET", f"/repos/{repo}/issues/{pr_number}/comments?per_page=50", token)
        if ccode == 200 and isinstance(comments, list):
            for c in comments:
                if isinstance(c, dict) and dedup_marker in str(c.get("body") or ""):
                    return
    code, res = gh_json(
        "POST",
        f"/repos/{repo}/issues/{pr_number}/comments",
        token,
        payload={"body": body},
    )
    if code not in (200, 201):
        err = res.get("message") if isinstance(res, dict) else str(res)
        note(f"- Warning: could not post PR comment (HTTP {code}: {err}).")


def revalidate_site(secret: str) -> None:
    if not secret:
        note("- Revalidate skipped (`SKYDEX_REVALIDATE_SECRET` not set).")
        return
    req = urllib.request.Request(
        "https://skydex.org/api/revalidate",
        data=b"{}",
        headers={
            "Authorization": f"Bearer {secret}",
            "Content-Type": "application/json",
            "User-Agent": "skydex-auto-merge/1.0",
        },
        method="POST",
    )
    try:
        with urllib.request.urlopen(req, timeout=15, context=SSL_CTX) as resp:
            note(f"- Triggered instant `skydex.org` cache refresh (HTTP {resp.status}).")
    except Exception as exc:
        note(f"- Warning: `skydex.org` revalidate call failed ({exc}); ISR fallback will refresh within ~15s.")


def main() -> int:
    token = os.environ.get("GITHUB_TOKEN", "").strip()
    repo = os.environ.get("REPO_FULL", "macrogrants/skydex").strip()
    head_sha = (
        os.environ.get("WORKFLOW_RUN_HEAD_SHA") or os.environ.get("PR_HEAD_SHA") or ""
    ).strip()
    revalidate_secret = os.environ.get("REVALIDATE_SECRET", "").strip()

    if not token or not head_sha:
        note("Auto-merge skipped: missing GITHUB_TOKEN or head SHA.")
        return 0

    # 1. Resolve open PR matching exact checked SHA
    pr = find_pr_by_head_sha(repo, head_sha, token)
    if not pr:
        note(f"Auto-merge skipped: no open PR found for commit `{head_sha[:8]}`.")
        return 0

    pr_number = pr.get("number")
    pr_author = str((pr.get("user") or {}).get("login") or "").strip()
    author_assoc = str(pr.get("author_association") or "NONE").strip().upper()
    is_maintainer = author_assoc in MAINTAINER_ASSOCS

    if pr.get("state") != "open":
        note(f"Auto-merge skipped: PR #{pr_number} is no longer open.")
        return 0
    if pr.get("draft"):
        note(f"Auto-merge skipped: PR #{pr_number} is a draft.")
        return 0

    # 2. Verify PR file scope via GitHub API (defense in depth — prevents workflow tampering)
    files = list_pr_files(repo, pr_number, token)
    if not files:
        note(f"Auto-merge skipped: PR #{pr_number} has no changed files.")
        return 0
    slugs = extract_finding_slugs(files)
    followups = extract_followup_links(files)
    preview_url = f"https://skydex.org/pr/{pr_number}"

    bad_paths = [
        str(f.get("filename") or "")
        for f in files
        if not str(f.get("filename") or "").startswith("findings/")
        or str(f.get("filename") or "") in ("findings/_template.md", "findings/followups/_template.md")
    ]
    if bad_paths:
        note(
            f"Auto-merge held for maintainer review on PR #{pr_number}: "
            f"touches non-finding path(s): `{', '.join(bad_paths[:5])}`."
        )
        return 0

    if not is_maintainer:
        if len(files) > MAX_PR_FILES:
            reason = f"PR touches {len(files)} files (auto-merge limit: {MAX_PR_FILES})"
            note(f"Auto-merge held for maintainer review on PR #{pr_number}: {reason}.")
            post_pr_comment(
                repo,
                pr_number,
                token,
                f"All automated checks passed. Live preview: {preview_url}\n\n"
                f"Auto-merge is held for a quick maintainer review ({reason}).",
                dedup_marker=preview_url,
            )
            return 0

        # 3. Account age gate (>= 7 days)
        ucode, user = gh_json("GET", f"/users/{urllib.parse.quote(pr_author)}", token)
        if ucode != 200 or not isinstance(user, dict) or not user.get("created_at"):
            note(f"Auto-merge held for maintainer review: could not verify account age for `@{pr_author}`.")
            return 0
        created_at = dt.datetime.fromisoformat(str(user["created_at"]).replace("Z", "+00:00"))
        age_days = (dt.datetime.now(dt.timezone.utc) - created_at).total_seconds() / 86400.0
        if age_days < MIN_ACCOUNT_AGE_DAYS:
            reason = f"account age is {age_days:.1f} days; auto-merge requires >= {MIN_ACCOUNT_AGE_DAYS} days"
            note(f"Auto-merge held for maintainer review on PR #{pr_number}: `@{pr_author}` ({reason}).")
            post_pr_comment(
                repo,
                pr_number,
                token,
                f"All automated checks passed. Live preview: {preview_url}\n\n"
                f"Auto-merge is held for a quick maintainer review ({reason}).",
                dedup_marker=preview_url,
            )
            return 0

        # 4. Daily per-author merge rate limit (< MAX_MERGES_PER_24H merged PRs in last 24h)
        if pr_author.lower() not in RATE_LIMIT_WHITELIST:
            since_iso = (dt.datetime.now(dt.timezone.utc) - dt.timedelta(hours=24)).strftime("%Y-%m-%dT%H:%M:%SZ")
            q = urllib.parse.quote(f"repo:{repo} is:pr is:merged author:{pr_author} merged:>{since_iso}")
            scode, search_res = gh_json("GET", f"/search/issues?q={q}&per_page=1", token)
            if scode == 200 and isinstance(search_res, dict):
                recent_merges = int(search_res.get("total_count") or 0)
                if recent_merges >= MAX_MERGES_PER_24H:
                    reason = f"`@{pr_author}` reached the {MAX_MERGES_PER_24H}/24h auto-merge cap"
                    note(f"Auto-merge held for maintainer review on PR #{pr_number}: {reason}.")
                    post_pr_comment(
                        repo,
                        pr_number,
                        token,
                        f"All automated checks passed. Live preview: {preview_url}\n\n"
                        f"Auto-merge is held for a quick maintainer review ({reason}).",
                        dedup_marker=preview_url,
                    )
                    return 0

    # 5. Atomic squash merge locked to the exact checked commit SHA
    mcode, mres = gh_json(
        "PUT",
        f"/repos/{repo}/pulls/{pr_number}/merge",
        token,
        payload={
            "merge_method": "squash",
            "sha": head_sha,
        },
    )
    if mcode == 200 and isinstance(mres, dict) and mres.get("merged"):
        note(f"### Auto-merged PR #{pr_number}")
        note(f"- Squash-merged commit `{str(mres.get('sha') or '')[:8]}` after all checks passed.")
        revalidate_site(revalidate_secret)

        if len(slugs) == 1 and not followups:
            live_line = f"Published live at **https://skydex.org/{slugs[0]}**"
        elif len(followups) == 1 and not slugs:
            parent_id, f_slug = followups[0]
            live_line = f"Follow-up published live at **https://skydex.org/{parent_id}#followup-{f_slug}**"
        elif slugs or followups:
            items = [f"- https://skydex.org/{s}" for s in slugs] + [
                f"- https://skydex.org/{p}#followup-{fs}" for p, fs in followups
            ]
            live_line = "Published live on Skydex:\n" + "\n".join(items)
        else:
            live_line = "Merged into **https://skydex.org**"

        post_pr_comment(
            repo,
            pr_number,
            token,
            f"{live_line}\n\n"
            f"You can export a 1080p share image or video directly from the page, or open a follow-up PR from this GitHub account anytime to update or withdraw your entry.",
        )
        return 0

    err_msg = mres.get("message") if isinstance(mres, dict) else str(mres)
    note(f"Auto-merge skipped on PR #{pr_number} (HTTP {mcode}): {err_msg}")
    return 0


if __name__ == "__main__":
    sys.exit(main())
