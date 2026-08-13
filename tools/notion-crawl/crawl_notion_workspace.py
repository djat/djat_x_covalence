#!/usr/bin/env python3
"""Respectful full-workspace Notion crawl for Covalence archive.

Uses Playwright + system Chrome only (not IDE browser).

  .venv/bin/python tools/notion-crawl/crawl_notion_workspace.py --login-and-crawl
  .venv/bin/python tools/notion-crawl/crawl_notion_workspace.py --crawl

Auth: collaboration/.../assets/notion-archive/auth/storage_state.json (gitignored)
"""

from __future__ import annotations

import argparse
import hashlib
import json
import re
import subprocess
import sys
import time
from collections import deque
from datetime import datetime, timezone
from pathlib import Path
from urllib.parse import urljoin, urlparse, unquote

REPO_ROOT = Path(__file__).resolve().parents[2]
BUNDLE_ROOT = REPO_ROOT / "collaboration/20260812-120000"
ARCHIVE_ROOT = BUNDLE_ROOT / "assets/notion-archive"
AUTH_DIR = ARCHIVE_ROOT / "auth"
STORAGE_STATE = AUTH_DIR / "storage_state.json"
PAGES_DIR = ARCHIVE_ROOT / "pages"
RUNS_DIR = BUNDLE_ROOT / "pathway-runs"

ENTRY_URL = (
    "https://app.notion.com/p/covalenceteam/"
    "Notes-Wiki-5ad57a7bec994487ace4961379e4acd1"
)
WORKSPACE_SLUG = "covalenceteam"
DELAY_S = 1.5
MAX_PAGES_DEFAULT = 500
VIEWPORT = {"width": 1440, "height": 900}

PAGE_ID_RE = re.compile(
    r"([a-f0-9]{8}-?[a-f0-9]{4}-?[a-f0-9]{4}-?[a-f0-9]{4}-?[a-f0-9]{12}|[a-f0-9]{32})",
    re.I,
)


def now_iso() -> str:
    return datetime.now(timezone.utc).strftime("%Y-%m-%dT%H:%M:%SZ")


def sha256_bytes(data: bytes) -> str:
    return hashlib.sha256(data).hexdigest()


def sha256_text(text: str) -> str:
    return sha256_bytes(text.encode("utf-8"))


def normalize_page_id(raw: str) -> str | None:
    raw = raw.strip().lower().replace("-", "")
    if len(raw) == 32 and all(c in "0123456789abcdef" for c in raw):
        return raw
    return None


def extract_page_id_from_url(url: str) -> str | None:
    parsed = urlparse(url)
    path = unquote(parsed.path)
    fragment = unquote(parsed.fragment or "")
    for candidate in (path, fragment, url):
        for match in PAGE_ID_RE.findall(candidate):
            pid = normalize_page_id(match)
            if pid:
                return pid
    return None


def resolve_notion_url(href: str, base: str) -> str | None:
    if href.startswith("#"):
        return None
    full = urljoin(base, href)
    parsed = urlparse(full)
    if "notion.so" not in parsed.netloc and "notion.com" not in parsed.netloc:
        return None
    skip_parts = ("/login", "/signup", "/pricing", "mailto:", "javascript:")
    if any(s in full.lower() for s in skip_parts):
        return None
    return full.split("?")[0].rstrip("/")


