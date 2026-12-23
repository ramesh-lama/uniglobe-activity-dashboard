#!/usr/bin/env python3
"""Fetch commit and push activity for every repo in repo.md where ramesh-lama is a collaborator.

Uses the authenticated `gh` CLI. Writes github_activity.json next to this script.
Run:  python3 fetch_github_activity.py
"""
import json
import re
import subprocess
import sys
from datetime import datetime, timezone
from pathlib import Path

HERE = Path(__file__).resolve().parent
COLLABORATOR = "ramesh-lama"


def gh(path, paginate=True):
    cmd = ["gh", "api", "-H", "Accept: application/vnd.github+json", path]
    if paginate:
        cmd.insert(2, "--paginate")
        cmd.insert(3, "--slurp")
    res = subprocess.run(cmd, capture_output=True, text=True)
    if res.returncode != 0:
        return None, res.stderr.strip() or res.stdout.strip()
    data = json.loads(res.stdout or "null")
    if paginate and isinstance(data, list):
        flat = []
        for page in data:
            flat.extend(page if isinstance(page, list) else [page])
        data = flat
    return data, None


def is_collaborator(repo):
    res = subprocess.run(["gh", "api", "-i", f"repos/{repo}/collaborators/{COLLABORATOR}"],
                         capture_output=True, text=True)
    return " 204" in res.stdout.splitlines()[0] if res.stdout else False


# Report files whose changes make an assessment out of date: Markdown and notebooks,
# except chatbot material and the module guides uploaded by the instructor.
REPORT_FILE = re.compile(r"\.(md|ipynb)$", re.I)
NOT_REPORT = re.compile(r"(^|/)([^/]*chatbot[^/]*|knowledge)/|^Instruct\w*/Module\d[\d.]*\.md$", re.I)


def report_changes(repo, baseline):
    """Report files changed on the default branch since the assessed commit."""
    out = {"assessed": baseline["assessed"], "files": [], "checked": False}
    cmp, err = gh(f"repos/{repo}/compare/{baseline['sha']}...HEAD", paginate=False)
    if err or not cmp:
        print(f"  could not compare with assessed commit: {err}", file=sys.stderr)
        return out
    out["checked"] = True
    out["files"] = [{"file": f["filename"], "status": f["status"]} for f in cmp.get("files", [])
                    if REPORT_FILE.search(f["filename"]) and not NOT_REPORT.search(f["filename"])]
    return out


def main():
    repos = [l.strip().replace("https://github.com/", "").rstrip("/")
             for l in (HERE / "repo.md").read_text().splitlines() if l.strip()]
    out = {"generated_at": datetime.now(timezone.utc).isoformat(timespec="seconds"),
           "collaborator": COLLABORATOR, "repos": [], "commits": [], "pushes": []}

    baseline_file = HERE / "report_baselines.json"
    baselines = json.loads(baseline_file.read_text()) if baseline_file.exists() else {}
    changes = {}

    for repo in repos:
        print(f"→ {repo}", file=sys.stderr)
        if not is_collaborator(repo):
            print(f"  skipped: {COLLABORATOR} is not a collaborator", file=sys.stderr)
            continue
        meta, _ = gh(f"repos/{repo}", paginate=False)
        collabs, _ = gh(f"repos/{repo}/collaborators?per_page=100")
        branches, _ = gh(f"repos/{repo}/branches?per_page=100")
        branches = [b["name"] for b in (branches or [])]
        if repo in baselines:
            changes[repo] = report_changes(repo, baselines[repo])
        out["repos"].append({
            "repo": repo,
            "private": bool(meta and meta.get("private")),
            "default_branch": meta.get("default_branch") if meta else None,
            "branches": branches,
            "collaborators": [c["login"] for c in (collabs or [])],
        })

        for br in branches:
            commits, err = gh(f"repos/{repo}/commits?sha={br}&per_page=100")
            for c in commits or []:
                out["commits"].append({
                    "repo": repo, "branch": br, "sha": c["sha"][:7],
                    "author": (c.get("author") or {}).get("login") or c["commit"]["author"]["name"],
                    "author_name": c["commit"]["author"]["name"],
                    "message": c["commit"]["message"].split("\n")[0][:200],
                    "date": c["commit"]["author"]["date"],
                })

        # Push activity (refs updated via push, incl. force pushes)
        acts, err = gh(f"repos/{repo}/activity?per_page=100")
        for a in acts or []:
            if a.get("activity_type") not in ("push", "force_push", "branch_creation"):
                continue
            out["pushes"].append({
                "repo": repo,
                "branch": a["ref"].replace("refs/heads/", ""),
                "actor": (a.get("actor") or {}).get("login"),
                "type": a["activity_type"],
                "date": a["timestamp"],
                "after": (a.get("after") or "")[:7],
            })

    (HERE / "github_activity.json").write_text(json.dumps(out, indent=1))

    # Flat row files for the dashboard (one dataset each)
    d = HERE / "data"
    d.mkdir(exist_ok=True)
    for c in out["commits"]:
        c["key"] = f"{c['repo']}@{c['branch']}@{c['sha']}"
    for i, p in enumerate(out["pushes"]):
        p["key"] = f"{p['repo']}@{p['branch']}@{p['date']}@{i}"
    repos = [{"repo": r["repo"], "private": r["private"], "default_branch": r["default_branch"],
              "branches": len(r["branches"]), "collaborators": len(r["collaborators"])}
             for r in out["repos"]]
    collabs = [{"repo": r["repo"], "collaborator": c} for r in out["repos"] for c in r["collaborators"]]
    # data.js lets dashboard.html load the data even when opened as a file (no server)
    (d / "data.js").write_text("window.GH_DATA = " + json.dumps(
        {"generated_at": out["generated_at"], "commits": out["commits"], "pushes": out["pushes"],
         "repos": repos, "collaborators": collabs, "report_changes": changes}) + ";\n")
    for name, rows in [("commits", out["commits"]), ("pushes", out["pushes"]),
                       ("repos", repos), ("collaborators", collabs)]:
        (d / f"{name}.json").write_text(json.dumps(
            {"rows": rows, "meta": [{"label": "Fetched", "value": out["generated_at"]},
                                    {"label": "Script", "value": "fetch_github_activity.py (gh api)"}]},
            indent=1))
    print(f"repos={len(out['repos'])} commits={len(out['commits'])} pushes={len(out['pushes'])}",
          file=sys.stderr)


if __name__ == "__main__":
    main()
