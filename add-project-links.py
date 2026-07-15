#!/usr/bin/env python3
"""Add external links to the first 6 Work projects."""

import re
from pathlib import Path

HTML_PATH = Path(__file__).parent / "index.html"

PROJECT_LINKS = {
    "SongApp.png": "https://justsongapp.netlify.app/",
    "EventsGuide.png": "https://idavdavideventguide.netlify.app/",
    "Goofy.png": "https://goofytext.netlify.app/",
    "CampingPlan.png": "https://campingguide.netlify.app/",
    "StakeWell.png": "https://idavidstakewell.netlify.app/",
    "Growli.png": "https://apps.apple.com/ng/app/growli-plant-care-companion/id6759293623",
}

LINK_OPEN = '<a class="david-project-link" title="Preview project" aria-label="Preview project" href="{url}" target="_blank" rel="noopener noreferrer" style="display:block;width:100%;text-decoration:none;color:inherit">'
LINK_CLOSE = "</a>"


def link_image_wrappers(block: str, url: str) -> str:
    """Wrap each Image Wrapper's inner frame with a project link."""
    open_tag = LINK_OPEN.format(url=url)
    pattern = (
        r'(<div class="framer-t0emmt" data-framer-name="Image Wrapper"[^>]*>)'
        r'(<div class="framer-342q5x"[^>]*>)'
    )

    def repl(match: re.Match[str]) -> str:
        wrapper_open = match.group(1)
        inner_open = match.group(2)
        if "david-project-link" in block[match.start() : match.start() + 200]:
            return match.group(0)
        return f"{wrapper_open}{open_tag}{inner_open}"

    updated = re.sub(pattern, repl, block)

    # Close the anchor after the full image frame (wrapper + 342q5x + background div).
    updated = re.sub(
        r'(</div></div></div><div class="framer-1oyaimc" data-framer-name="Project Content">)',
        rf"{LINK_CLOSE}\1",
        updated,
    )
    # Fix if a previous run closed the anchor too early (right after <img>).
    updated = updated.replace(
        '"></a></div></div></div><div class="framer-1oyaimc"',
        '"></div></div></div></a><div class="framer-1oyaimc"',
    )
    return updated


def main() -> None:
    html = HTML_PATH.read_text(encoding="utf-8")
    work_start = html.find('id="work"')
    work_end = html.find('id="writing"')
    if work_start < 0 or work_end < 0:
        raise SystemExit("Work section not found")

    work = html[work_start:work_end]
    parts = work.split('<div class="framer-19unqbn">')
    if len(parts) < 7:
        raise SystemExit("Unexpected Work section structure")

    rebuilt = parts[0]
    for part in parts[1:]:
        card = '<div class="framer-19unqbn">' + part
        linked = False
        for image_file, url in PROJECT_LINKS.items():
            if image_file in card:
                card = link_image_wrappers(card, url)
                linked = True
                break
        rebuilt += card

    html = html[:work_start] + rebuilt + html[work_end:]

    # Add hover style once
    style = """
  #work .david-project-link { cursor: pointer; }
  #work .david-project-link:hover .framer-t0emmt {
    filter: brightness(0.98);
  }
"""
    if "david-project-link" not in html:
        raise SystemExit("Failed to add project links")

    if "#work .david-project-link" not in html:
        html = html.replace(
            "</style>\n<style id=\"david-ux-fixes\">",
            f"{style}</style>\n<style id=\"david-ux-fixes\">",
            1,
        )

    HTML_PATH.write_text(html, encoding="utf-8")
    print(f"Linked {len(PROJECT_LINKS)} projects in {HTML_PATH}")


if __name__ == "__main__":
    main()
