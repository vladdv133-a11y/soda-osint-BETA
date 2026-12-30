from __future__ import annotations
import urllib.request
from urllib.parse import urlparse


def run(target: str) -> dict:
    url = target.strip()
    if '://' not in url: url = 'https://' + url
    p = urlparse(url)
    if p.scheme not in ('http', 'https') or not p.hostname:
        raise ValueError('Enter a valid website URL or hostname.')
    robots_url = f'{p.scheme}://{p.netloc}/robots.txt'
    req = urllib.request.Request(robots_url, headers={'User-Agent': 'SODA-OSINT/0.2'})
    try:
        with urllib.request.urlopen(req, timeout=8) as r:
            body = r.read(256_000).decode('utf-8', errors='replace')
            status = r.status
    except Exception as exc:
        raise ValueError(f'Could not retrieve robots.txt: {exc}') from exc
    return {'module': 'robots-txt', 'url': robots_url, 'status': status,
            'content': body, 'note': 'Public website policy file; not an access-control mechanism.'}
