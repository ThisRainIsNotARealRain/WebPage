"""Render the domestic https://realrain.art static mirror from the WebPage root.

Usage:
    python3 tools/render-art-mirror.py /path/to/output-dir

Keeps Cloudflare Pages root clean for https://realrain.co while giving
https://realrain.art self-referencing canonical, og:url, robots.txt,
sitemap.xml, JSON-LD, and both GSC + Bing verification meta tags on / and /en/.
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
COPY_FILES = ("404.html", "llms.txt", "site-analytics.js")


def rewrite_html(html: str, is_en: bool) -> str:
    # 1. Self-referencing canonical + OG/Twitter URLs & image URLs -> realrain.art
    if is_en:
        html = html.replace(
            '<link rel="canonical" href="https://realrain.co/en/" />',
            '<link rel="canonical" href="https://realrain.art/en/" />',
        )
        html = html.replace(
            '<meta property="og:url" content="https://realrain.co/en/" />',
            '<meta property="og:url" content="https://realrain.art/en/" />',
        )
    else:
        html = html.replace(
            '<link rel="canonical" href="https://realrain.co/" />',
            '<link rel="canonical" href="https://realrain.art/" />',
        )
        html = html.replace(
            '<meta property="og:url" content="https://realrain.co/" />',
            '<meta property="og:url" content="https://realrain.art/" />',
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

    # 3. Rewrite JSON-LD Organization/WebSite primary URLs to realrain.art, keep realrain.co in sameAs
    def rewrite_ld(match: re.Match[str]) -> str:
        block = match.group(0)
        block = block.replace('"https://realrain.co/#organization"', '"https://realrain.art/#organization"')
        block = block.replace('"https://realrain.co/#website"', '"https://realrain.art/#website"')
        block = block.replace('"url": "https://realrain.co/"', '"url": "https://realrain.art/"')
        block = block.replace(
            '"logo": "https://realrain.co/assets/logo/realrain-favicon-celadon.png"',
            '"logo": "https://realrain.art/assets/logo/realrain-favicon-celadon.png"',
        )
        block = block.replace(
            '"https://realrain.art/",',
            '"https://realrain.co/",',
            1,
        )
        return block

    html = re.sub(
        r'<script type="application/ld\+json">[\s\S]*?</script>',
        rewrite_ld,
        html,
        count=1,
    )
    return html


def rewrite_robots(text: str) -> str:
    return text.replace(
        "Sitemap: https://realrain.co/sitemap.xml",
        "Sitemap: https://realrain.art/sitemap.xml",
    )


def rewrite_sitemap(text: str) -> str:
    text = text.replace("<loc>https://realrain.co/</loc>", "<loc>https://realrain.art/</loc>")
    text = text.replace("<loc>https://realrain.co/en/</loc>", "<loc>https://realrain.art/en/</loc>")
    return text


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

    (tmp_dir / "index.html").write_text(
        rewrite_html((ROOT / "index.html").read_text(encoding="utf-8"), is_en=False),
        encoding="utf-8",
        newline="\n",
    )
    (tmp_dir / "en").mkdir(parents=True, exist_ok=True)
    (tmp_dir / "en" / "index.html").write_text(
        rewrite_html((ROOT / "en" / "index.html").read_text(encoding="utf-8"), is_en=True),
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
    print(f"Rendered realrain.art mirror at {out_dir}")


if __name__ == "__main__":
    if len(sys.argv) != 2:
        raise SystemExit("Usage: python3 tools/render-art-mirror.py <output-dir>")
    render(Path(sys.argv[1]).resolve())
