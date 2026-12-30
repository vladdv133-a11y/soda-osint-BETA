from __future__ import annotations
import json
import urllib.request
import urllib.error


def run(target: str) -> dict:
    domain = target.strip().lower().rstrip('.')
    if not domain or '/' in domain or ' ' in domain or '.' not in domain:
        raise ValueError('Enter a registered domain name, e.g. example.com.')
    req = urllib.request.Request(
        f'https://rdap.org/domain/{domain}',
        headers={'Accept': 'application/rdap+json', 'User-Agent': 'SODA-OSINT/0.2'},
    )
    try:
        with urllib.request.urlopen(req, timeout=12) as response:
            data = json.loads(response.read().decode('utf-8'))
    except urllib.error.HTTPError as exc:
        raise ValueError(f'RDAP lookup failed with HTTP {exc.code}.') from exc
    events = [{'action': e.get('eventAction'), 'date': e.get('eventDate')}
              for e in data.get('events', [])]
    nameservers = [x.get('ldhName') for x in data.get('nameservers', []) if x.get('ldhName')]
    return {'module': 'domain-rdap', 'domain': domain, 'scope': 'public domain registration data',
            'handle': data.get('handle'), 'status': data.get('status', []),
            'nameservers': nameservers, 'events': events,
            'entities': [{'roles': e.get('roles', []), 'vcard': e.get('vcardArray')}
                         for e in data.get('entities', [])]}
