from __future__ import annotations
import json, re, socket, ssl, urllib.parse, urllib.request, urllib.error, ipaddress
from datetime import datetime, timezone
from html.parser import HTMLParser
from ..native import analyze_text

UA = "SODA-OSINT/0.3 (public-source metadata)"
def _json(url, accept="application/json"):
    req=urllib.request.Request(url, headers={"User-Agent":UA,"Accept":accept})
    with urllib.request.urlopen(req, timeout=12) as r: return json.loads(r.read(1_500_000).decode("utf-8", "replace"))
def _text(url, limit=300000):
    req=urllib.request.Request(url, headers={"User-Agent":UA})
    with urllib.request.urlopen(req, timeout=10) as r: return r.status, dict(r.headers.items()), r.read(limit).decode("utf-8", "replace"), r.geturl()
def _host(target):
    h=target.strip().lower().rstrip(".")
    if not h or "/" in h or " " in h or ":" in h: raise ValueError("Enter a hostname only.")
    return h
def _url(target):
    u=target.strip(); u=u if "://" in u else "https://"+u
    p=urllib.parse.urlparse(u)
    if p.scheme not in ("http","https") or not p.hostname: raise ValueError("Enter a valid public http(s) website.")
    return u,p
def _github(target, route, kind):
    t=target.strip().strip("/")
    if kind=="org":
        if not re.fullmatch(r"[A-Za-z0-9-]{1,39}",t): raise ValueError("Enter one public GitHub organization name.")
        path=route.format(target=urllib.parse.quote(t,safe=""))
    else:
        bits=t.split("@")
        repo=bits[0]
        if not re.fullmatch(r"[A-Za-z0-9-]{1,39}/[A-Za-z0-9_.-]{1,100}",repo): raise ValueError("Enter owner/repository. For compare use owner/repo@base@head.")
        if "{base}" in route:
            if len(bits)!=3: raise ValueError("Compare target format: owner/repo@base@head")
            path=route.format(target=repo,base=urllib.parse.quote(bits[1],safe=""),head=urllib.parse.quote(bits[2],safe=""))
        else: path=route.format(target=repo)
    req=urllib.request.Request("https://api.github.com/"+path,headers={"Accept":"application/vnd.github+json","User-Agent":UA,"X-GitHub-Api-Version":"2022-11-28"})
    try:
        with urllib.request.urlopen(req,timeout=15) as r: data=json.loads(r.read(2_000_000).decode("utf-8","replace")); status=r.status
    except urllib.error.HTTPError as e:
        raise ValueError(f"GitHub API returned HTTP {e.code}; check the public target and API rate limit.") from e
    # Recursively omit individual-account and contact fields from public project data.
    private_keys={"email","author","committer","owner","creator","assignee","assignees","requested_reviewers","user","actor","login"}
    def scrub(value):
        if isinstance(value,dict): return {k:scrub(v) for k,v in value.items() if k not in private_keys}
        if isinstance(value,list): return [scrub(v) for v in value]
        return value
    data=scrub(data)
    return {"source":"GitHub REST API","public_data_only":True,"status":status,"result":data}
class _Meta(HTMLParser):
    def __init__(self): super().__init__(); self.title=False; self.title_text=""; self.meta=[]; self.links=[]; self.lang=None
    def handle_starttag(self,tag,attrs):
        a=dict(attrs)
        if tag=="html": self.lang=a.get("lang")
        if tag=="title": self.title=True
        if tag=="meta": self.meta.append(a)
        if tag=="link": self.links.append(a)
    def handle_endtag(self,tag):
        if tag=="title": self.title=False
    def handle_data(self,data):
        if self.title: self.title_text+=data
