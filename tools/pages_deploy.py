"""Read the official deployment and verify a response against its Git blob."""

import json
import os
import re
import subprocess

from audit_io import request
from site_publish import ROOT, SITE

REPOSITORY = "postagbstarjp/postagbstarjp.github.io"
REPO_API = "https://api.github.com/repos/" + REPOSITORY
HEADERS = {"Accept": "application/vnd.github+json", "User-Agent": "postagbstarjp-site-audit"}
PAGES_WORKFLOW = "dynamic/pages/pages-build-deployment"
XML_MIME = {"application/xml", "text/xml"}


def github_json(path):
    headers = dict(HEADERS)
    token = os.environ.get("GH_TOKEN") or os.environ.get("GITHUB_TOKEN")
    if token:
        headers["Authorization"] = "Bearer " + token
    status, _, body = request(REPO_API + path, headers=headers)
    if status != 200:
        raise ValueError(f"GitHub API HTTP {status}")
    return json.loads(body)


def verify_run(run, current_main, sha):
    if (
        run.get("head_branch") != "main" or run.get("head_sha") != sha or current_main != sha
        or run.get("status") != "completed" or run.get("conclusion") != "success"
        or run.get("event") != "dynamic" or run.get("path") != PAGES_WORKFLOW
        or (run.get("repository") or {}).get("full_name") != REPOSITORY
    ):
        raise ValueError("Expected a successful standard Pages run for the official current main")


def verify_deployment(run_id, sha):
    if not re.fullmatch(r"[0-9]+", str(run_id)) or not re.fullmatch(r"[a-f0-9]{40}", sha):
        raise ValueError("Expected a numeric Pages run ID and a full SHA")
    run = github_json(f"/actions/runs/{run_id}")
    ref = github_json("/git/ref/heads/main")
    verify_run(run, (ref.get("object") or {}).get("sha"), sha)


def git_blob(sha, path):
    return subprocess.check_output(
        ["git", "-C", str(ROOT), "show", sha + ":" + path], stderr=subprocess.DEVNULL
    )


def site_get(path):
    return request(SITE + path, headers={"Cache-Control": "no-cache"})


def verify_bytes(status, headers, body, expected, allowed_mime):
    if status != 200 or headers.get_content_type() not in allowed_mime:
        raise ValueError("Expected HTTP 200 and the expected MIME type")
    if body != expected:
        raise ValueError("Published bytes differ from the deployed Git blob")
