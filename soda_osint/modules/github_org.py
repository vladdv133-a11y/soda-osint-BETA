from __future__ import annotations
import json
import urllib.request
import urllib.error

def run(target: str) -> dict:
    """Fetch public GitHub organization metadata and public repositories."""
    name = target.strip()
    if not name or "/" in name or " " in name:
        raise ValueError("Enter one GitHub organization name, e.g. microsoft.")
    headers = {"Accept": "application/vnd.github+json", "User-Agent": "SODA-OSINT/0.1"}
    def get(url):
        req = urllib.request.Request(url, headers=headers)
        with urllib.request.urlopen(req, timeout=12) as response:
            return json.loads(response.read().decode("utf-8"))
    org = get(f"https://api.github.com/orgs/{name}")
    repos = get(f"https://api.github.com/orgs/{name}/repos?per_page=100&type=public")
    return {
        "module": "github-org",
        "scope": "public organization metadata only",
        "organization": {k: org.get(k) for k in
                         ("login", "name", "description", "blog", "location",
                          "public_repos", "public_members_url", "html_url")},
        "repositories": [
            {k: repo.get(k) for k in ("name", "html_url", "description", "language",
                                      "stargazers_count", "forks_count", "archived")}
            for repo in repos
        ],
    }