def _web(target, mode):
    url,p=_url(target); status,headers,body,final=_text(url); H={k.lower():v for k,v in headers.items()}
    parser=_Meta(); parser.feed(body[:300000])
    metas={str(x.get("name",x.get("property",""))).lower():x.get("content","") for x in parser.meta}
    if mode=="title": value=parser.title_text.strip()
    elif mode=="description": value=metas.get("description","")
    elif mode=="canonical": value=next((x.get("href") for x in parser.links if x.get("rel"," ").lower()=="canonical"),None)
    elif mode=="language": value=parser.lang
    elif mode=="links": value=[urllib.parse.urljoin(final,x.get("href")) for x in parser.links if x.get("href","").startswith(("/","https://","http://"))][:100]
    elif mode=="redirects": value=final
    elif mode=="status": value={"status":status,"content_type":H.get("content-type")}
    elif mode=="compression": value={"content_encoding":H.get("content-encoding"),"accept_ranges":H.get("accept-ranges")}
    elif mode=="cache": value={k:v for k,v in H.items() if "cache" in k or k in ("etag","last-modified","expires")}
    elif mode=="cors": value={k:v for k,v in H.items() if k.startswith("access-control-")}
    elif mode in ("hsts","csp","referrer","permissions","frame","nosniff"):
        key={"hsts":"strict-transport-security","csp":"content-security-policy","referrer":"referrer-policy","permissions":"permissions-policy","frame":"x-frame-options","nosniff":"x-content-type-options"}[mode]; value=H.get(key)
    elif mode=="cookies":
        vals=[]
        for k,v in headers.items():
            if k.lower()=="set-cookie": vals.append({"secure":"secure" in v.lower(),"httponly":"httponly" in v.lower(),"samesite":re.search(r"(?i)samesite=([^;]+)",v).group(1) if re.search(r"(?i)samesite=([^;]+)",v) else None})
        value=vals
    elif mode=="change-password": value={"url":p.scheme+"://"+p.netloc+"/.well-known/change-password","available":_probe(p.scheme+"://"+p.netloc+"/.well-known/change-password")}
    elif mode in ("host-meta","webfinger","dnt","mta-sts","assetlinks","apple-association","openid","manifest","favicon","feeds","opengraph","twitter","security-contact"):
        candidates={"host-meta":["/.well-known/host-meta"],"webfinger":["/.well-known/webfinger"],"dnt":["/.well-known/dnt-policy.txt"],"mta-sts":["/.well-known/mta-sts.txt"],"assetlinks":["/.well-known/assetlinks.json"],"apple-association":["/.well-known/apple-app-site-association","/apple-app-site-association"],"openid":["/.well-known/openid-configuration"],"manifest":["/manifest.json","/site.webmanifest"],"favicon":["/favicon.ico"],"feeds":["/feed","/feed.xml","/rss.xml","/atom.xml"],"opengraph":[],"twitter":[],"security-contact":[]}[mode]
        if mode in ("opengraph","twitter"): value={k:v for k,v in metas.items() if (k.startswith("og:") if mode=="opengraph" else k.startswith("twitter:"))}
        elif mode=="security-contact": value=next((x.get("href") for x in parser.links if "security" in x.get("href","").lower()),None)
        else: value=[{"url":p.scheme+"://"+p.netloc+x,"available":_probe(p.scheme+"://"+p.netloc+x)} for x in candidates]
    else: value=None
    return {"module":"web-"+mode,"url":final,"http_status":status,"result":value,"processing":analyze_text(body).__dict__}
def _probe(url):
    try:
        req=urllib.request.Request(url,method="HEAD",headers={"User-Agent":UA})
        with urllib.request.urlopen(req,timeout=5) as r: return r.status
    except urllib.error.HTTPError as e: return e.code
    except Exception: return None
def _dns(target, typ):
    h=_host(target); q=urllib.parse.urlencode({"name":h,"type":typ}); data=_json("https://dns.google/resolve?"+q,"application/dns-json")
    return {"module":"dns-"+typ.lower(),"hostname":h,"type":typ,"answers":[x.get("data") for x in data.get("Answer",[])],"status":data.get("Status")}
