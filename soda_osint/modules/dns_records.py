from __future__ import annotations
import socket
import ipaddress

def run(target: str) -> dict:
    host = target.strip().rstrip(".")
    if not host or "/" in host or " " in host:
        raise ValueError("Enter a hostname, not a URL or path.")
    try:
        infos = socket.getaddrinfo(host, None, type=socket.SOCK_STREAM)
    except socket.gaierror as exc:
        raise ValueError(f"DNS lookup failed: {exc}") from exc
    addresses = sorted({item[4][0] for item in infos})
    return {"module": "dns-records", "hostname": host,
            "addresses": [{"ip": ip, "version": ipaddress.ip_address(ip).version}
                          for ip in addresses]}