def harvest_page(page, url: str, page_id: str) -> dict:
    page.goto(url, wait_until="domcontentloaded", timeout=60000)
    page.wait_for_timeout(2000)

    for _ in range(8):
        page.evaluate("window.scrollBy(0, window.innerHeight)")
        page.wait_for_timeout(400)
    page.evaluate("window.scrollTo(0, 0)")
    page.wait_for_timeout(500)

    title = page.title() or "Untitled"
    title = re.sub(r"\s*[-–|]\s*Notion.*$", "", title, flags=re.I).strip()

    blocks = page.evaluate(
        """() => {
        const nodes = document.querySelectorAll('[data-block-id]');
        const out = [];
        for (const el of nodes) {
            const id = el.getAttribute('data-block-id');
            const text = (el.innerText || '').trim();
            if (!id) continue;
            const rect = el.getBoundingClientRect();
            out.push({
                block_id: id,
                text: text.slice(0, 8000),
                tag: el.tagName.toLowerCase(),
                geometry: { x: rect.x, y: rect.y, width: rect.width, height: rect.height }
            });
        }
        return out;
    }"""
    )

    links = page.evaluate(
        """() => [...new Set([...document.querySelectorAll('a[href]')]
            .map(a => a.getAttribute('href')).filter(Boolean))]"""
    )

    content_hash = sha256_text(f"{title}\n" + "\n".join(b.get("text", "") for b in blocks))

    page_dir = PAGES_DIR / page_id
    page_dir.mkdir(parents=True, exist_ok=True)
    screenshot_rel = f"pages/{page_id}/screenshot.png"
    page.screenshot(path=str(ARCHIVE_ROOT / screenshot_rel), full_page=True)

    metadata = {
        "page_id": page_id,
        "url": url,
        "title": title,
        "crawled_at": now_iso(),
        "block_count": len(blocks),
        "content_sha256": content_hash,
        "screenshot": screenshot_rel,
    }
    (page_dir / "metadata.json").write_text(json.dumps(metadata, indent=2) + "\n")
    (page_dir / "blocks.json").write_text(
        json.dumps({"blocks": blocks, "link_hrefs": links}, indent=2, ensure_ascii=False) + "\n"
    )

    discovered = []
    for href in links:
        resolved = resolve_notion_url(href, url)
        if resolved:
            discovered.append(resolved)

    return {**metadata, "discovered_urls": discovered}


def discover_sidebar_urls(page, entry_url: str) -> list[str]:
    if WORKSPACE_SLUG not in page.url:
        page.goto(entry_url, wait_until="networkidle", timeout=90000)
        page.wait_for_timeout(4000)
    else:
        page.wait_for_timeout(1500)
    hrefs = page.evaluate(
        """() => [...new Set([...document.querySelectorAll('a[href]')]
            .map(a => a.href).filter(h => h.includes('covalenceteam')))]"""
    )
    seen_ids: set[str] = set()
    urls: list[str] = []
    for href in hrefs:
        resolved = resolve_notion_url(href, entry_url)
        if not resolved or not is_workspace_url(resolved):
            continue
        pid = extract_page_id_from_url(resolved)
        if pid and pid not in seen_ids:
            seen_ids.add(pid)
            urls.append(resolved)
    return urls


def is_workspace_url(url: str) -> bool:
    lower = url.lower()
    if WORKSPACE_SLUG not in lower:
        return False
    skip = ("/signup", "/login", "notion.so/notion/", "notion.com/trust", "notion.com/product")
    return not any(s in lower for s in skip)


def find_workspace_page(context, entry_url: str):
    """Pick the Chrome tab that already has the Covalence workspace open."""
    for page in context.pages:
        if WORKSPACE_SLUG in page.url and "notion.com" in page.url:
            return page
    page = context.new_page()
    page.goto(entry_url, wait_until="domcontentloaded", timeout=90000)
    return page


def wait_for_authenticated(page, timeout_s: int = 300) -> bool:
    """Require real workspace content, not the login wall."""
    deadline = time.time() + timeout_s
    while time.time() < deadline:
        try:
            page.wait_for_timeout(1500)
            blocks = page.locator("[data-block-id]").count()
            email = page.locator('input[placeholder*="email" i]').count()
            title = page.title() or ""
            on_workspace = WORKSPACE_SLUG in page.url
            if on_workspace and email == 0 and blocks >= 1:
                return True
            if on_workspace and email == 0 and ("Notes" in title or "Wiki" in title):
                return True
        except Exception as exc:
            print(f"  auth poll: {exc}")
    return False


