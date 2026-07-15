#!/usr/bin/env python3
"""Finish David rebrand: ME.png avatar, About Me, static hero, no Framer hydration."""

import re
from pathlib import Path

HTML_PATH = Path(__file__).parent / "index.html"

HERO_H1 = (
    '<h1 class="framer-text framer-styles-preset-1qtoju4" data-styles-preset="NItW3mk3F" dir="auto" '
    'style="--framer-text-alignment:center;--framer-text-color:var(--token-26c63b69-4bb1-4e14-b49c-8f998df37298, rgb(25, 25, 25))">'
    "David — Developer who rebuilds polished web experiences."
    "</h1>"
)

ABOUT_PHOTO = (
    '<div data-framer-name="David Photo" style="width:120px;height:120px;border-radius:9999px;'
    'overflow:hidden;flex-shrink:0;margin-bottom:8px">'
    '<img decoding="async" width="120" height="120" src="ME.png" alt="David" '
    'style="display:block;width:100%;height:100%;object-fit:cover">'
    "</div>"
)


def main() -> None:
    html = HTML_PATH.read_text(encoding="utf-8")

    # Profile icon in header (and any other instances of Sahil's photo).
    html = re.sub(
        r"https://framerusercontent\.com/images/QHlwZ560EPklpzkg8TAUwoJfFuc\.png[^\"']*",
        "ME.png",
        html,
    )
    html = html.replace('alt style="display:block', 'alt="David" style="display:block')

    # Nav label: About → About Me.
    html = html.replace(
        'data-framer-name="About" data-framer-component-type="RichTextContainer"',
        'data-framer-name="About Me" data-framer-component-type="RichTextContainer"',
    )
    html = html.replace(
        'rgb(149, 149, 149)))">About</p>',
        'rgb(149, 149, 149)))">About Me</p>',
    )
    html = html.replace(
        '<div class="framer-w42isc" data-framer-name="About">',
        '<div class="framer-w42isc" data-framer-name="About Me">',
    )

    # About section heading and photo.
    html = html.replace(
        "<h1 class=\"framer-text framer-styles-preset-1qtoju4\" data-styles-preset=\"NItW3mk3F\" dir=\"auto\" "
        "style=\"--framer-text-alignment:left\">A developer who turns mirrored sites into live, branded products</h1>",
        '<h1 class="framer-text framer-styles-preset-1qtoju4" data-styles-preset="NItW3mk3F" dir="auto" '
        'style="--framer-text-alignment:left">About Me</h1>',
    )
    html = html.replace(
        '<div class="framer-w2smau" data-framer-name="Frame 1000002819">',
        f'<div class="framer-w2smau" data-framer-name="Frame 1000002819">{ABOUT_PHOTO}',
        1,
    )

    # Hero headline — replace animated blur spans with static visible text.
    html = re.sub(
        r'<h1 class="framer-text framer-styles-preset-1qtoju4"[^>]*>'
        r"<span[^>]*>David</span>.*?</h1>",
        HERO_H1,
        html,
        count=1,
        flags=re.S,
    )

    # Stop Framer client hydration from reverting content to the original site.
    html = re.sub(
        r'\t<script async src="https://events\.framer\.com/script[^"]*"[^>]*></script>\s*',
        "",
        html,
    )
    html = re.sub(
        r'<script type="module" async data-framer-bundle="main"[^>]*src="[^"]*script_main[^"]*"[^>]*></script>',
        "",
        html,
    )
    html = re.sub(
        r'<link rel="modulepreload"[^>]*href="https://framerusercontent\.com/sites/[^"]*"[^>]*>',
        "",
        html,
    )
    html = re.sub(
        r'<script type="framer/handover" id="__framer__handoverData">.*?</script>',
        "",
        html,
        flags=re.S,
    )

    HTML_PATH.write_text(html, encoding="utf-8")
    print(f"Patched {HTML_PATH}")


if __name__ == "__main__":
    main()
