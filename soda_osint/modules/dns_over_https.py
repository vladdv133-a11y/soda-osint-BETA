from __future__ import annotations
import json
import urllib.parse
import urllib.request

TYPES = ('A', 'AAAA', 'MX', 'NS', 'TXT', 'CAA')


def run(target: str) -> dict:
    domain = target.strip().lower().rstrip('.')
    if not domain or '/' in domain or ' ' in domain:
        raise ValueError('Enter a hostname, not a URL or path.')
    results = {}
    for record_type in TYPES:
        query = urllib.parse.urlencode({'name': domain, 'type': record_type})
        req = urllib.request.Request('https://dns.google/resolve?' + query,
                                     headers={'Accept': 'application/dns-json',
                                              'User-Agent': 'SODA-OSINT/0.2'})
        try:
            with urllib.request.urlopen(req, timeout=8) as response:
                data = json.loads(response.read().decode('utf-8'))
            results[record_type] = [x.get('data') for x in data.get('Answer', [])]
        except Exception as exc:
            results[record_type] = {'error': str(exc)}
    return {'module': 'dns-over-https', 'hostname': domain,
            'resolver': 'Google Public DNS JSON API', 'records': results}