def execute_crawl(page, entry_url: str, max_pages: int, delay_s: float) -> tuple[list, list]:
    visited: set[str] = set()
    queue: deque[str] = deque()
    pages_out: list[dict] = []
    errors: list[dict] = []

    seed_urls = {entry_url}
    try:
        seed_urls.update(discover_sidebar_urls(page, entry_url))
    except Exception as e:
        errors.append({"phase": "sidebar_discovery", "error": str(e)})

    for u in seed_urls:
        pid = extract_page_id_from_url(u)
        if pid and pid not in visited:
            queue.append(u)
    if not queue:
        queue.append(entry_url)

    print(f"Crawl starting — seed {len(queue)} URLs, max {max_pages} pages")

    while queue and len(visited) < max_pages:
        url = queue.popleft()
        page_id = extract_page_id_from_url(url)
        if not page_id or page_id in visited:
            continue

        print(f"  [{len(visited)+1}/{max_pages}] {url}")
        try:
            result = harvest_page(page, url, page_id)
            visited.add(page_id)
            pages_out.append(
                {
                    "page_id": page_id,
                    "url": url,
                    "title": result["title"],
                    "block_count": result["block_count"],
                    "content_sha256": result["content_sha256"],
                    "screenshot": result["screenshot"],
                }
            )
            for discovered in result.get("discovered_urls", []):
                dpid = extract_page_id_from_url(discovered)
                if not dpid or dpid in visited:
                    continue
                if not is_workspace_url(discovered):
                    continue
                if dpid not in {extract_page_id_from_url(u) for u in queue}:
                    queue.append(discovered)
        except Exception as e:
            errors.append({"url": url, "page_id": page_id, "error": str(e)})
            print(f"    ERROR: {e}")

        time.sleep(delay_s)

    return pages_out, errors


def write_outputs(
    pages_out: list[dict],
    errors: list[dict],
    entry_url: str,
    started: str,
    max_pages: int,
    delay_s: float,
) -> int:
    ARCHIVE_ROOT.mkdir(parents=True, exist_ok=True)
    RUNS_DIR.mkdir(parents=True, exist_ok=True)

    corpus_lines = sorted(f"{p['page_id']}\t{p['content_sha256']}" for p in pages_out)
    corpus_root_hash = sha256_bytes("\n".join(corpus_lines).encode())

    corpus = {
        "schema": "site-corpus/1.0",
        "base_url": entry_url,
        "workspace": WORKSPACE_SLUG,
        "crawled_at": now_iso(),
        "crawl_started_at": started,
        "pathway_template": "Web.Corpus.CrawlRenderedSite@v1",
        "adapted_for": "notion-workspace",
        "summary": {
            "page_count": len(pages_out),
            "error_count": len(errors),
            "corpus_root_hash": corpus_root_hash,
        },
        "pages": pages_out,
        "errors": errors,
        "corpus_sha256": "",
    }
    corpus_path = ARCHIVE_ROOT / "site-corpus" / "1.0.json"
    corpus_path.parent.mkdir(parents=True, exist_ok=True)
    corpus["corpus_sha256"] = sha256_text(json.dumps(corpus, indent=2, sort_keys=True))
    corpus_path.write_text(json.dumps(corpus, indent=2, ensure_ascii=False) + "\n")

    index_lines = [
        "schema: notion-archive-index/1.0",
        f'generated_at: "{now_iso()}"',
        f"workspace: {WORKSPACE_SLUG}",
        f'entry_url: "{entry_url}"',
        "corpus_path: site-corpus/1.0.json",
        f'corpus_root_hash: "{corpus_root_hash}"',
        f"page_count: {len(pages_out)}",
        f"error_count: {len(errors)}",
        "sdg_node: covalence:notion_knowledge_base",
        'note: "Block text in pages/*/blocks.json — NOT encoded in SDG nodes."',
        "pages:",
    ]
    for p in sorted(pages_out, key=lambda x: x["title"].lower()):
        safe_title = p["title"].replace('"', "'")
        index_lines += [
            f'  - page_id: "{p["page_id"]}"',
            f'    title: "{safe_title}"',
            f'    url: "{p["url"]}"',
            f'    content_sha256: "{p["content_sha256"]}"',
            f'    block_count: {p["block_count"]}',
        ]
    (ARCHIVE_ROOT / "NOTION_INDEX.yaml").write_text("\n".join(index_lines) + "\n")

    run_id = f"pr_notion_crawl_{datetime.now(timezone.utc).strftime('%Y%m%d_%H%M%S')}"
    run_doc = {
        "schema": "pathway-run/1.0",
        "pathway_run_id": run_id,
        "pathway_id": "Covalence.Corpus.ArchiveNotion@v1",
        "status": "completed" if not errors else "completed_with_errors",
        "completed_at": now_iso(),
        "inputs": {"entry_url": entry_url, "max_pages": max_pages, "delay_s": delay_s},
        "outputs": {
            "corpus_path": str(corpus_path.relative_to(BUNDLE_ROOT)),
            "corpus_root_hash": corpus_root_hash,
            "page_count": len(pages_out),
        },
    }
    (RUNS_DIR / f"{run_id}.json").write_text(json.dumps(run_doc, indent=2) + "\n")

    print(f"\nDone: {len(pages_out)} pages, {len(errors)} errors")
    print(f"Corpus: {corpus_path}")
    print(f"Index:  {ARCHIVE_ROOT / 'NOTION_INDEX.yaml'}")
    return 0 if pages_out else 1


