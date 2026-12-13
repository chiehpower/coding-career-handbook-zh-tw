"""Split the EPUB edition of The Coding Career Handbook into one Markdown file per chapter.

Usage: uv run --with markdownify --with beautifulsoup4 scripts/epub_to_md.py <unzipped-epub-dir> <repo-root>
"""
import re
import shutil
import sys
from pathlib import Path

from bs4 import BeautifulSoup
from markdownify import MarkdownConverter

src, root = Path(sys.argv[1]), Path(sys.argv[2])
files = sorted((src / "EPUB/text").glob("ch*.xhtml"))

# Pass 1: chapter file -> output name, and every anchor id -> chapter file.
names, anchor_home, top_id = {}, {}, {}
soups = {}
for f in files:
    soup = BeautifulSoup(f.read_text(encoding="utf-8"), "html.parser")
    soups[f.name] = soup
    first = soup.body.find("section")
    slug = re.sub(r"^sec-", "", first["id"])
    names[f.name] = f"{int(f.stem[2:]):02d}-{slug}.md"
    top_id[f.name] = first["id"]
    for el in soup.body.find_all(id=True):
        anchor_home[el["id"]] = f.name


class Conv(MarkdownConverter):
    def convert_figcaption(self, el, text, *a, **k):
        text = text.strip()
        return f"\n\n*{text}*\n\n" if text else ""


def md(html):
    return Conv(heading_style="ATX", bullets="-", strong_em_symbol="*", escape_underscores=False,
                escape_asterisks=False, escape_misc=False).convert(html)


for f in files:
    soup = soups[f.name]
    body = soup.body
    for a in body.find_all("a", href=True):
        href = a["href"]
        m = re.match(r"(ch\d+\.xhtml)(?:#(.*))?$", href)
        if m:
            target, frag = m.group(1), m.group(2)
            a["href"] = names[target] + (f"#{frag}" if frag and frag != top_id[target] else "")
        elif href.startswith("#"):
            pass
    for img in body.find_all("img"):
        img["src"] = "../images/" + Path(img["src"]).name
        for attr in ("width", "height", "fetchpriority", "decoding"):
            img.attrs.pop(attr, None)
    # Stable anchors: headings get an explicit <a id> so links survive translation.
    for sec in body.find_all("section", id=True):
        h = sec.find(re.compile(r"^h[1-6]$"))
        if h is not None and sec["id"] != top_id[f.name]:
            marker = soup.new_tag("p")
            marker.string = f"@@ANCHOR:{sec['id']}@@"
            h.insert_before(marker)
    for sp in body.find_all("span", class_="header-section-number"):
        sp.string = sp.get_text().strip() + " "
    text = md(str(body))
    text = re.sub(r"@@ANCHOR:([^@]+)@@", r'<a id="\1"></a>', text)
    text = re.sub(r"[ \t]+\n", "\n", text)
    text = re.sub(r"\n{3,}", "\n\n", text).strip() + "\n"
    text = re.sub(r"^(#+) (\d[\d.]*)\s+", r"\1 \2 ", text, flags=re.M)
    (root / "en" / names[f.name]).write_text(text, encoding="utf-8")

for img in (src / "EPUB/media").iterdir():
    shutil.copy2(img, root / "images" / img.name)
print(len(files), "chapters written")
