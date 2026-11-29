# Site publishing workflow

Use the official website repository and an isolated checkout. Preserve article text, approved assets, URLs, and the existing Pages source. Keep audit data, notification ledgers, credentials, and local logs outside Git. The deployed IndexNow ownership file is a public protocol artifact.

For a new canonical page, set the canonical URL and approved analytics tag, then register the page in sitemap.xml. Record dates only at the precision supported by the evidence. Update lastmod and its evidence comment when a substantive page change has a verified date. Run `python tools/site_publish.py generate`, `python tools/site_publish.py check`, and `python -m unittest discover -s tools`. The generator maintains structured data, RSS, updates, the archive, and sitemap.txt together. Review the exact diff and run `git diff --check` before submitting the approved changes.

Wait for the publishing PR check before merging. After Pages succeeds, verify the deployed SHA, new or modified pages, RSS, and sitemap consistency. In that same publishing task, fetch the verified commit and finish the release with:

```
python tools/indexnow_dispatch.py --run-id <successful-pages-run> --sha <deployed-main-sha> --state-dir <private-portable-state>
```

Use the authoritative private folder containing the existing SQLite ledgers. Close all processes before transferring or backing up the active state; do not initialize a replacement or dispatch from independent copies. The command verifies the public ownership artifact from the deployed commit, and sends eligible IndexNow deltas only. Use `--dry-run` to verify a migration without sending. Keep WebSub in pilot mode until delivery is verified, and use URL Inspection only on request with read-only OAuth. Use no local schedules, services, or startup entries. Follow the site owner's existing approval and editorial policies.