def cmd_connect_cdp(
    cdp_url: str,
    entry_url: str,
    save_session: bool,
    then_crawl: bool,
    max_pages: int,
    delay_s: float,
    wait_auth: bool,
) -> int:
    """Attach to real Chrome via CDP — avoids Google 'browser not secure' block."""
    from playwright.sync_api import sync_playwright

    AUTH_DIR.mkdir(parents=True, exist_ok=True)
    print(f"Connecting to Chrome at {cdp_url}")
    started = now_iso()

    with sync_playwright() as p:
        try:
            browser = p.chromium.connect_over_cdp(cdp_url)
        except Exception as e:
            print(
                "\nCould not connect. Start Chrome first:\n"
                "  ./tools/notion-crawl/start_chrome_for_notion.sh\n",
                file=sys.stderr,
            )
            print(f"Error: {e}", file=sys.stderr)
            return 1

        context = browser.contexts[0] if browser.contexts else browser.new_context(viewport=VIEWPORT)
        page = find_workspace_page(context, entry_url)
        print(f"Using tab: {page.url}")
        print(f"Title: {page.title()}")

        if wait_auth or save_session or then_crawl:
            print("Waiting for Notion workspace (log in via Google in the Chrome window if needed)...")
            if not wait_for_authenticated(page, timeout_s=600):
                print(
                    "\nNot authenticated yet. In the Chrome window:\n"
                    "  1. Complete Google / SSO login\n"
                    "  2. Confirm Notes-Wiki loads with sidebar content\n"
                    "  3. Re-run: --connect-cdp --save-session --crawl\n",
                    file=sys.stderr,
                )
                return 1

        if save_session:
            context.storage_state(path=str(STORAGE_STATE))
            print(f"Saved session → {STORAGE_STATE}")

        if then_crawl:
            pages_out, errors = execute_crawl(page, entry_url, max_pages, delay_s)
            # Do not close browser — it's the user's Chrome
            return write_outputs(pages_out, errors, entry_url, started, max_pages, delay_s)

    return 0


def cmd_login_and_crawl(entry_url: str, max_pages: int, delay_s: float) -> int:
    print(
        "Google blocks OAuth in Playwright-controlled Chrome.\n"
        "Use real Chrome instead:\n\n"
        "  ./tools/notion-crawl/start_chrome_for_notion.sh\n"
        "  # log in in that window, then:\n"
        "  .venv/bin/python tools/notion-crawl/crawl_notion_workspace.py "
        "--connect-cdp --save-session --crawl\n",
        file=sys.stderr,
    )
    return 1


