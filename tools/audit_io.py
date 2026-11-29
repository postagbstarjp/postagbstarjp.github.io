"""Utilities for explicitly private local audit and deployment records."""

from pathlib import Path
from urllib.error import HTTPError
from urllib.request import HTTPRedirectHandler, build_opener


class NoRedirect(HTTPRedirectHandler):
    def redirect_request(self, req, fp, code, msg, headers, newurl):
        return None


def request(url, data=None, headers=None):
    from urllib.request import Request

    req = Request(url, data=data, headers=headers or {})
    try:
        with build_opener(NoRedirect()).open(req, timeout=20) as response:
            return response.status, response.headers, response.read(16_000_001)
    except HTTPError as exc:
        with exc:
            return exc.code, exc.headers, exc.read(65536)


def private_path(value):
    path = Path(value).resolve()
    for parent in (path, *path.parents):
        if (parent / ".git").exists() or (
            (parent / "HEAD").is_file() and (parent / "objects").is_dir()
        ):
            raise ValueError("Private data must be outside Git working trees and repositories")
    return path
