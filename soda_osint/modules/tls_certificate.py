from __future__ import annotations
import socket
import ssl
from datetime import datetime, timezone


def run(target: str) -> dict:
    host = target.strip().lower().rstrip('.')
    if not host or '/' in host or ' ' in host or ':' in host:
        raise ValueError('Enter a hostname only, e.g. example.com.')
    context = ssl.create_default_context()
    try:
        with socket.create_connection((host, 443), timeout=8) as raw:
            with context.wrap_socket(raw, server_hostname=host) as conn:
                cert = conn.getpeercert()
                cipher = conn.cipher()
    except (OSError, ssl.SSLError) as exc:
        raise ValueError(f'TLS connection failed: {exc}') from exc
    def name(items):
        return ', '.join(f'{k}={v}' for group in items or [] for k, v in group)
    return {'module': 'tls-certificate', 'hostname': host,
            'subject': name(cert.get('subject')), 'issuer': name(cert.get('issuer')),
            'not_before': cert.get('notBefore'), 'not_after': cert.get('notAfter'),
            'subject_alt_names': [v for k, v in cert.get('subjectAltName', []) if k == 'DNS'],
            'cipher': cipher[0] if cipher else None, 'tls_version': conn.version()}