def _ip(target, mode):
    value=target.strip()
    try: ip=str(ipaddress.ip_address(value))
    except ValueError: raise ValueError("Enter a public IP address.")
    if ipaddress.ip_address(ip).is_private or ipaddress.ip_address(ip).is_loopback or ipaddress.ip_address(ip).is_link_local: raise ValueError("Private and local IP addresses are not queried.")
    if mode=="ptr":
        try: names=socket.gethostbyaddr(ip)[0:3]
        except OSError: names=[]
        result={"reverse_dns":names}
    else:
        data=_json("https://ipwho.is/"+urllib.parse.quote(ip))
        if mode=="ip-coarse": result={k:data.get(k) for k in ("success","country","region","city","latitude","longitude","connection")}
        elif mode=="asn": result=data.get("connection",{})
        elif mode=="country": result=data.get("country_code")
        elif mode=="timezone": result=data.get("timezone")
        elif mode=="prefix": result={"connection":data.get("connection"),"ip":ip}
        else: result=data
    return {"module":"ip-"+mode,"ip":ip,"result":result}
def _tls(target, mode):
    h=_host(target); ctx=ssl.create_default_context()
    with socket.create_connection((h,443),timeout=8) as raw:
        with ctx.wrap_socket(raw,server_hostname=h) as s:
            c=s.getpeercert(); cipher=s.cipher(); not_after=c.get("notAfter")
            if mode=="tls-protocol": result=s.version()
            elif mode=="tls-cipher": result=cipher
            elif mode=="tls-san": result=[v for k,v in c.get("subjectAltName",[]) if k=="DNS"]
            elif mode=="tls-issuer": result=c.get("issuer")
            elif mode=="tls-validity": result={"not_before":c.get("notBefore"),"not_after":not_after}
            elif mode=="tls-subject": result=c.get("subject")
            else:
                from email.utils import parsedate_to_datetime
                dt=ssl.cert_time_to_seconds(not_after); result=round((dt-datetime.now(timezone.utc).timestamp())/86400,1)
    return {"module":mode,"hostname":h,"result":result}
def _cloud(target, mode):
    if mode=="cloudflare-trace":
        _,_,body,_=_text("https://"+_host(target)+"/cdn-cgi/trace",50000); return {"module":mode,"hostname":_host(target),"result":dict(x.split("=",1) for x in body.splitlines() if "=" in x and x.split("=",1)[0] in ("colo","http","loc","tls","warp","gateway"))}
    h=_host(target)
    if mode=="dmarc": name="_dmarc."+h; typ="TXT"
    elif mode=="spf": name=h; typ="TXT"
    elif mode=="bimi": name="default._bimi."+h; typ="TXT"
    else: name=h; typ="TXT"
    data=_json("https://dns.google/resolve?"+urllib.parse.urlencode({"name":name,"type":typ}),"application/dns-json")
    answers=[x.get("data") for x in data.get("Answer",[])]; filtered=[x for x in answers if ("v=DMARC1" in x if mode=="dmarc" else "v=spf1" in x.lower() if mode=="spf" else "v=bimi1" in x.lower() if mode=="bimi" else True)]
    return {"module":mode,"hostname":name,"records":filtered}
def _document(target, mode):
    if mode=="robots-policy":
        from .robots_txt import run
        data=run(target); lines=[x.strip() for x in data.get("content","").splitlines() if x.strip() and not x.lstrip().startswith("#")]; return {"module":mode,"url":data.get("url"),"directives":lines[:500]}
    if mode=="security-policy":
        from .security_txt import run
        data=run(target); fields={}
        for line in data.get("content","").splitlines():
            if ":" in line and not line.lstrip().startswith("#"):
                k,v=line.split(":",1); fields.setdefault(k.strip(),[]).append(v.strip())
        return {"module":mode,"found":data.get("found",True),"fields":fields}
    from .sitemap import run
    data=run(target); return {"module":mode,"url":data.get("url"),"count":data.get("count"),"locations":data.get("locations",[])[:500]}

