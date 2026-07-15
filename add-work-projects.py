#!/usr/bin/env python3
"""Add Homerun, Mobile Dashboard, and Web Dashboard to the Work section."""

import re
from pathlib import Path

HTML_PATH = Path(__file__).parent / "index.html"
INSERT_MARKER = '<div class="framer-w5zm1g" data-framer-name="Frame 42">'

NEW_PROJECTS = [
    {
        "file": "Homerun.avif",
        "title": "Homerun",
        "desc": "End-to-end product UI for Homerun — clean flows, strong visual hierarchy, and a polished experience built for real users.",
        "services": "Product Design\nUI Design",
        "company": "SaaS Product",
    },
    {
        "file": "MobileDashboard.avif",
        "title": "Mobile Dashboard",
        "desc": "Mobile dashboard design with clear metrics, simple navigation, and a data-first layout that stays readable on small screens.",
        "services": "Product Design\nMobile UI",
        "company": "Dashboard",
    },
    {
        "file": "WebDashboard.avif",
        "title": "Web Dashboard",
        "desc": "Web dashboard interface with analytics views, structured tables, and a scalable admin layout for day-to-day product work.",
        "services": "Product Design\nWeb UI",
        "company": "Dashboard",
    },
]


def build_card(template: str, proj: dict) -> str:
    card = template
    card = card.replace("SongApp.png", proj["file"])
    card = card.replace(">Soundwave<", f'>{proj["title"]}<')
    card = card.replace(
        "Rebuilt a full music streaming UI — playlists, charts, artist pages, and a working player across 700+ static pages, rebranded as Soundwave.",
        proj["desc"],
    )
    card = card.replace("Product Design\nDesign System", proj["services"])
    for br in ("<br>", "<br/>", "<br />"):
        card = card.replace(
            f"Product Design{br}Design System",
            proj["services"].replace("\n", br),
        )
    card = card.replace(">B2B SaaS<", f'>{proj["company"]}<')
    card = card.replace('alt="David"', f'alt="{proj["title"]}"')
    return card


def main() -> None:
    html = HTML_PATH.read_text(encoding="utf-8")

    work_start = html.find('id="work"')
    work_end = html.find('id="writing"')
    if work_start < 0 or work_end < 0:
        raise SystemExit("Work section anchors not found")

    work = html[work_start:work_end]
    parts = work.split('<div class="framer-19unqbn">')
    if len(parts) < 7:
        raise SystemExit(f"Expected 6 projects, found {len(parts) - 1}")

    template = '<div class="framer-19unqbn">' + parts[1]
    cards = "".join(build_card(template, proj) for proj in NEW_PROJECTS)

    marker_pos = html.find(INSERT_MARKER, work_start, work_end)
    if marker_pos < 0:
        raise SystemExit("Explore button marker not found in Work section")

    html = html[:marker_pos] + cards + html[marker_pos:]

    # Sanity checks — never ship broken markup again.
    if "<<" in html:
        raise SystemExit("Broken << markup detected after insert")
    if html.count('id="work"') != 1:
        raise SystemExit("Work anchor count changed")
    if "Homerun.avif" not in html or "MobileDashboard.avif" not in html or "WebDashboard.avif" not in html:
        raise SystemExit("New project images missing")
    if "</section><!--/$--></div></div><div class=\"framer-pgb2qm\"" not in html:
        raise SystemExit("Hero-to-work transition broken")

    HTML_PATH.write_text(html, encoding="utf-8")
    print(f"Added {len(NEW_PROJECTS)} projects to {HTML_PATH}")


if __name__ == "__main__":
    main()
