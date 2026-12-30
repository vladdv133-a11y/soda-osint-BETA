from __future__ import annotations
import urllib.request
from urllib.parse import urlparse


def run(target: str) -> dict:
    url = target.strip()
    if '://' not in url: url = 'https://' + url
    p = urlparse(url)
    if p.scheme not in ('http', 'https') or not p.hostname:
        raise ValueError('Enter a valid website URL or hostname.')
    candidates = [f'{p.scheme}://{p.netloc}/.well-known/security.txt',
                  f'{p.scheme}://{p.netloc}/security.txt']
    for candidate in candidates:
        req = urllib.request.Request(candidate, headers={'User-Agent': 'SODA-OSINT/0.2'})
        try:
            with urllib.request.urlopen(req, timeout=8) as r:
                body = r.read(128_000).decode('utf-8', errors='replace')
                return {'module': 'security-txt', 'url': candidate,
                        'status': r.status, 'content': body}
        except Exception:
            continue
    return {'module': 'security-txt', 'hostname': p.hostname,
            'found': False, 'checked': candidates}