GITHUB_TOOLS = {
    'github-org-repositories': ('orgs/{target}/repos?per_page=100&type=public', 'org'),
    'github-org-events': ('orgs/{target}/events?per_page=100', 'org'),
    'github-org-public-members-count': ('orgs/{target}', 'org'),
    'github-org-webhooks-count': ('orgs/{target}', 'org'),
    'github-org-projects': ('orgs/{target}/projects?per_page=100', 'org'),
    'github-repo-metadata': ('repos/{target}', 'repo'),
    'github-repo-languages': ('repos/{target}/languages', 'repo'),
    'github-repo-topics': ('repos/{target}/topics', 'repo'),
    'github-repo-readme': ('repos/{target}/readme', 'repo'),
    'github-repo-license': ('repos/{target}/license', 'repo'),
    'github-repo-releases': ('repos/{target}/releases?per_page=100', 'repo'),
    'github-repo-tags': ('repos/{target}/tags?per_page=100', 'repo'),
    'github-repo-branches': ('repos/{target}/branches?per_page=100', 'repo'),
    'github-repo-milestones': ('repos/{target}/milestones?state=all&per_page=100', 'repo'),
    'github-repo-issues-summary': ('repos/{target}/issues?state=all&per_page=100', 'repo'),
    'github-repo-pulls-summary': ('repos/{target}/pulls?state=all&per_page=100', 'repo'),
    'github-repo-discussions': ('repos/{target}/discussions?per_page=100', 'repo'),
    'github-repo-actions-workflows': ('repos/{target}/actions/workflows', 'repo'),
    'github-repo-deployments': ('repos/{target}/deployments?per_page=100', 'repo'),
    'github-repo-environments': ('repos/{target}/environments', 'repo'),
    'github-repo-pages': ('repos/{target}/pages', 'repo'),
    'github-repo-contents-root': ('repos/{target}/contents', 'repo'),
    'github-repo-contents-github': ('repos/{target}/contents/.github', 'repo'),
    'github-repo-community-profile': ('repos/{target}/community/profile', 'repo'),
    'github-repo-stats-commit-activity': ('repos/{target}/stats/commit_activity', 'repo'),
    'github-repo-stats-code-frequency': ('repos/{target}/stats/code_frequency', 'repo'),
    'github-repo-stats-participation': ('repos/{target}/stats/participation', 'repo'),
    'github-repo-stats-punch-card': ('repos/{target}/stats/punch_card', 'repo'),
    'github-repo-compare': ('repos/{target}/compare/{base}...{head}', 'repo'),
    'github-repo-archive-status': ('repos/{target}', 'repo'),
    'github-repo-forks': ('repos/{target}/forks?per_page=100&sort=newest', 'repo'),
    'github-repo-contents-license': ('repos/{target}/contents/LICENSE', 'repo'),
}
OTHER_TOOLS = {
    'dns-mx': ('MX', 'domains'),
    'dns-ns': ('NS', 'domains'),
    'dns-txt': ('TXT', 'domains'),
    'dns-caa': ('CAA', 'domains'),
    'dns-cname': ('CNAME', 'domains'),
    'dns-soa': ('SOA', 'domains'),
    'web-homepage-title': ('title', 'web'),
    'web-meta-description': ('description', 'web'),
    'web-canonical-url': ('canonical', 'web'),
    'web-language': ('language', 'web'),
    'web-link-summary': ('links', 'web'),
    'web-redirect-chain': ('redirects', 'web'),
    'web-status': ('status', 'web'),
    'web-compression': ('compression', 'web'),
    'web-cache-headers': ('cache', 'web'),
    'web-cors-headers': ('cors', 'web'),
    'web-hsts': ('hsts', 'web'),
    'web-csp': ('csp', 'web'),
    'web-referrer-policy': ('referrer', 'web'),
    'web-permissions-policy': ('permissions', 'web'),
    'web-x-frame-options': ('frame', 'web'),
    'web-x-content-type-options': ('nosniff', 'web'),
    'web-cookie-flags': ('cookies', 'web'),
    'web-well-known-change-password': ('change-password', 'web'),
    'web-well-known-host-meta': ('host-meta', 'web'),
    'web-well-known-webfinger': ('webfinger', 'web'),
    'web-feed-discovery': ('feeds', 'web'),
    'web-manifest': ('manifest', 'web'),
    'web-favicon': ('favicon', 'web'),
    'web-opengraph': ('opengraph', 'web'),
    'web-twitter-cards': ('twitter', 'web'),
    'web-sitemap-index': ('sitemap-index', 'web'),
    'ip-rdap': ('ip-rdap', 'network'),
    'ip-geolocation-coarse': ('ip-coarse', 'network'),
    'ip-asn': ('asn', 'network'),
    'ip-reverse-dns': ('ptr', 'network'),
    'ip-prefix-info': ('prefix', 'network'),
    'ip-country-code': ('country', 'network'),
    'ip-timezone': ('timezone', 'network'),
    'tls-protocol-info': ('tls-protocol', 'certificates'),
    'tls-cipher-info': ('tls-cipher', 'certificates'),
    'tls-san-list': ('tls-san', 'certificates'),
    'tls-issuer': ('tls-issuer', 'certificates'),
    'tls-validity': ('tls-validity', 'certificates'),
    'tls-subject': ('tls-subject', 'certificates'),
    'tls-expiry-days': ('tls-expiry', 'certificates'),
    'cloudflare-trace': ('cloudflare-trace', 'cloud'),
    'security-contact': ('security-contact', 'cloud'),
    'well-known-openid-config': ('openid', 'cloud'),
    'well-known-assetlinks': ('assetlinks', 'cloud'),
    'well-known-apple-app-site-association': ('apple-association', 'cloud'),
    'well-known-dnt': ('dnt', 'cloud'),
    'well-known-mta-sts': ('mta-sts', 'cloud'),
    'well-known-dmarc': ('dmarc', 'cloud'),
    'well-known-spf': ('spf', 'cloud'),
    'well-known-bimi': ('bimi', 'cloud'),
    'document-robots-policy': ('robots-policy', 'documents'),
    'document-security-policy': ('security-policy', 'documents'),
    'document-sitemap-locations': ('sitemap-locations', 'documents'),
}


