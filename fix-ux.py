#!/usr/bin/env python3
"""Fix logo marquee, hero alignment, and navbar section links."""

import re
from pathlib import Path

HTML_PATH = Path(__file__).parent / "index.html"

INJECT = """
<style id="david-ux-fixes">
  html { scroll-behavior: smooth; }
  #work, #about, #writing { scroll-margin-top: 96px; }
  .framer-83mkQ .framer-9jazw2 .framer-uc8658 h1,
  .framer-83mkQ .framer-uc8658 h1 {
    --framer-text-alignment: left !important;
    text-align: left !important;
  }
  .framer-83mkQ .framer-f7yr88 p,
  .framer-83mkQ .framer-1vx6i9x {
    --framer-text-alignment: left !important;
    text-align: left !important;
  }
</style>
<script>
(function () {
  /* Path-based nav → in-page sections (Framer routes are gone). */
  var pathMap = {
    "/work": "#work",
    "/about": "#about",
    "/writings": "#writing",
    "/writing": "#writing"
  };
  var path = location.pathname.replace(/\\/+$/, "") || "/";
  if (pathMap[path]) {
    history.replaceState(null, "", "/" + pathMap[path]);
  }

  function goHash() {
    var id = location.hash.slice(1);
    if (!id) return;
    var el = document.getElementById(id);
    if (el) el.scrollIntoView({ behavior: "smooth", block: "start" });
  }
  window.addEventListener("load", goHash);
  window.addEventListener("hashchange", goHash);

  /* Company logo marquee (was powered by Framer hydration). */
  function startMarquee() {
    var container = document.querySelector(".framer-8w14ek-container");
    if (!container) return;
    var ul = container.querySelector("ul");
    if (!ul || ul.dataset.marqueeInit) return;
    ul.dataset.marqueeInit = "1";

    var originals = Array.prototype.slice.call(ul.children);
    originals.forEach(function (li) {
      ul.appendChild(li.cloneNode(true));
    });

    ul.style.willChange = "transform";
    ul.style.gap = "48px";

    var x = 0;
    var speed = 0.45;
    function tick() {
      x -= speed;
      var half = ul.scrollWidth / 2;
      if (half > 0 && -x >= half) x += half;
      ul.style.transform = "translateX(" + x + "px)";
      requestAnimationFrame(tick);
    }
    requestAnimationFrame(tick);
  }
  if (document.readyState === "loading") {
    document.addEventListener("DOMContentLoaded", startMarquee);
  } else {
    startMarquee();
  }
})();
</script>
"""


def main() -> None:
    html = HTML_PATH.read_text(encoding="utf-8")

    # Hero headline: match status line (left-aligned in the 520px column)
    html = html.replace(
        'style="--framer-text-alignment:center;--framer-text-color:var(--token-26c63b69-4bb1-4e14-b49c-8f998df37298, rgb(25, 25, 25))">David — Senior product designer for ambitious SaaS teams.</h1>',
        'style="--framer-text-alignment:left;--framer-text-color:var(--token-26c63b69-4bb1-4e14-b49c-8f998df37298, rgb(25, 25, 25))">David — Senior product designer for ambitious SaaS teams.</h1>',
    )
    html = html.replace(
        "--framer-text-alignment:center;--framer-text-color:var(--token-26c63b69-4bb1-4e14-b49c-8f998df37298, rgb(25, 25, 25))\">David — Senior product designer",
        "--framer-text-alignment:left;--framer-text-color:var(--token-26c63b69-4bb1-4e14-b49c-8f998df37298, rgb(25, 25, 25))\">David — Senior product designer",
    )

    # Section anchors
    html = html.replace(
        '<div class="framer-pgb2qm" data-framer-name="Work">',
        '<div class="framer-pgb2qm" id="work" data-framer-name="Work">',
        1,
    )
    html = html.replace(
        '<div class="framer-w42isc" data-framer-name="About Me">',
        '<div class="framer-w42isc" id="about" data-framer-name="About Me">',
        1,
    )
    html = html.replace(
        '<div class="framer-16r5n9v" data-framer-name="Testimonials">',
        '<div class="framer-16r5n9v" id="writing" data-framer-name="Testimonials">',
        1,
    )

    # Nav + in-page links that pointed at missing Framer routes
    html = html.replace('href="./work"', 'href="#work"')
    html = html.replace('href="./about"', 'href="#about"')
    html = html.replace('href="./writings"', 'href="#writing"')
    html = html.replace('href="/work"', 'href="#work"')
    html = html.replace('href="/about"', 'href="#about"')
    html = html.replace('href="/writings"', 'href="#writing"')

    # Inject UX fixes once
    if 'id="david-ux-fixes"' not in html:
        if "</head>" in html:
            html = html.replace("</head>", INJECT + "</head>", 1)
        elif "</body>" in html:
            html = html.replace("</body>", INJECT + "</body>", 1)
        else:
            html += INJECT

    HTML_PATH.write_text(html, encoding="utf-8")
    print(f"Patched {HTML_PATH}")


if __name__ == "__main__":
    main()
