#!/usr/bin/env python3
"""Remove Services/Company from work cards and refresh descriptions."""

import re
from pathlib import Path

HTML_PATH = Path(__file__).parent / "index.html"

DESCRIPTIONS = {
    "Soundwave": (
        "A complete music streaming experience spanning playlists, charts, artist profiles, "
        "and an embedded player—designed and built across 700+ pages with consistent visual "
        "language and responsive layouts."
    ),
    "Events Guide": (
        "A community events platform that helps people discover local happenings through "
        "clear browsing flows, rich event detail pages, and a mobile-friendly experience "
        "built for everyday discovery."
    ),
    "Gooey Text": (
        "An interactive typography study exploring fluid, morphing letterforms—combining "
        "creative motion design with performant front-end implementation for a distinctive "
        "web experience."
    ),
    "CampingPlan": (
        "A trip-planning product for outdoor enthusiasts, featuring interactive park maps, "
        "live weather integration, and smart packing lists designed to simplify preparation "
        "from research to departure."
    ),
    "Stakewell": (
        "A DeFi staking dashboard focused on clarity at scale—wallet connections, portfolio "
        "views, and landing flows that make complex financial data approachable for everyday "
        "users."
    ),
    "Growli": (
        "An iOS plant care companion with AI-powered diagnosis, species identification, daily "
        "care tasks, and a light meter—designed to guide gardeners through practical, ongoing "
        "plant maintenance."
    ),
    "Homerun": (
        "End-to-end product interface design with intuitive flows, deliberate visual hierarchy, "
        "and a polished experience tailored to how real users complete core tasks."
    ),
    "Mobile Dashboard": (
        "A mobile analytics dashboard prioritizing legibility on small screens—clear metrics, "
        "streamlined navigation, and a data-first layout that keeps key information immediately "
        "accessible."
    ),
    "Web Dashboard": (
        "A web-based admin interface with analytics views, structured data tables, and a "
        "scalable layout built for teams reviewing and acting on product metrics daily."
    ),
}

SERVICES_RE = re.compile(
    r'<div class="framer-blfiiv" data-framer-name="Services">.*?</div></div>',
    re.S,
)
COMPANY_RE = re.compile(
    r'<div class="framer-smpy4" data-framer-name="Company">.*?</div></div>',
    re.S,
)


def strip_metadata(card: str) -> str:
    prev = None
    while prev != card:
        prev = card
        card = SERVICES_RE.sub("", card)
        card = COMPANY_RE.sub("", card)
    return card


def update_descriptions(card: str, title: str, description: str) -> str:
    old_descs = re.findall(
        r'(<div class="framer-p9ueyq" data-framer-name="Description"[^>]*><p[^>]*>)(.*?)(</p></div>)',
        card,
        re.S,
    )
    if not old_descs:
        raise SystemExit(f"No description blocks found for {title}")

    for prefix, old_text, suffix in old_descs:
        if old_text.strip() == description:
            continue
        card = card.replace(f"{prefix}{old_text}{suffix}", f"{prefix}{description}{suffix}", 1)

    return card


def main() -> None:
    html = HTML_PATH.read_text(encoding="utf-8")
    work_start = html.find('id="work"')
    work_end = html.find('id="writing"')
    if work_start < 0 or work_end < 0:
        raise SystemExit("Work section anchors not found")

    before = html[:work_start]
    work = html[work_start:work_end]
    after = html[work_end:]

    parts = work.split('<div class="framer-19unqbn">')
    header = parts[0]
    cards = parts[1:]

    if len(cards) != 9:
        raise SystemExit(f"Expected 9 project cards, found {len(cards)}")

    updated_cards = []
    for card in cards:
        title_match = re.search(
            r'data-framer-name="Title"[^>]*>.*?<p[^>]*>([^<]+)</p>',
            card,
            re.S,
        )
        if not title_match:
            raise SystemExit("Project title not found in card")
        title = title_match.group(1).strip()
        if title not in DESCRIPTIONS:
            raise SystemExit(f"Missing description mapping for {title}")

        card = strip_metadata(card)
        card = update_descriptions(card, title, DESCRIPTIONS[title])
        updated_cards.append(card)

    work = header + '<div class="framer-19unqbn">'.join([""] + updated_cards)
    html = before + work + after

    if 'data-framer-name="Services"' in work:
        raise SystemExit("Services blocks remain in work section")
    if 'data-framer-name="Company"' in work:
        raise SystemExit("Company blocks remain in work section")
    if "<<" in html:
        raise SystemExit("Broken markup detected")

    HTML_PATH.write_text(html, encoding="utf-8")
    print(f"Updated {len(updated_cards)} work cards in {HTML_PATH}")


if __name__ == "__main__":
    main()
