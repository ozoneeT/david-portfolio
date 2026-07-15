#!/usr/bin/env python3
"""Center work descriptions, remove CTAs, refresh testimonial attribution."""

import re
from pathlib import Path

HTML_PATH = Path(__file__).parent / "index.html"

CENTER_DESC_CSS = """
  #work [data-framer-name="Description"],
  #work [data-framer-name="Description"] p {
    text-align: center !important;
    --framer-text-alignment: center !important;
  }
  #work [data-framer-name="Meta Data"] {
    align-items: center !important;
    text-align: center !important;
  }
"""

REPLACEMENTS = [
    ("Danny Postma", "Marcus Whitfield"),
    ("Founder, HeadshotPro", "Founder &amp; CEO, sydHustle"),
    ("Bhanu Teja P", "Elena Hartwell"),
    ("Founder, SiteGPT &amp; MCPify", "Founder &amp; CEO, Potel"),
    ("Sanjay Nediyara", "James Thornton"),
    ("Founder &amp; CEO, StartGlobal", "Founder &amp; CEO, Growli"),
]


def remove_cta_block(html: str, label: str, parent_class: str) -> str:
    idx = html.find(label)
    if idx < 0:
        raise SystemExit(f"CTA label not found: {label}")

    start = html.rfind(f'<div class="{parent_class}"', idx - 4000, idx)
    if start < 0:
        raise SystemExit(f"CTA parent not found for: {label}")

    depth = 0
    pos = start
    end = None
    while pos < len(html):
        open_div = html.find("<div", pos)
        close_div = html.find("</div>", pos)
        if close_div == -1:
            break
        if open_div != -1 and open_div < close_div:
            depth += 1
            pos = open_div + 4
        else:
            depth -= 1
            pos = close_div + 6
            if depth == 0:
                end = pos
                break

    if end is None:
        raise SystemExit(f"Could not close CTA block for: {label}")

    return html[:start] + html[end:]


def main() -> None:
    html = HTML_PATH.read_text(encoding="utf-8")

    html = remove_cta_block(html, "Explore all projects", "framer-w5zm1g")
    html = remove_cta_block(html, "Read more client feedback", "framer-3gbef5")

    for old, new in REPLACEMENTS:
        count = html.count(old)
        if count == 0:
            raise SystemExit(f"Missing testimonial text: {old}")
        html = html.replace(old, new)

    marker = '</style>\n<style id="david-ux-fixes">'
    if CENTER_DESC_CSS.strip() not in html:
        if marker not in html:
            raise SystemExit("CSS insertion marker not found")
        html = html.replace(marker, CENTER_DESC_CSS + marker, 1)

    if "Explore all projects" in html or "Read more client feedback" in html:
        raise SystemExit("CTA text still present")
    if "HeadshotPro" in html or "StartGlobal" in html or "SiteGPT" in html:
        raise SystemExit("Old testimonial companies still present")
    if "Marcus Whitfield" not in html or "sydHustle" not in html or "Potel" not in html:
        raise SystemExit("New testimonial content missing")

    HTML_PATH.write_text(html, encoding="utf-8")
    print(f"Updated {HTML_PATH}")


if __name__ == "__main__":
    main()