# v1.2 additions: 50 read-only public metadata adapters.
GITHUB_TOOLS.update({
    'github-repo-readme-metadata': ('repos/{target}/readme', 'repo'),
    'github-repo-license-metadata': ('repos/{target}/license', 'repo'),
    'github-repo-languages-summary': ('repos/{target}/languages', 'repo'),
    'github-repo-topics-summary': ('repos/{target}/topics', 'repo'),
    'github-repo-tags-summary': ('repos/{target}/tags?per_page=100', 'repo'),
    'github-repo-branches-summary': ('repos/{target}/branches?per_page=100', 'repo'),
    'github-repo-releases-summary': ('repos/{target}/releases?per_page=100', 'repo'),
    'github-repo-contents-root-summary': ('repos/{target}/contents', 'repo'),
    'github-repo-community-profile-summary': ('repos/{target}/community/profile', 'repo'),
    'github-repo-workflows-summary': ('repos/{target}/actions/workflows', 'repo'),
})
OTHER_TOOLS.update({
    'dns-a-records': ('A', 'domains'), 'dns-aaaa-records': ('AAAA', 'domains'),
    'dns-mx-records': ('MX', 'domains'), 'dns-ns-records': ('NS', 'domains'),
    'dns-txt-records': ('TXT', 'domains'), 'dns-caa-records': ('CAA', 'domains'),
    'dns-cname-records': ('CNAME', 'domains'), 'dns-soa-records': ('SOA', 'domains'),
    'dns-srv-records': ('SRV', 'domains'), 'dns-ptr-records': ('PTR', 'domains'),
    'web-page-title-metadata': ('title', 'web'), 'web-description-metadata': ('description', 'web'),
    'web-canonical-metadata': ('canonical', 'web'), 'web-html-language-metadata': ('language', 'web'),
    'web-redirect-destination': ('redirects', 'web'), 'web-http-status-metadata': ('status', 'web'),
    'web-cache-policy-metadata': ('cache', 'web'), 'web-cors-policy-metadata': ('cors', 'web'),
    'tls-negotiated-protocol': ('tls-protocol', 'certificates'),
    'tls-negotiated-cipher': ('tls-cipher', 'certificates'),
    'tls-certificate-san': ('tls-san', 'certificates'),
    'tls-certificate-issuer': ('tls-issuer', 'certificates'),
    'tls-certificate-validity': ('tls-validity', 'certificates'),
    'tls-certificate-subject': ('tls-subject', 'certificates'),
    'tls-certificate-days-remaining': ('tls-expiry', 'certificates'),
    'network-public-ip-asn': ('asn', 'network'), 'network-public-ip-reverse-dns': ('ptr', 'network'),
    'network-public-ip-country-code': ('country', 'network'), 'network-public-ip-timezone': ('timezone', 'network'),
    'network-public-ip-prefix-metadata': ('prefix', 'network'),
    'cloud-domain-dmarc-record': ('dmarc', 'cloud'), 'cloud-domain-spf-record': ('spf', 'cloud'),
    'cloud-domain-bimi-record': ('bimi', 'cloud'), 'cloud-well-known-openid-metadata': ('openid', 'cloud'),
    'cloud-well-known-mta-sts-metadata': ('mta-sts', 'cloud'),
    'document-robots-directives': ('robots-policy', 'documents'),
    'document-security-txt-fields': ('security-policy', 'documents'),
    'document-sitemap-url-list': ('sitemap-locations', 'documents'),
    'document-public-sitemap-index': ('sitemap-locations', 'documents'),
    'document-public-robots-metadata': ('robots-policy', 'documents'),
})

