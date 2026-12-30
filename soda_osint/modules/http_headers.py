from __future__ import annotations
import urllib.request
import urllib.error
from urllib.parse import urlparse

def run(target: str) -> dict:
    url = target.strip()
    if "://" not in url:
        url = "https://" + url
    parsed = urlparse(url)
    if parsed.scheme not in ("https", "http") or not parsed.hostname:
        raise ValueError("Enter a valid http(s) URL or hostname.")
    req = urllib.request.Request(url, method="HEAD",
                                 headers={"User-Agent": "SODA-OSINT/0.1"})
    try:
        with urllib.request.urlopen(req, timeout=10) as response:
            return {"module": "http-headers", "url": url,
                    "status": response.status, "headers": dict(response.headers.items())}
    except urllib.error.HTTPError as exc:
        return {"module": "http-headers", "url": url,
                "status": exc.code, "headers": dict(exc.headers.items())}
