#!/usr/bin/env python3
"""Restore original homepage UI with David branding, show images, wire Copy Email."""

import re
from pathlib import Path

HTML_PATH = Path(__file__).parent / "index.html"
EMAIL = "idevdavid.me@gmail.com"

COPY_EMAIL_SCRIPT = f"""
<script>
(function () {{
  var EMAIL = {EMAIL!r};
  function toast(btn, label) {{
    var p = btn.querySelector("p");
    if (!p) return;
    var prev = p.textContent;
    p.textContent = label;
    setTimeout(function () {{ p.textContent = prev; }}, 1600);
  }}
  function copy(btn) {{
    if (navigator.clipboard && navigator.clipboard.writeText) {{
      navigator.clipboard.writeText(EMAIL).then(function () {{ toast(btn, "Copied!"); }});
      return;
    }}
    var ta = document.createElement("textarea");
    ta.value = EMAIL;
    document.body.appendChild(ta);
    ta.select();
    try {{ document.execCommand("copy"); toast(btn, "Copied!"); }} catch (e) {{}}
    document.body.removeChild(ta);
  }}
  document.addEventListener("click", function (e) {{
    var btn = e.target.closest("[data-copy-email]");
    if (btn) {{ e.preventDefault(); copy(btn); }}
  }});
  document.addEventListener("keydown", function (e) {{
    if (e.key !== "Enter" && e.key !== " ") return;
    var btn = e.target.closest("[data-copy-email]");
    if (btn) {{ e.preventDefault(); copy(btn); }}
  }});
}})();
</script>
"""


def unhide_animated(html: str) -> str:
    # Framer entrance animations leave content invisible without hydration.
    html = html.replace("opacity:0.001", "opacity:1")
    html = re.sub(r"(?<![\d.])opacity:0(?![\d.])", "opacity:1", html)
    html = re.sub(r"filter:blur\(\d+px\)", "filter:none", html)
    html = html.replace("translateY(10px)", "translateY(0px)")
    return html


def main() -> None:
    html = HTML_PATH.read_text(encoding="utf-8")

    html = unhide_animated(html)

    # Hero: keep original wording, only name → David
    html = html.replace(
        "David — Developer who rebuilds polished web experiences.",
        "David — Senior product designer for ambitious SaaS teams.",
    )
    html = html.replace(
        "Currently available for new projects.",
        "Currently booking new freelance projects.",
    )
    html = html.replace(
        "6 shipped projects and counting",
        "Trusted by 25+ founders and product teams",
    )

    # Secondary hero variant (tablet/mobile animated spans) → same David headline
    html = re.sub(
        r'(<h1 class="framer-text framer-styles-preset-1qtoju4"[^>]*>)'
        r"<span[^>]*>David</span>\s*"
        r"<span[^>]*>—</span>\s*"
        r"<span[^>]*>designing</span>\s*"
        r"<span[^>]*>best-in-class</span>\s*"
        r"<span[^>]*>products</span>\s*"
        r"<span[^>]*>for</span>\s*"
        r"<span[^>]*>software</span>\s*"
        r"<span[^>]*>startups</span>"
        r"</h1>",
        r'\1David — Senior product designer for ambitious SaaS teams.</h1>',
        html,
        count=1,
        flags=re.S,
    )

    # Copy Email button
    html = html.replace(">View GitHub</p>", ">Copy Email</p>")
    html = html.replace(
        'data-framer-name="Default" data-highlight="true" tabindex="0" style="--border-bottom-width:1px;--border-color:rgb(228, 228, 228);',
        'data-framer-name="Default" data-highlight="true" data-copy-email="true" role="button" tabindex="0" style="cursor:pointer;--border-bottom-width:1px;--border-color:rgb(228, 228, 228);',
    )

    # Ensure profile stays ME.png
    html = re.sub(
        r"https://framerusercontent\.com/images/QHlwZ560EPklpzkg8TAUwoJfFuc\.png[^\"']*",
        "ME.png",
        html,
    )

    # Inject copy-email script once
    if "data-copy-email" in html and "navigator.clipboard" not in html:
        if "</body>" in html:
            html = html.replace("</body>", COPY_EMAIL_SCRIPT + "</body>", 1)
        else:
            html += COPY_EMAIL_SCRIPT

    HTML_PATH.write_text(html, encoding="utf-8")
    print(f"Fixed {HTML_PATH}")


if __name__ == "__main__":
    main()