def cmd_crawl_subprocess(entry_url: str, max_pages: int, delay_s: float) -> int:
    """Run crawl in fresh subprocess to avoid asyncio nesting issues."""
    if not STORAGE_STATE.exists():
        print(
            f"No auth at {STORAGE_STATE}.\n"
            "Save session from real Chrome:\n"
            "  ./tools/notion-crawl/start_chrome_for_notion.sh\n"
            "  .venv/bin/python tools/notion-crawl/crawl_notion_workspace.py "
            "--connect-cdp --save-session --crawl\n",
            file=sys.stderr,
        )
        return 1
    script = str(Path(__file__).resolve())
    return subprocess.call(
        [
            sys.executable,
            script,
            "--crawl-inline",
            "--entry-url", entry_url,
            "--max-pages", str(max_pages),
            "--delay", str(delay_s),
        ]
    )


def cmd_crawl_inline(entry_url: str, max_pages: int, delay_s: float) -> int:
    from playwright.sync_api import sync_playwright

    started = now_iso()
    with sync_playwright() as p:
        browser = p.chromium.launch(headless=True)
        context = browser.new_context(storage_state=str(STORAGE_STATE), viewport=VIEWPORT)
        page = context.new_page()
        pages_out, errors = execute_crawl(page, entry_url, max_pages, delay_s)
        browser.close()
    return write_outputs(pages_out, errors, entry_url, started, max_pages, delay_s)


def main() -> int:
    parser = argparse.ArgumentParser(
        description="Covalence Notion crawl — real Chrome via CDP (Google OAuth safe)"
    )
    parser.add_argument(
        "--connect-cdp",
        metavar="URL",
        nargs="?",
        const="http://127.0.0.1:9222",
        help="Attach to Chrome remote debugging (default: http://127.0.0.1:9222)",
    )
    parser.add_argument("--save-session", action="store_true", help="Save cookies to storage_state.json")
    parser.add_argument("--crawl", action="store_true", help="Crawl after connect / or from saved session")
    parser.add_argument("--login-and-crawl", action="store_true", help=argparse.SUPPRESS)
    parser.add_argument("--crawl-inline", action="store_true", help=argparse.SUPPRESS)
    parser.add_argument("--entry-url", default=ENTRY_URL)
    parser.add_argument("--max-pages", type=int, default=MAX_PAGES_DEFAULT)
    parser.add_argument("--delay", type=float, default=DELAY_S)
    parser.add_argument("--no-wait-auth", action="store_true", help="Skip waiting for workspace load")
    args = parser.parse_args()

    if args.connect_cdp is not None:
        return cmd_connect_cdp(
            cdp_url=args.connect_cdp,
            entry_url=args.entry_url,
            save_session=args.save_session,
            then_crawl=args.crawl,
            max_pages=args.max_pages,
            delay_s=args.delay,
            wait_auth=not args.no_wait_auth,
        )
    if args.login_and_crawl:
        return cmd_login_and_crawl(args.entry_url, args.max_pages, args.delay)
    if args.crawl_inline:
        return cmd_crawl_inline(args.entry_url, args.max_pages, args.delay)
    if args.crawl:
        return cmd_crawl_subprocess(args.entry_url, args.max_pages, args.delay)
    parser.print_help()
    print(
        "\nRecommended flow (Google OAuth works in real Chrome):\n"
        "  1. ./tools/notion-crawl/start_chrome_for_notion.sh\n"
        "  2. Log in to Notion in that Chrome window\n"
        "  3. .venv/bin/python tools/notion-crawl/crawl_notion_workspace.py "
        "--connect-cdp --save-session --crawl\n"
        "\nRe-crawl later (saved session):\n"
        "  .venv/bin/python tools/notion-crawl/crawl_notion_workspace.py --crawl\n"
    )
    return 1


if __name__ == "__main__":
    sys.exit(main())
