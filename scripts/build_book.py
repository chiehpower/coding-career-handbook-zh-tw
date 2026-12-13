"""Build the Traditional Chinese EPUB and a print-ready HTML (for PDF) from zh-TW/*.md.

Usage:
    uv run --with markdown-it-py --with ebooklib scripts/build_book.py
    # then print dist/book.html to PDF with Chrome (see README)
"""
import html
import re
from pathlib import Path

from ebooklib import epub
from markdown_it import MarkdownIt

ROOT = Path(__file__).resolve().parent.parent
SRC, DIST, IMAGES = ROOT / "zh-TW", ROOT / "dist", ROOT / "images"
TITLE = "The Coding Career Handbook 繁體中文版"
SUBTITLE = "程式職涯手冊：從程式新手到資深工程師的指南、原則、策略與戰術"
AUTHOR = "Shawn “swyx” Wang"
NOTICE = (
    "<p>原著：<em>The Coding Career Handbook</em>，Shawn “swyx” Wang 著。"
    '原書見 <a href="https://learninpublic.org/">learninpublic.org</a>。</p>'
    "<p>本書為非官方繁體中文譯本，未經原作者審閱。譯文初稿由 AI 產生，尚未經過完整人工校對，"
    "內容有疑義時請以英文原文為準。</p>"
    '<p>原書文字與出版素材以 <a href="https://creativecommons.org/licenses/by/4.0/">CC BY 4.0</a> 授權，'
    "本譯本同樣以 CC BY 4.0 釋出；書中引用的第三方內容維持其原本的授權條款。</p>"
)
PARTS = [("", 1, 5), ("第一部：你的程式職涯", 6, 12), ("第二部：原則", 13, 24), ("第三部：策略", 25, 34),
         ("第四部：戰術", 35, 46), ("加碼章節：概念", 47, 50), ("附錄", 51, 51)]
CSS = """
body { font-family: "PingFang TC", "Noto Sans TC", "Noto Sans CJK TC", "Microsoft JhengHei", sans-serif;
       line-height: 1.75; text-align: justify; }
h1, h2, h3 { line-height: 1.35; text-align: left; }
h1 { font-size: 1.7em; margin: 1.2em 0 1em; }
h2 { font-size: 1.3em; margin-top: 1.8em; }
h3 { font-size: 1.1em; margin-top: 1.5em; }
p { margin: 0.8em 0; }
a { color: #1a5fb4; text-decoration: none; }
blockquote { margin: 1em 0; padding: 0.1em 1em; border-left: 4px solid #c0c0c0; color: #444; }
img { max-width: 100%; height: auto; display: block; margin: 1em auto; }
code { font-family: "SF Mono", Menlo, Consolas, monospace; font-size: 0.9em; background: #f3f3f3; padding: 0 0.2em; }
pre { background: #f3f3f3; padding: 0.8em; white-space: pre-wrap; word-break: break-all; font-size: 0.85em; }
pre code { background: none; padding: 0; }
li { margin: 0.3em 0; }
table { border-collapse: collapse; } td, th { border: 1px solid #bbb; padding: 0.3em 0.6em; }
"""
PRINT_CSS = CSS + """
@page { size: A4; margin: 22mm 20mm 24mm; @bottom-center { content: counter(page); font-size: 9pt; color: #666; } }
@page :first { @bottom-center { content: none; } }
html { font-size: 10.5pt; }
body { margin: 0; }
.chapter, .toc, .notice { break-before: page; }
h1, h2, h3 { break-after: avoid; }
img { max-height: 150mm; break-inside: avoid; }
blockquote, pre { break-inside: avoid; }
a { word-break: break-all; }
.cover { height: 250mm; display: flex; flex-direction: column; justify-content: center; text-align: center; }
.cover h1 { font-size: 2.6em; text-align: center; margin: 0 0 0.4em; }
.cover .sub { font-size: 1.2em; color: #444; } .cover .author { margin-top: 3em; font-size: 1.3em; }
.toc h2.part { font-size: 1.05em; margin: 1.4em 0 0.3em; } .toc ul { list-style: none; padding-left: 1em; margin: 0; }
.toc { text-align: left; } .toc li { margin: 0.25em 0; break-inside: avoid; } .toc > ul > li > a { font-weight: 600; }
.toc ul.sub { columns: 2; column-gap: 2em; font-size: 0.9em; margin: 0.1em 0 0.5em; } .toc ul.sub li { margin: 0.1em 0; }
.toc ul.sub a { color: #333; }
.bibliography { font-size: 0.8em; text-align: left; }
"""

md = MarkdownIt("commonmark", {"html": True, "xhtmlOut": True}).enable("table")
files = sorted(SRC.glob("*.md"))
stem = {f.name: f.stem for f in files}


def chapter_title(text):
    return re.sub(r"[*_`]", "", re.match(r"# (.+)", text).group(1)).strip()


