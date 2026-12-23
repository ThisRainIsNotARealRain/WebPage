"""Render the domestic https://realrain.art static mirror from the WebPage root.

Usage:
    python3 tools/render-art-mirror.py /path/to/output-dir

Keeps Cloudflare Pages root clean for https://realrain.co while giving
https://realrain.art self-referencing canonical, og:url, robots.txt,
sitemap.xml, JSON-LD, and both GSC + Bing verification meta tags across
/, /en/, and all 6 product solution pages.
"""

from __future__ import annotations

import re
import shutil
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent

GSC_ART_META = '<meta name="google-site-verification" content="CH2LsGky8nV9t6RXcsoIO0wfR_BlmfjfkOzjWDe5ujM" />'
BING_META = '<meta name="msvalidate.01" content="29A28827F2D19CEDD50B5C5C47F5ED14" />'

COPY_DIRS = ("assets", "css", "js")
COPY_FILES = ("404.html", "llms.txt", "site-analytics.js", "9b4e7d2a1c8f6053e4a9b2c7d1f80e3a.txt")

HTML_ROUTES = (
    ("index.html", "/"),
    ("en/index.html", "/en/"),
    ("merch-kodo/index.html", "/merch-kodo/"),
    ("en/merch-kodo/index.html", "/en/merch-kodo/"),
    ("kodo-market/index.html", "/kodo-market/"),
    ("en/kodo-market/index.html", "/en/kodo-market/"),
    ("crossroads/index.html", "/crossroads/"),
    ("en/crossroads/index.html", "/en/crossroads/"),
    ("daily/index.html", "/daily/"),
    ("en/daily/index.html", "/en/daily/"),
)


def rewrite_html(html: str, route_path: str) -> str:
    co_url = f"https://realrain.co{route_path}"
    art_url = f"https://realrain.art{route_path}"

    # 1. Self-referencing canonical + OG URL + OG/Twitter image URLs -> realrain.art
    html = html.replace(
        f'<link rel="canonical" href="{co_url}" />',
        f'<link rel="canonical" href="{art_url}" />',
    )
    html = html.replace(
        f'<meta property="og:url" content="{co_url}" />',
        f'<meta property="og:url" content="{art_url}" />',
    )
    html = html.replace(
        "https://realrain.co/assets/media/art/realrain-og.jpg",
        "https://realrain.art/assets/media/art/realrain-og.jpg",
    )

    # 2. Ensure both realrain.art GSC verification and Bing verification are present
    if 'content="CH2LsGky8nV9t6RXcsoIO0wfR_BlmfjfkOzjWDe5ujM"' not in html:
        html = html.replace(
            '<meta name="google-site-verification" content="OOME1cFBIqfPWIe4tlzrmNE7grsRuY8s_axk7-4SNHc" />',
            f'<meta name="google-site-verification" content="OOME1cFBIqfPWIe4tlzrmNE7grsRuY8s_axk7-4SNHc" />\n  {GSC_ART_META}',
            1,
        )
    if 'name="msvalidate.01"' not in html:
        html = html.replace(GSC_ART_META, f"{GSC_ART_META}\n  {BING_META}", 1)

    # 3. Rewrite JSON-LD primary URLs to realrain.art (keeping realrain.co in sameAs)
    def rewrite_ld(match: re.Match[str]) -> str:
        block = match.group(0)
        block = block.replace('"https://realrain.co/#organization"', '"https://realrain.art/#organization"')
        block = block.replace('"https://realrain.co/#website"', '"https://realrain.art/#website"')
        block = block.replace(f'"{co_url}"', f'"{art_url}"')
        block = block.replace('"https://realrain.co/"', '"https://realrain.art/"')
        block = block.replace('"https://realrain.co/en/"', '"https://realrain.art/en/"')
        block = block.replace(
            '"logo": "https://realrain.co/assets/logo/realrain-favicon-celadon.png"',
            '"logo": "https://realrain.art/assets/logo/realrain-favicon-celadon.png"',
        )
        block = block.replace(
            '"https://realrain.art/",',
            '"https://realrain.co/",',
            1,
        )
        block = block.replace("https://kodo.realrain.co/", "https://kodo.realrain.art/")
        block = block.replace("https://market.realrain.co/", "https://market.realrain.art/")
        block = block.replace("https://crossroads.realrain.co/", "https://crossroads.realrain.art/")
        block = block.replace("https://daily.realrain.co/", "https://daily.realrain.art/")
        return block

    html = re.sub(
        r'<script type="application/ld\+json">[\s\S]*?</script>',
        rewrite_ld,
        html,
        count=1,
    )

    # 4. Rewrite static product subdomain links & visible domain labels for the realrain.art mirror
    html = re.sub(
        r"https://(crossroads|kodo|market|daily)\.realrain\.co\b",
        r"https://\1.realrain.art",
        html,
    )
    html = re.sub(
        r"(?<!https://)\b(crossroads|kodo|market|daily)\.realrain\.co\b",
        r"\1.realrain.art",
        html,
    )
    return html


def rewrite_robots(text: str) -> str:
    return text.replace(
        "Sitemap: https://realrain.co/sitemap.xml",
        "Sitemap: https://realrain.art/sitemap.xml",
    )


def rewrite_sitemap(text: str) -> str:
    return text.replace("<loc>https://realrain.co/", "<loc>https://realrain.art/")


def render(out_dir: Path) -> None:
    tmp_dir = out_dir.parent / f".{out_dir.name}.tmp"
    if tmp_dir.exists():
        shutil.rmtree(tmp_dir)
    tmp_dir.mkdir(parents=True, exist_ok=True)

    for dirname in COPY_DIRS:
        src = ROOT / dirname
        if src.exists():
            shutil.copytree(src, tmp_dir / dirname)

    for filename in COPY_FILES:
        src = ROOT / filename
        if src.exists():
            shutil.copy2(src, tmp_dir / filename)

    for rel_file, route_path in HTML_ROUTES:
        src_file = ROOT / rel_file
        if not src_file.exists():
            raise FileNotFoundError(f"Missing WebPage HTML file: {src_file}")
        dst_file = tmp_dir / rel_file
        dst_file.parent.mkdir(parents=True, exist_ok=True)
        dst_file.write_text(
            rewrite_html(src_file.read_text(encoding="utf-8"), route_path),
            encoding="utf-8",
            newline="\n",
        )

    (tmp_dir / "robots.txt").write_text(
        rewrite_robots((ROOT / "robots.txt").read_text(encoding="utf-8")),
        encoding="utf-8",
        newline="\n",
    )
    (tmp_dir / "sitemap.xml").write_text(
        rewrite_sitemap((ROOT / "sitemap.xml").read_text(encoding="utf-8")),
        encoding="utf-8",
        newline="\n",
    )

    if out_dir.exists():
        shutil.rmtree(out_dir)
    tmp_dir.rename(out_dir)
    print(f"Rendered realrain.art mirror at {out_dir} ({len(HTML_ROUTES)} HTML routes)")


if __name__ == "__main__":
    if len(sys.argv) != 2:
        raise SystemExit("Usage: python3 tools/render-art-mirror.py <output-dir>")
    render(Path(sys.argv[1]).resolve())
