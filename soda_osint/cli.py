from __future__ import annotations
import argparse
import json
import os
import sys
from pathlib import Path
from .base import app_banner, load_catalog, COLORS
from .modules import (github_org, dns_records, http_headers, domain_rdap,
                      dns_over_https, tls_certificate, robots_txt, security_txt, sitemap)
from .native import engine_info, analyze_text
from .modules.extended_tools import run_tool, run_planned_tool, GITHUB_TOOLS, OTHER_TOOLS

C = COLORS
LANG = "uk"
TEXT = {
 "uk": {"main":"ГОЛОВНЕ МЕНЮ", "categories":"Категорії інструментів", "all":"Усі інструменти (1–1050)", "ready":"Лише готові інструменти (READY)", "stats":"Статистика каталогу", "exit":"Вихід", "category_title":"КАТЕГОРІЇ", "back":"Назад", "category_prompt":"Категорія> ", "all_title":"УСІ ІНСТРУМЕНТИ", "ready_title":"ГОТОВІ ІНСТРУМЕНТИ (READY)", "next":"Наступна сторінка", "prev":"Попередня сторінка", "choose":"Вибір (номер / N / P / 0)> ", "invalid":"Невірний вибір. Введи номер зі списку, N, P або 0.", "not_ready":"Цей пункт ще не реалізований. Його поки не можна запускати.", "target":"Введи target для", "empty":"Target не може бути порожнім.", "error":"Помилка", "stats_total":"Усього записів", "stats_ready":"Готових до запуску", "stats_planned":"Запланованих", "language":"МОВА / LANGUAGE", "english":"English", "ukrainian":"Українська", "language_prompt":"Мова> ", "goodbye":"До зустрічі!", "enter_back":"Enter — назад...", "privacy":"Режим приватності (увімкнено)", "privacy_info":"PRIVACY MODE: ON"},
 "en": {"main":"MAIN MENU", "categories":"Tool categories", "all":"All tools (1–1050)", "ready":"Ready tools only (READY)", "stats":"Catalogue statistics", "exit":"Exit", "category_title":"CATEGORIES", "back":"Back", "category_prompt":"Category> ", "all_title":"ALL TOOLS", "ready_title":"READY TOOLS", "next":"Next page", "prev":"Previous page", "choose":"Choose (number / N / P / 0)> ", "invalid":"Invalid choice. Enter a listed number, N, P or 0.", "not_ready":"This entry is not implemented yet and cannot be run.", "target":"Enter target for", "empty":"Target cannot be empty.", "error":"Error", "stats_total":"Total entries", "stats_ready":"Runnable tools", "stats_planned":"Planned entries", "language":"LANGUAGE / МОВА", "english":"English", "ukrainian":"Українська", "language_prompt":"Language> ", "goodbye":"Goodbye!", "enter_back":"Press Enter to return...", "privacy":"Privacy mode (enabled)", "privacy_info":"PRIVACY MODE: ON"}
}
def tr(key: str) -> str:
    return TEXT[LANG][key]


def clear_screen() -> None:
    """Clear the terminal using the native command for the current OS."""
    os.system("cls" if os.name == "nt" else "clear")

CATEGORY_NAMES = {
 "github": {"en": "GitHub OSINT", "uk": "GitHub OSINT"},
 "domains": {"en": "Domain & DNS Intelligence", "uk": "Домени та DNS"},
 "web": {"en": "Website & HTTP Intelligence", "uk": "Сайти та HTTP"},
 "certificates": {"en": "TLS & Certificate Metadata", "uk": "TLS та сертифікати"},
 "network": {"en": "Network Metadata", "uk": "Мережеві метадані"},
 "code": {"en": "Public Code Metadata", "uk": "Публічні метадані коду"},
 "cloud": {"en": "Cloud & Public Asset Metadata", "uk": "Хмара та публічні ресурси"},
 "documents": {"en": "Public Document Metadata", "uk": "Публічні документи"},
}

def category_name(key: str, fallback: str = "") -> str:
    # Resolve labels at display time, after the user selects a language.
    return CATEGORY_NAMES.get(key, {}).get(LANG, fallback)