def run_tool(tool_id: str, target: str):
    if tool_id in GITHUB_TOOLS:
        route,kind=GITHUB_TOOLS[tool_id]; return {"module":tool_id, **_github(target,route,kind)}
    mode,cat=OTHER_TOOLS[tool_id]
    if cat=="domains": return _dns(target,mode)
    if cat=="web": return _web(target,mode)
    if cat=="network": return _ip(target,mode)
    if cat=="certificates": return _tls(target,mode)
    if cat=="cloud": return _cloud(target,mode)
    return _document(target,mode)


# Bulk roadmap adapters: all adapters are read-only and use public metadata only.
# Multiple roadmap IDs may share one upstream endpoint; the returned `adapter_basis`
# makes that explicit instead of pretending each ID is a separate data source.
def run_planned_tool(tool_id: str, category: str, target: str):
    slug = tool_id.lower()
    if category == "github":
        is_org = slug.startswith("org-") or "organization" in slug or "org-" in slug
        if is_org:
            route, kind = "orgs/{target}", "org"
        else:
            route, kind = "repos/{target}", "repo"
        # Select a public collection endpoint when the ID clearly describes one.
        if is_org and any(k in slug for k in ("repositories", "repo-list", "repo-inventory")):
            route = "orgs/{target}/repos?per_page=100&type=public"
        elif is_org and "event" in slug:
            route = "orgs/{target}/events?per_page=100"
        elif not is_org and "language" in slug:
            route = "repos/{target}/languages"
        elif not is_org and "topic" in slug:
            route = "repos/{target}/topics"
        elif not is_org and "readme" in slug:
            route = "repos/{target}/readme"
        elif not is_org and "license" in slug:
            route = "repos/{target}/license"
        elif not is_org and "release" in slug:
            route = "repos/{target}/releases?per_page=100"
        elif not is_org and "tag" in slug:
            route = "repos/{target}/tags?per_page=100"
        elif not is_org and "branch" in slug:
            route = "repos/{target}/branches?per_page=100"
        elif not is_org and ("workflow" in slug or "action" in slug):
            route = "repos/{target}/actions/workflows"
        elif not is_org and "contents" in slug:
            route = "repos/{target}/contents"
        elif not is_org and "community" in slug:
            route = "repos/{target}/community/profile"
        data = _github(target, route, kind)
        return {"module": tool_id, "adapter_basis": route.split("?")[0], **data}

    if category == "domains":
        choices = ("AAAA", "CNAME", "CAA", "SOA", "SRV", "PTR", "MX", "NS", "TXT", "A")
        typ = next((x for x in choices if re.search(rf"(?:^|[-_]){x.lower()}(?:[-_]|$)", slug)), "A")
        return {"module": tool_id, "adapter_basis": "Google DNS-over-HTTPS", **_dns(target, typ)}

    if category == "web":
        mode = "title"
        for token, candidate in (("description", "description"), ("canonical", "canonical"),
                                 ("language", "language"), ("redirect", "redirects"),
                                 ("status", "status"), ("cache", "cache"), ("cors", "cors"),
                                 ("hsts", "hsts"), ("csp", "csp"), ("referrer", "referrer"),
                                 ("permissions", "permissions"), ("frame", "frame"),
                                 ("nosniff", "nosniff"), ("cookie", "cookies"),
                                 ("opengraph", "opengraph"), ("twitter", "twitter"),
                                 ("feed", "feeds"), ("manifest", "manifest"),
                                 ("favicon", "favicon"), ("webfinger", "webfinger"),
                                 ("host-meta", "host-meta")):
            if token in slug:
                mode = candidate; break
        return {"module": tool_id, "adapter_basis": "public HTTP metadata", **_web(target, mode)}

    if category == "certificates":
        mode = "tls-protocol"
        for token, candidate in (("cipher", "tls-cipher"), ("san", "tls-san"),
                                 ("issuer", "tls-issuer"), ("validity", "tls-validity"),
                                 ("subject", "tls-subject"), ("expiry", "tls-expiry"),
                                 ("not-after", "tls-expiry")):
            if token in slug:
                mode = candidate; break
        return {"module": tool_id, "adapter_basis": "public TLS handshake/certificate", **_tls(target, mode)}

    if category == "network":
        mode = "asn"
        for token, candidate in (("ptr", "ptr"), ("reverse", "ptr"), ("country", "country"),
                                 ("timezone", "timezone"), ("prefix", "prefix"),
                                 ("geo", "ip-coarse"), ("rdap", "rdap"),
                                 ("organization", "asn")):
            if token in slug:
                mode = candidate; break
        return {"module": tool_id, "adapter_basis": "public IP metadata provider", **_ip(target, mode)}

    if category == "cloud":
        mode = "dmarc" if "dmarc" in slug else "spf" if "spf" in slug or "mail" in slug else "bimi" if "bimi" in slug else "cloudflare-trace" if "cloudflare" in slug or "cdn" in slug else "spf"
        return {"module": tool_id, "adapter_basis": "public DNS/service metadata", **_cloud(target, mode)}

    if category == "documents":
        mode = "robots-policy" if "robots" in slug else "security-policy" if "security" in slug else "sitemap-locations"
        return {"module": tool_id, "adapter_basis": "public website policy/document metadata", **_document(target, mode)}

    if category == "code":
        # GitHub repository search exposes public repository metadata without
        # searching private code, personal accounts, or leaked credentials.
        q = urllib.parse.quote(target.strip(), safe="")
        if not q:
            raise ValueError("Enter a repository search phrase.")
        data = _json("https://api.github.com/search/repositories?q=" + q + "&per_page=30")
        items = []
        for item in data.get("items", []):
            items.append({k: item.get(k) for k in ("full_name", "description", "html_url", "language", "license", "stargazers_count", "forks_count", "updated_at")})
        return {"module": tool_id, "adapter_basis": "GitHub public repository search", "total_count": data.get("total_count", 0), "items": items}

    raise ValueError(f"No safe adapter for category: {category}")
