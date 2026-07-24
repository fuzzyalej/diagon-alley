#!/usr/bin/env python3
"""
Fetch a website's HTML and CSS for design analysis.
Usage: python3 fetch_site.py <URL>
Outputs to /tmp/design-extract/
"""

import sys
import os
import json
import re
import urllib.request
import urllib.parse
from html.parser import HTMLParser

OUTPUT_DIR = "/tmp/design-extract"


class LinkExtractor(HTMLParser):
    """Extract <link rel=stylesheet>, <style>, and font imports from HTML."""
    def __init__(self, base_url):
        super().__init__()
        self.base_url = base_url
        self.stylesheets = []
        self.inline_styles = []
        self.font_imports = []
        self.in_style = False
        self.current_style = ""

    def handle_starttag(self, tag, attrs):
        attrs = dict(attrs)
        if tag == "link" and attrs.get("rel") == "stylesheet" and attrs.get("href"):
            href = attrs["href"]
            if href.startswith("//"):
                href = "https:" + href
            elif not href.startswith("http"):
                href = urllib.parse.urljoin(self.base_url, href)
            self.stylesheets.append(href)
            if "fonts.googleapis.com" in href or "typekit.net" in href:
                self.font_imports.append(href)
        elif tag == "style":
            self.in_style = True
            self.current_style = ""

    def handle_endtag(self, tag):
        if tag == "style" and self.in_style:
            self.inline_styles.append(self.current_style)
            self.in_style = False

    def handle_data(self, data):
        if self.in_style:
            self.current_style += data


def fetch_url(url, timeout=10):
    """Fetch URL using curl subprocess (more reliable than urllib for JS-heavy sites)."""
    import subprocess
    try:
        result = subprocess.run(
            ["curl", "-sL", "--max-time", str(timeout),
             "-A", "Mozilla/5.0 (compatible; DesignExtractor/1.0)",
             url],
            capture_output=True, text=True, timeout=timeout + 5
        )
        if result.returncode == 0 and result.stdout:
            return result.stdout
        # fallback to urllib
        req = urllib.request.Request(url, headers={
            "User-Agent": "Mozilla/5.0 (compatible; DesignExtractor/1.0)",
        })
        with urllib.request.urlopen(req, timeout=timeout) as resp:
            return resp.read().decode("utf-8", errors="replace")
    except Exception as e:
        print(f"  Warning: failed to fetch {url}: {e}", file=sys.stderr)
        return ""


def extract_font_info(css_text):
    """Extract font family names and import URLs from CSS."""
    fonts = []
    # @import url(...)
    imports = re.findall(r'@import\s+url\(["\']?([^"\')\s]+)["\']?\)', css_text)
    fonts.extend(imports)
    # font-family declarations
    families = re.findall(r'font-family:\s*([^;]+)', css_text)
    families = [f.strip().strip("'\"") for f in families[:20]]  # first 20
    return {"imports": imports, "families": families}


def main():
    if len(sys.argv) < 2:
        print("Usage: fetch_site.py <URL>")
        sys.exit(1)

    url = sys.argv[1]
    if not url.startswith("http"):
        url = "https://" + url

    os.makedirs(OUTPUT_DIR, exist_ok=True)
    print(f"Fetching {url}...")

    html = fetch_url(url)
    if not html:
        print("ERROR: Could not fetch the page HTML.", file=sys.stderr)
        sys.exit(1)

    # Save HTML
    with open(f"{OUTPUT_DIR}/page.html", "w") as f:
        f.write(html)

    # Parse links and inline styles
    parser = LinkExtractor(url)
    parser.feed(html)

    all_css = "\n".join(parser.inline_styles)

    # Fetch linked stylesheets (up to 10)
    print(f"Found {len(parser.stylesheets)} linked stylesheets")
    for sheet_url in parser.stylesheets[:10]:
        print(f"  Fetching: {sheet_url[:80]}...")
        css = fetch_url(sheet_url)
        all_css += "\n" + css

    # Save combined CSS
    with open(f"{OUTPUT_DIR}/styles_combined.css", "w") as f:
        f.write(all_css)

    # Save meta
    font_info = extract_font_info(all_css)
    meta = {
        "source_url": url,
        "stylesheet_count": len(parser.stylesheets),
        "inline_style_count": len(parser.inline_styles),
        "font_imports": parser.font_imports + font_info["imports"],
        "font_families_detected": list(set(font_info["families"]))[:20],
        "css_size_chars": len(all_css),
    }
    with open(f"{OUTPUT_DIR}/meta.json", "w") as f:
        json.dump(meta, f, indent=2)

    print(f"\nDone! Extracted {len(all_css):,} chars of CSS")
    print(f"Output: {OUTPUT_DIR}/")
    print(f"  page.html           ({len(html):,} chars)")
    print(f"  styles_combined.css ({len(all_css):,} chars)")
    print(f"  meta.json")
    print(f"\nFont imports detected: {meta['font_imports'][:3]}")
    print(f"Font families detected: {meta['font_families_detected'][:5]}")


if __name__ == "__main__":
    main()