def render(f, mode):
    """mode 'epub': links point at sibling .xhtml files; mode 'print': links point at in-page anchors."""
    text = f.read_text(encoding="utf-8")

    def link(m):
        name, frag = m.group(1), m.group(2)
        if mode == "epub":
            return f"]({stem[name]}.xhtml{'#' + frag if frag else ''})"
        return f"](#{frag if frag else 'ch-' + stem[name]})"

    text = re.sub(r"\]\((\d\d-[a-z0-9-]+\.md)(?:#([^)]+))?\)", link, text)
    if mode == "epub":
        text = text.replace("](../images/", "](images/")
    return md.render(text)


def build_epub():
    book = epub.EpubBook()
    book.set_identifier("coding-career-handbook-zh-tw")
    book.set_title(TITLE)
    book.set_language("zh-TW")
    book.add_author(AUTHOR)
    book.add_metadata("DC", "description", SUBTITLE)
    book.add_metadata("DC", "rights", "CC BY 4.0; third-party material keeps its original terms")
    book.add_metadata("DC", "source", "https://learninpublic.org/")
    css = epub.EpubItem(uid="style", file_name="style.css", media_type="text/css", content=CSS)
    book.add_item(css)
    cover = IMAGES / "file44.jpg"
    if cover.exists():
        book.set_cover("cover.jpg", cover.read_bytes())
    for img in sorted(IMAGES.iterdir()):
        media = {"jpg": "image/jpeg", "jpeg": "image/jpeg", "png": "image/png", "webp": "image/webp",
                 "svg": "image/svg+xml", "gif": "image/gif"}[img.suffix.lstrip(".").lower()]
        book.add_item(epub.EpubItem(file_name=f"images/{img.name}", media_type=media, content=img.read_bytes()))

    notice = epub.EpubHtml(title="關於這份譯本", file_name="notice.xhtml", lang="zh-TW")
    notice.content = f"<h1>{html.escape(TITLE)}</h1><p>{html.escape(SUBTITLE)}</p><p>{html.escape(AUTHOR)} 著</p>{NOTICE}"
    notice.add_item(css)
    book.add_item(notice)

    pages = {}
    for f in files:
        page = epub.EpubHtml(title=chapter_title(f.read_text(encoding="utf-8")), file_name=f"{f.stem}.xhtml", lang="zh-TW")
        page.content = render(f, "epub")
        page.add_item(css)
        book.add_item(page)
        pages[int(f.name[:2])] = page

    toc = [notice]
    for name, lo, hi in PARTS:
        group = [pages[i] for i in range(lo, hi + 1)]
        toc.extend(group) if not name else toc.append((epub.Section(name, href=group[0].file_name), group))
    book.toc = toc
    book.add_item(epub.EpubNcx())
    book.add_item(epub.EpubNav())
    book.spine = (["cover"] if cover.exists() else []) + [notice, "nav"] + [pages[i] for i in sorted(pages)]
    epub.write_epub(str(DIST / "the-coding-career-handbook-zh-TW.epub"), book)


def build_print_html():
    toc, body = [], []
    for name, lo, hi in PARTS:
        if name:
            toc.append(f'<h2 class="part">{html.escape(name)}</h2>')
        toc.append("<ul>")
        for f in files:
            if lo <= int(f.name[:2]) <= hi:
                title = chapter_title(f.read_text(encoding="utf-8"))
                toc.append(f'<li><a href="#ch-{f.stem}">{html.escape(title)}</a>')
                subs = [] if f.name.startswith("51-") else re.findall(
                    r'<a id="([^"]+)"></a>\n\n## (.+)', f.read_text(encoding="utf-8"))
                if subs:
                    toc.append('<ul class="sub">' + "".join(
                        f'<li><a href="#{i}">{html.escape(re.sub(r"[*_`]", "", s).strip())}</a></li>' for i, s in subs) + "</ul>")
                toc.append("</li>")
                extra = " bibliography" if f.name.startswith("51-") else ""
                body.append(f'<section class="chapter{extra}" id="ch-{f.stem}">{render(f, "print")}</section>')
        toc.append("</ul>")
    doc = f"""<!DOCTYPE html>
<html lang="zh-Hant-TW"><head><meta charset="utf-8"><title>{html.escape(TITLE)}</title>
<meta name="author" content="{html.escape(AUTHOR)}"><style>{PRINT_CSS}</style></head><body>
<section class="cover"><h1>The Coding Career Handbook</h1><div class="sub">繁體中文版</div>
<div class="sub">{html.escape(SUBTITLE)}</div><div class="author">{html.escape(AUTHOR)} 著</div></section>
<section class="notice"><h1>關於這份譯本</h1>{NOTICE}</section>
<section class="toc"><h1>目錄</h1>{''.join(toc)}</section>
{''.join(body)}
</body></html>"""
    (DIST / "book.html").write_text(doc, encoding="utf-8")


DIST.mkdir(exist_ok=True)
build_epub()
build_print_html()
print("wrote", *(p.name for p in sorted(DIST.iterdir())))
