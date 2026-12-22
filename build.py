"""Build the static site from pages.json and the shared HTML template."""
import json
from datetime import date
from base64 import b64encode
from html import escape
from pathlib import Path
from string import Template

ROOT = Path(__file__).resolve().parent
EMAIL = "nswbyana@gmail.com"
BASE = "https://jher6740.github.io/byana-website/"
INSTAGRAM = "https://www.instagram.com/byana_nsw/"
TIKTOK = "https://www.tiktok.com/@byana_nsw"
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
    resource = ""
    if "resource" in item:
        resource = f'<p><a href="{escape(item["resource"])}">{escape(item["link"])}</a></p>'
    return f"""<section>
        <h2>{title}</h2>
        <p>{escape(item["text"])}</p>{resource}
      </section>"""


def main():
    pages = json.loads((ROOT / "pages.json").read_text(encoding="utf-8-sig"))
    urls = {slug: BASE if slug == "index" else f"{BASE}{slug}.html" for slug in pages}
    entries = "".join(f"  <url><loc>{url}</loc></url>\n" for url in urls.values())
    (SITE / "sitemap.xml").write_text(
        '<urlset xmlns="http://www.sitemaps.org/schemas/sitemap/0.9">\n'
        + entries + "</urlset>\n", encoding="utf8"
    )
    organisation = {
        "@type": "Organization", "@id": BASE + "#byana", "name": "BYANA",
        "alternateName": "Bafuliiru Youth Association in New South Wales Australia",
        "url": BASE, "email": EMAIL, "logo": BASE + "assets/byana.jpeg",
        "sameAs": [INSTAGRAM, TIKTOK],
    }
    template = Template((ROOT / "page.html").read_text(encoding="utf-8-sig"))
    logo = b64encode((SITE / "assets/byana.jpeg").read_bytes()).decode()
    for name, view in [("byana", "0 0 1600 900"), ("leopard", "687 104 135 169")]:
        svg = (ROOT / "logo.svg.tpl").read_text(encoding="utf-8-sig")
        (SITE / f"assets/{name}.svg").write_text(
            Template(svg).substitute(view=view, logo=logo), encoding="utf8"
        )
    contacts = Template((ROOT / "contact-links.html").read_text(encoding="utf8")).substitute(
        email=EMAIL, instagram=INSTAGRAM, tiktok=TIKTOK
    )
    wordmark = '<img src="assets/byana.svg" width="1600" height="900" alt="BYANA — Ubuguma iriri misii">'
    join = (ROOT / "membership-summary.html").read_text(encoding="utf8")
    for slug, page in pages.items():
        contact = slug == "contact"
        sections = "\n      ".join(map(section, page["sections"]))
        html = template.substitute(
            feature=contacts if contact else wordmark,
            footer_links="" if contact else contacts,
            topics=f'<div class="wrap topics">{sections}</div>' if sections else "",
            gallery=(ROOT / "gallery.html").read_text(encoding="utf8") if slug == "index" else "",
            base=BASE, canonical=urls[slug],
            page_title=escape(page["page_title"]), description=escape(page["description"]),
            schema=json.dumps({
                "@context": "https://schema.org", "@type": "ContactPage" if contact else "WebPage",
                "url": urls[slug], "name": page["page_title"], "inLanguage": "en-AU",
                "description": page["description"], "publisher": organisation,
            }).replace("<", "\u003c"),
            title=escape(page["title"]),
            year=date.today().year,
            email=EMAIL,
            intro=escape(page["intro"]).replace(
                "New South Wales, Australia", "<strong>New South Wales, Australia</strong>"
            ),
            navigation=navigation(pages, slug),
            aside=join if slug in ("index", "membership") else "",
        )
        (SITE / f"{slug}.html").write_text(html, encoding="utf-8-sig")


if __name__ == "__main__":
    main()