IMPLEMENTED = {
    "github-org": github_org.run,
    "dns-records": dns_records.run,
    "http-headers": http_headers.run,
    "domain-rdap": domain_rdap.run,
    "dns-over-https": dns_over_https.run,
    "tls-certificate": tls_certificate.run,
    "robots-txt": robots_txt.run,
    "security-txt": security_txt.run,
    "sitemap": sitemap.run,
    **{tool_id: (lambda target, tid=tool_id: run_tool(tid, target)) for tool_id in GITHUB_TOOLS},
    **{tool_id: (lambda target, tid=tool_id: run_tool(tid, target)) for tool_id in OTHER_TOOLS},
}

def print_categories(catalog: dict) -> None:
    print(f'\n{C["light"]}AVAILABLE CATEGORIES{C["reset"]}')
    for key, item in catalog["categories"].items():
        print(f'  {key:<16} {item["name"]:<28} {item["slots"]:>5} catalogue slots')

def print_tools(catalog: dict, category: str, page: int = 1, per_page: int = 50, ready_only: bool = False) -> None:
    if category not in catalog["categories"]:
        raise ValueError(f"Unknown category: {category}")
    tools = [t for t in catalog["tools"] if t["category"] == category]
    if ready_only:
        tools = [t for t in tools if t["id"] in IMPLEMENTED]
    total = len(tools)
    pages = max(1, (total + per_page - 1) // per_page)
    if page < 1 or page > pages:
        raise ValueError(f"Page must be between 1 and {pages}.")
    subset = tools[(page - 1) * per_page:page * per_page]
    print(f'\n{C["light"]}{catalog["categories"][category]["name"]}{C["reset"]} — {total} entries | page {page}/{pages}')
    offset = (page - 1) * per_page
    for i, tool in enumerate(subset, offset + 1):
        state = "READY" if tool["id"] in IMPLEMENTED else ("PLANNED" if tool.get("status") == "planned" else "CATALOG")
        print(f'  {i:>4}. [{state:<7}] {tool["id"]:<42} {tool["description"]}')
    if pages > 1:
        print(f"\nNext page: soda-osint tools {category} --page {min(page + 1, pages)} --per-page {per_page}")

def print_roadmap(catalog: dict, page: int = 1, per_page: int = 50) -> None:
    tools = catalog["tools"]
    pages = max(1, (len(tools) + per_page - 1) // per_page)
    if page < 1 or page > pages:
        raise ValueError(f"Page must be between 1 and {pages}.")
    subset = tools[(page - 1) * per_page:page * per_page]
    print(f"\nSODA-OSINT TOOL CATALOGUE — page {page}/{pages}")
    for i, tool in enumerate(subset, (page - 1) * per_page + 1):
        state = "READY" if tool["id"] in IMPLEMENTED else ("PLANNED" if tool.get("status") == "planned" else "CATALOG")
        print(f'  {i:>4}. [{state:<7}] {tool["id"]:<42} {tool["description"]}')

def _status(tool: dict) -> str:
    return "READY" if tool["id"] in IMPLEMENTED else ("PLANNED" if tool.get("status") == "planned" else "CATALOG")


def _run_interactive_tool(tool: dict) -> None:
    tool_id = tool["id"]
    if tool_id not in IMPLEMENTED:
        print("\n" + tr("not_ready"))
        input(tr("enter_back"))
        return
    target = input(f"{tr('target')} {tool_id}: ").strip()
    if not target:
        print(tr("empty"))
        input(tr("enter_back"))
        return
    try:
        result = IMPLEMENTED[tool_id](target)
        print(json.dumps(result, indent=2, ensure_ascii=False))
    except Exception as exc:
        print(f"{tr('error')}: {exc}")
    input("\n" + tr("enter_back"))


def _browse_tools(tools: list[dict], title: str, per_page: int = 25) -> None:
    page = 0
    while True:
        clear_screen()
        pages = max(1, (len(tools) + per_page - 1) // per_page)
        page = min(max(page, 0), pages - 1)
        subset = tools[page * per_page:(page + 1) * per_page]
        print(f"\n{C['light']}{title}{C['reset']} — {page + 1}/{pages}")
        for number, tool in enumerate(subset, 1):
            print(f"  {number:>2}. [{_status(tool):<7}] {tool['id']:<38} {tool['description']}")
        print(f"\n  N. {tr('next')}    P. {tr('prev')}")
        print(f"  0. {tr('back')}")
        try:
            raw = input(tr("choose")).strip().lower()
        except EOFError:
            return
        if raw == "0":
            return
        if raw == "n":
            page = (page + 1) % pages
        elif raw == "p":
            page = (page - 1) % pages
        elif raw.isdigit() and 1 <= int(raw) <= len(subset):
            _run_interactive_tool(subset[int(raw) - 1])
        else:
            print(tr("invalid"))


def interactive(catalog: dict) -> int:
    global LANG
    clear_screen()
    print(app_banner())
    print("\n1. Українська / Ukrainian\n2. English")
    try:
        lang_choice = input("Language / Мова> ").strip()
    except EOFError:
        return 0
    LANG = "en" if lang_choice == "2" else "uk"
    while True:
        clear_screen()
        print(app_banner())
        print(f"\n{C['light']}{tr('main')}{C['reset']}")
        print(f"  1. {tr('categories')}")
        print(f"  2. {tr('all')}")
        print(f"  3. {tr('ready')}")
        print(f"  4. {tr('stats')}")
        print("  5. Language / Мова")
        print(f"  0. {tr('exit')}")
        try:
            choice = input("\nSODA-OSINT> ").strip()
        except EOFError:
            print("\n" + tr("goodbye")); return 0
        if choice == "0":
            print(tr("goodbye")); return 0
        if choice == "5":
            print("1. Українська\n2. English")
            lang_choice = input(tr("language_prompt")).strip()
            LANG = "en" if lang_choice == "2" else "uk"
        elif choice == "1":
            keys = list(catalog["categories"])
            while True:
                clear_screen()
                print(app_banner())
                print(f"\n{C['light']}{tr('category_title')}{C['reset']}")
                for i, key in enumerate(keys, 1):
                    cat = catalog["categories"][key]
                    print(f"  {i:>2}. {category_name(key, cat['name'])} ({cat['slots']:,})")
                print(f"  0. {tr('back')}")
                try: raw = input(tr("category_prompt")).strip()
                except EOFError: return 0
                if raw == "0": break
                if not raw.isdigit() or not 1 <= int(raw) <= len(keys):
                    print(tr("invalid")); continue
                key = keys[int(raw) - 1]
                tools = [t for t in catalog["tools"] if t["category"] == key]
                _browse_tools(tools, category_name(key, catalog["categories"][key]["name"]))
        elif choice == "2":
            _browse_tools(catalog["tools"], tr("all_title"))
        elif choice == "3":
            ready = [t for t in catalog["tools"] if t["id"] in IMPLEMENTED]
            _browse_tools(ready, tr("ready_title"))
        elif choice == "4":
            planned = sum(1 for t in catalog["tools"] if t.get("status") == "planned")
            print(f"\n{tr('stats_total')}: {len(catalog['tools'])}")
            print(f"{tr('stats_ready')}: {len(IMPLEMENTED)}")
            print(f"{tr('stats_planned')}: {planned}")
            input(tr("enter_back"))
        elif choice == "6":
            clear_screen()
            print(f"\n{C['light']}{tr('privacy_info')}{C['reset']}")
            print("- No telemetry or analytics are sent by SODA-OSINT.")
            print("- Interactive queries are not written to a local history file.")
            print("- Results are displayed in the terminal unless you explicitly use --output.")
            print("- Network lookups contact external services; those services can see your IP address and query.")
            print("- Privacy Mode does not mask your IP address or guarantee anonymity.")
            input(tr("enter_back"))
        else:
            print(tr("invalid"))

def main(argv=None) -> int:
    parser = argparse.ArgumentParser(prog="soda-osint", description="SODA-OSINT public-source CLI")
    sub = parser.add_subparsers(dest="command")
    sub.add_parser("categories", help="list OSINT categories")
    tools_p = sub.add_parser("tools", help="list tools in one category")
    tools_p.add_argument("category")
    tools_p.add_argument("--page", type=int, default=1)
    tools_p.add_argument("--per-page", type=int, default=50)
    tools_p.add_argument("--ready-only", action="store_true")
    roadmap_p = sub.add_parser("roadmap", help="list the full numbered catalogue")
    roadmap_p.add_argument("--page", type=int, default=1)
    roadmap_p.add_argument("--per-page", type=int, default=50)
    run_p = sub.add_parser("run", help="run an implemented public-source module")
    run_p.add_argument("tool")
    run_p.add_argument("--target", required=True)
    run_p.add_argument("--output", help="write JSON output to a file")
    sub.add_parser("catalog-stats", help="show catalogue slot totals and engine status")
    sub.add_parser("privacy-info", help="show privacy-mode behavior and network limitations")
    sub.add_parser("engine-benchmark", help="benchmark native text processing on a local sample")
    args = parser.parse_args(argv)
    catalog = load_catalog()
    # Register read-only adapters for the roadmap entries. IDs are runnable,
    # while adapter_basis in each result documents shared upstream mechanisms.
    for entry in catalog.get("tools", []):
        if entry.get("id") not in IMPLEMENTED:
            tid = entry["id"]
            category = entry.get("category", "")
            IMPLEMENTED[tid] = (lambda target, _tid=tid, _cat=category: run_planned_tool(_tid, _cat, target))

    if args.command is None:
        return interactive(catalog)
    if args.command == "categories":
        print_categories(catalog)
        return 0
    if args.command == "tools":
        try:
            print_tools(catalog, args.category, args.page, args.per_page, args.ready_only)
        except ValueError as exc:
            print(exc, file=sys.stderr); return 2
        return 0
    if args.command == "roadmap":
        try:
            print_roadmap(catalog, args.page, args.per_page)
        except ValueError as exc:
            print(exc, file=sys.stderr); return 2
        return 0
    if args.command == "engine-benchmark":
        import time
        sample = ("<html><head><title>SODA-OSINT benchmark</title></head><body>metadata\n</body></html>\n" * 100000)
        started = time.perf_counter()
        metrics = analyze_text(sample)
        elapsed = time.perf_counter() - started
        print(f"Engine: {metrics.engine}")
        print(f"Bytes scanned: {metrics.bytes:,}")
        print(f"Lines: {metrics.lines:,}")
        print(f"HTML-like tags: {metrics.html_tags:,}")
        print(f"Workers: {metrics.workers}")
        print(f"Elapsed: {elapsed:.4f} sec")
        print(f"FNV-1a: {metrics.fnv1a64}")
        return 0
    if args.command == "privacy-info":
        print("SODA-OSINT PRIVACY MODE: ON")
        print("- No telemetry or analytics are sent by SODA-OSINT.")
        print("- Interactive queries are not written to a local history file.")
        print("- Results stay in the terminal unless --output is explicitly supplied.")
        print("- Network lookups contact external services; those services can see your IP address and query.")
        print("- This mode does not mask your IP address or guarantee anonymity.")
        return 0
    if args.command == "catalog-stats":
        total = sum(x["slots"] for x in catalog["categories"].values())
        print(f"Catalogue slots: {total:,}")
        print(f'GitHub slots: {catalog["categories"]["github"]["slots"]:,}')
        print(f'Other slots: {total-catalog["categories"]["github"]["slots"]:,}')
        planned = sum(1 for x in catalog["tools"] if x.get("status") == "planned")
        print(f"Implemented runnable modules: {len(IMPLEMENTED)}")
        print(f"Planned roadmap entries: {planned}")
        print(f"C++ engine: {engine_info()}")
        return 0
    if args.command == "run":
        fn = IMPLEMENTED.get(args.tool)
        if not fn:
            print(f"'{args.tool}' is catalogue-only in this release.", file=sys.stderr)
            print("Use 'soda-osint tools <category>' to browse entries.", file=sys.stderr)
            return 3
        try:
            result = fn(args.target)
            rendered = json.dumps(result, indent=2, ensure_ascii=False)
            print(rendered)
            if args.output:
                Path(args.output).write_text(rendered + "\n", encoding="utf-8")
        except Exception as exc:
            print(f"Error: {exc}", file=sys.stderr); return 1
        return 0
    return 0
