#!/usr/bin/env python3
"""Rebrand Sahil Vhora Framer portfolio to David."""

import re
from pathlib import Path

PORTFOLIO = Path("/Users/David/Desktop/Portfolio")
HTML_PATH = PORTFOLIO / "index-2.html"

PROJECT_IMAGE_MAP = {
    "K3JH09bKLd8AhKQhp69asT0odRA": "SongApp.png",
    "CeWatjzt8V5fFzaTSvyOYimCu0": "EventsGuide.png",
    "BL5IZD7lgXyg5FreBo2e065ARE": "Goofy.png",
    "EzoCqgCaJXGukvZLEubEDTA6c": "CampingPlan.png",
    "czWXgBtyKIozJrEtrW6qGM9L1ew": "StakeWell.png",
    "LS8QXNAleTPMqMyzQ0QTZKDfRHI": "Growli.png",
    "TqcXwNk0o0qKUTz8slQR4oxvBI": "Growli.png",
}

TEXT_REPLACEMENTS = [
    ("Sahil Vhora — Senior Product Designer for SaaS Startups", "David — Developer & Web Experience Builder"),
    ("Sahil Vhora", "David"),
    ("Sahil&nbsp;Vhora", "David"),
    ("Sahil", "David"),
    ("Vhora&nbsp;—", "—"),
    ("Senior freelance product designer helping SaaS founders design clearer products, better UX flows, clean interfaces, and developer-ready experiences.", "Developer who mirrors, rebuilds, and rebrands production web apps — from music platforms and event sites to DeFi dashboards and camping planners."),
    ("I'm Sahil, a freelance product designer based in Ahmedabad.", "I'm David, a developer who rebuilds and ships polished web experiences."),
    ("Need senior product design support?", "Need a developer who can ship polished web experiences?"),
    ("An experienced design partner for fast-moving teams", "A developer who turns mirrored sites into live, branded products"),
    ("I work as your dedicated designer.", "I handle rebuilds end-to-end — branding, assets, fixes, and deployment."),
    ("Currently booking product design projects for Q3 &amp; Q4 2026.", "Open to freelance builds, rebrands, and static-site deployments."),
    ("Currently booking new freelance projects.", "Currently available for new projects."),
    ("Trusted by 25+ founders and product teams", "6 shipped projects and counting"),
    ("Trusted by 30+ Founders", "6+ projects shipped"),
    ("Fractional Product Designer", "Freelance Web Developer"),
    ("Focused Design Sprint", "Focused Build Sprint"),
    ("Product Redesign", "Full Rebrand &amp; Rebuild"),
    ("https://iamsahilvhora.com/", "#"),
    ("https://iamsahilvhora.com", "#"),
    ("mailto:iamsahilvhora@gmail.com", "https://github.com/ozoneeT"),
    ("https://www.linkedin.com/in/iamsahilvhora/", "https://github.com/ozoneeT"),
    ("https://dribbble.com/iamsahilvhora", "https://github.com/ozoneeT"),
    ("I worked with Sahil on a landing page project.", "David rebuilt our static site, fixed broken assets, and shipped it to production."),
    ("I worked with David on a landing page project.", "David rebuilt our static site, fixed broken assets, and shipped it to production."),
    (
        "Designed a flexible test creation and assignment experience for an EdTech platform, simplifying complex test creation and enabling scalable delivery.",
        "Rebuilt a full music streaming UI — playlists, charts, artist pages, and a working player across 700+ static pages, rebranded as Soundwave.",
    ),
    (
        "Simplified complex accounting and compliance workflows into an intuitive product for SMBs with seamless CA collaboration.",
        "Mirrored and rebranded a community events platform into Events Guide — new identity, restored thumbnails, and Netlify-ready deployment.",
    ),
    (
        "Simplified a complex WordPress performance optimization tool into a workflow anyone can use.",
        "Interactive gooey typography experiment with fluid, morphing letterforms — a creative web text effect built from scratch.",
    ),
    (
        "Designed an AI-powered voice-to-content workflow that turns raw voice notes into polished social media posts.",
        "Rebuilt a camping trip planner with interactive park maps, live weather, and smart packing lists — rebranded as CampingPlan.",
    ),
    (
        "Redesigned  the entire product end-to-end — simplifying core flows,  modernizing the interface, and bringing consistency across  the product.",
        "Rebranded a DeFi staking dashboard with new visual identity, wallet integrations, and a polished landing experience as Stakewell.",
    ),
    (
        "Designed the chatbot builder experience for a platform handling lead capture and customer support at scale.",
        "AI plant care companion with diagnosis, species ID, daily tasks, light meter, and a 24/7 gardening assistant.",
    ),
    ("EdisonOS", "Soundwave"),
    ("Finlytics", "Events Guide"),
    ("FlyingPress", "Gooey Text"),
    ("Ramble", "CampingPlan"),
    ("TimeZest", "Stakewell"),
    ("WotNot", "Growli"),
]

PROJECT_META = [
    ("Soundwave", "Web Development", "Music Streaming"),
    ("Events Guide", "Web Development", "Community"),
    ("Gooey Text", "Creative Code", "Typography"),
    ("CampingPlan", "Web Development", "Travel"),
    ("Stakewell", "Web Development", "DeFi"),
    ("Growli", "Product Design", "AI / Mobile"),
]


def replace_project_images(html: str) -> str:
    for image_id, local_file in PROJECT_IMAGE_MAP.items():
        html = re.sub(
            rf"https://framerusercontent\.com/images/{re.escape(image_id)}[^\"'\s>]*",
            local_file,
            html,
        )
    return html


def main() -> None:
    html = HTML_PATH.read_text(encoding="utf-8")

    for old, new in TEXT_REPLACEMENTS:
        html = html.replace(old, new)

    html = replace_project_images(html)

    # Remove Google Analytics for original owner
    html = re.sub(
        r"\t<!-- Global site tag \(gtag\.js\).*?</script>\s*",
        "",
        html,
        flags=re.S,
    )

    HTML_PATH.write_text(html, encoding="utf-8")
    print(f"Rebranded {HTML_PATH}")


if __name__ == "__main__":
    main()
