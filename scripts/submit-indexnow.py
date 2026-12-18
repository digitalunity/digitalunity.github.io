#!/usr/bin/env python3
"""Notify IndexNow of canonical public content changes, after publication."""
import argparse
import json
import pathlib
import subprocess
import time
import urllib.request
import urllib.error
import xml.etree.ElementTree as ET

ROOT = pathlib.Path(__file__).resolve().parents[1]
ORIGIN = "https://digitalunity.co.uk"
KEY = "7a9e2b0c6d48f103e5a1b7c92f04d86e"
KEY_LOCATION = f"{ORIGIN}/{KEY}.txt"
ENDPOINT = "https://api.indexnow.org/indexnow"
NS = {"s": "http://www.sitemaps.org/schemas/sitemap/0.9"}

def canonical():
    result = {}
    for loc in ET.parse(ROOT / "sitemap.xml").findall("s:url/s:loc", NS):
        url = loc.text
        if not url or not url.startswith(ORIGIN + "/") or "?" in url or "#" in url:
            raise ValueError("Invalid canonical sitemap URL")
        path = url[len(ORIGIN) + 1:]
        if not path or path.endswith("/"):
            path += "index.html"
        if not (ROOT / path).is_file():
            raise ValueError("Missing canonical HTML: " + path)
        result[path] = url
    return result

def read_public(url):
    req = urllib.request.Request(url, headers={"User-Agent": "DigitalUnity-IndexNow/1.0", "Cache-Control": "no-cache"})
    with urllib.request.urlopen(req, timeout=15) as response:
        if response.geturl() != url or response.status != 200:
            raise ValueError("Unexpected response for " + url)
        return response.read(2_000_000)

def main():
    parser = argparse.ArgumentParser()
    selector = parser.add_mutually_exclusive_group(required=True)
    selector.add_argument("--all", action="store_true", help="Initial launch or substantial site change")
    selector.add_argument("--since", help="Previous deployed Git commit")
    parser.add_argument("--dry-run", action="store_true")
    args = parser.parse_args()
    pages = canonical()
    if args.all:
        paths = list(pages)
    else:
        changed = set(subprocess.check_output(["git", "diff", "--name-only", args.since, "HEAD"], cwd=ROOT, text=True).splitlines())
        paths = [p for p in pages if p in changed]
        if "assets/cvi-checkout-links.json" in changed and "hexjack-cvi/pricing/index.html" not in paths:
            paths.append("hexjack-cvi/pricing/index.html")
    if not paths:
        print("No changed canonical pages; no submission.")
        return
    payload = {"host": "digitalunity.co.uk", "key": KEY, "keyLocation": KEY_LOCATION, "urlList": [pages[p] for p in paths]}
    if args.dry_run:
        print(json.dumps(payload, indent=2))
        return
    # Refuse to notify while GitHub Pages is still serving an older deployment.
    for attempt in range(6):
        try:
            if read_public(KEY_LOCATION).decode("utf-8").strip() != KEY:
                raise ValueError("Public key not yet deployed")
            for path in paths:
                if read_public(pages[path]) != (ROOT / path).read_bytes():
                    raise ValueError("Public page differs from selected revision: " + path)
            break
        except (OSError, ValueError, urllib.error.URLError) as exc:
            if attempt == 5:
                raise SystemExit("Publication not confirmed: " + str(exc))
            time.sleep(15)
    request = urllib.request.Request(ENDPOINT, data=json.dumps(payload).encode("utf-8"), headers={"Content-Type": "application/json; charset=utf-8"}, method="POST")
    try:
        with urllib.request.urlopen(request, timeout=25) as response:
            if response.status not in (200, 202):
                raise SystemExit("Unexpected IndexNow response: " + str(response.status))
            print(f"IndexNow HTTP {response.status}: {len(paths)} URLs submitted; indexing is not guaranteed.")
    except urllib.error.HTTPError as exc:
        raise SystemExit("IndexNow submission rejected: HTTP " + str(exc.code)) from exc

if __name__ == "__main__":
    main()
