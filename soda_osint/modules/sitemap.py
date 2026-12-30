from __future__ import annotations
import urllib.request
from urllib.parse import urlparse
import xml.etree.ElementTree as ET


def run(target: str) -> dict:
    url = target.strip()
    if '://' not in url: url = 'https://' + url
    p = urlparse(url)
    if p.scheme not in ('http', 'https') or not p.hostname:
        raise ValueError('Enter a valid website URL or hostname.')
    sitemap_url = f'{p.scheme}://{p.netloc}/sitemap.xml'
    req = urllib.request.Request(sitemap_url, headers={'User-Agent': 'SODA-OSINT/0.2'})
    try:
        with urllib.request.urlopen(req, timeout=8) as r:
            raw = r.read(1_000_000)
    except Exception as exc:
        raise ValueError(f'Could not retrieve sitemap.xml: {exc}') from exc
    try:
        root = ET.fromstring(raw)
    except ET.ParseError as exc:
        raise ValueError('The sitemap response was not valid XML.') from exc
    entries = []
    for node in root.iter():
        if node.tag.endswith('}loc') or node.tag == 'loc':
            if node.text: entries.append(node.text.strip())
    return {'module': 'sitemap', 'url': sitemap_url,
            'kind': 'sitemap-index' if root.tag.endswith('sitemapindex') else 'urlset',
            'locations': entries[:5000], 'count': len(entries)}
