"""Build the static site from pages.json and the shared HTML template."""
import json
from datetime import date
from base64 import b64encode
from html import escape
from pathlib import Path
from string import Template

ROOT = Path(__file__).resolve().parent
EMAIL = "nswbyana@gmail.com"
SITE = ROOT / "website"


def navigation(pages, current):
    links = []
    for slug, page in pages.items():
        active = ' aria-current="page"' if slug == current else ''
        links.append(f'<a href="{slug}.html"{active}>{escape(page["label"])}</a>')
    return "\n        ".join(links)


def section(item):
    title = escape(item["title"])
    if "page" in item:
        title = f'<a href="{item["page"]}.html">{title}</a>'
    return f"""<section>
        <h2>{title}</h2>
        <p>{escape(item["text"])}</p>
      </section>"""


def main():
    pages = json.loads((ROOT / "pages.json").read_text(encoding="utf-8-sig"))
    template = Template((ROOT / "page.html").read_text(encoding="utf-8-sig"))
    logo = b64encode((SITE / "assets/byana.jpeg").read_bytes()).decode()
    for name, view in [("byana", "0 0 1600 900"), ("leopard", "687 104 135 169")]:
        svg = (ROOT / "logo.svg.tpl").read_text(encoding="utf-8-sig")
        (SITE / f"assets/{name}.svg").write_text(
            Template(svg).substitute(view=view, logo=logo), encoding="utf8"
        )
    for slug, page in pages.items():
        html = template.substitute(
            gallery=(ROOT / "gallery.html").read_text(encoding="utf8") if slug == "index" else "",
            label=escape(page["label"]),
            title=escape(page["title"]),
            year=date.today().year,
            email=EMAIL,
            intro=escape(page["intro"]).replace(
                "New South Wales, Australia", "<strong>New South Wales, Australia</strong>"
            ),
            navigation=navigation(pages, slug),
            sections="\n      ".join(map(section, page["sections"])),
            aside=Template((ROOT / "membership-summary.html").read_text(encoding="utf-8-sig")).substitute(email=EMAIL)
            if slug in ("index", "membership") else "",
        )
        (SITE / f"{slug}.html").write_text(html, encoding="utf-8-sig")


if __name__ == "__main__":
    main()



