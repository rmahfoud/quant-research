#!/usr/bin/env python3
"""
Builds the Book Abstracts section of the site: docs/book-summaries/.

Sources are book_summaries/<slug>.md, one per book: YAML front matter, the
title, a subtitle line, a two-to-three-sentence blurb and the abstract. The
full summaries they are excerpted from live beside the book files in Phoenix's
references/ folder and are not published.

    book_summaries.py publish <summary.md>   excerpt a full summary, then render
    book_summaries.py render [--check]       rewrite index.html and every book page
    book_summaries.py link-notes [--check]   link the notes' citations of summarized books

publish also runs link-notes: in every research note, a bibliography entry
("- **Author, ...**") whose author surname matches a summarized book and whose
cited title starts with that book's title gets a small book-icon link to
book-summaries/<slug>.html before its title. The link is relative; absolute_html_links.lua (PDF) and
epub_chapter.lua (e-book) point it at the published site. The notes it changes need a
re-render; it prints the command. `link-notes --check` exits non-zero while an
entry lacks its link; push_to_repo.sh runs it before mirroring.

The pages take their stylesheet from the <style> block of docs/index.html, so a
restyle of the main index carries over on the next render. Every page, and
docs/index.html itself between reading-widget sentinels, embeds
assets/reading_widget.html, the documents' theme and text-size control. `render --check`
exits non-zero when a page on disk differs from what render would write;
push_to_repo.sh runs it before mirroring.

Covers are docs/book-summaries/covers/<slug>.jpg, drawn from the book file by
the book-summary skill. Stdlib only.
"""

from __future__ import annotations

import argparse
import hashlib
import html
import json
import pathlib
import re
import subprocess
import sys

from inject_seo import favicon_links

_QR_DIR = pathlib.Path(__file__).resolve().parent.parent
_SOURCE_DIR = _QR_DIR / "book_summaries"
_DOCS_DIR = _QR_DIR / "docs"
_OUT_DIR = _DOCS_DIR / "book-summaries"
_MAIN_INDEX = _DOCS_DIR / "index.html"
_READING_WIDGET = _QR_DIR / "assets" / "reading_widget.html"

_SITE_URL = "https://rmahfoud.github.io/quant-research/"
_SECTION = "book-summaries"
_SECTION_URL = f"{_SITE_URL}{_SECTION}/"
_REPO_URL = "https://github.com/rmahfoud/quant-research"
_SITE_NAME = "Quant Research"
_SECTION_NAME = "Book Abstracts"
_AUTHOR = "Robert Mahfoud"
_LICENSE_URL = "https://creativecommons.org/publicdomain/zero/1.0/"
_AFFILIATE_TAG = "quantresearch-20"

_REQUIRED = ("title", "author", "publisher", "year", "asin", "slug", "description", "copyright")
_PUBLISHED_FIELDS = (
    "title",
    "subtitle",
    "author",
    "publisher",
    "year",
    "isbn",
    "asin",
    "slug",
    "description",
    "copyright",
)

_FRONT_RE = re.compile(r"\A---\n(.*?)\n---\n", re.DOTALL)
_STYLE_RE = re.compile(r"<style>\n(.*?)\n[ \t]*</style>", re.DOTALL)
_FONTS_RE = re.compile(r"[ \t]*<link rel=\"preconnect\".*?rel=\"stylesheet\">\n", re.DOTALL)
_SUBTITLE_RE = re.compile(r"^### .*$", re.MULTILINE)
_LEADING_ARTICLE_RE = re.compile(r"^(the|a|an)\s+", re.IGNORECASE)
_BIB_ENTRY_RE = re.compile(r"^\s*[-*] \*\*(.+?)\*\* ")
_NOT_NOTES = {"AGENTS.md", "README.md"}
_NOTE_LINK_ICON = "\U0001f4d6"
_NOTE_LINK_RE = re.compile(r"\[\U0001f4d6\]\([^)]*\)\{\.book-summary\} ")
_CART_ICON = "\U0001f6d2"
_WIDGET_BEGIN = "  <!-- reading-widget:begin (copied from assets/reading_widget.html by scripts/book_summaries.py) -->"
_WIDGET_END = "  <!-- reading-widget:end -->"
_WIDGET_BLOCK_RE = re.compile(re.escape(_WIDGET_BEGIN) + r".*?" + re.escape(_WIDGET_END) + r"\n", re.DOTALL)

_SECTION_DESCRIPTION = (
    "Abstracts of books on quantitative finance, portfolio management and trading, "
    "with what each book covers and concludes."
)

_EXTRA_CSS = """
    /* book-summaries: added by scripts/book_summaries.py */
    .crumbs {
      font-size: 0.92rem;
      color: var(--muted);
      margin-bottom: 1.6rem;
    }

    .crumbs a,
    .title a,
    .byline a,
    .intro a {
      color: var(--accent);
      text-decoration: none;
    }

    .title a {
      color: var(--ink);
    }

    .crumbs a:hover,
    .crumbs a:focus-visible,
    .title a:hover,
    .title a:focus-visible,
    .intro a:hover,
    .intro a:focus-visible {
      color: var(--accent-hover);
      text-decoration: underline;
      text-underline-offset: 3px;
    }

    .entry {
      display: grid;
      grid-template-columns: 5.5rem 1fr;
      gap: 1.15rem;
      align-items: start;
    }

    .entry .thumb img,
    .book-head .cover {
      display: block;
      width: 100%;
      height: auto;
      border: 1px solid var(--line);
      box-shadow: 0 2px 8px rgba(26, 35, 50, 0.12);
    }

    .byline {
      color: var(--muted);
      font-size: 0.95rem;
      margin-bottom: 0.45rem;
    }

    .book-head {
      display: grid;
      grid-template-columns: 9rem 1fr;
      gap: 1.5rem;
      align-items: start;
      margin-bottom: 2.25rem;
    }

    .book-head h1 {
      font-size: clamp(2rem, 5.5vw, 2.6rem);
      margin-bottom: 0.4rem;
    }

    .book-head .subtitle {
      font-family: "Instrument Serif", Georgia, serif;
      font-size: 1.3rem;
      color: var(--muted);
      margin-bottom: 0.6rem;
      max-width: none;
    }

    .byline .buy {
      margin-left: 0.35rem;
      text-decoration: none;
    }

    .abstract {
      border-top: 1px solid var(--line);
      padding-top: 1.4rem;
      animation: rise 0.7s ease-out 0.12s both;
    }

    .abstract h2 {
      font-family: "Instrument Serif", Georgia, serif;
      font-weight: 400;
      font-size: 1.55rem;
      margin-bottom: 0.7rem;
    }

    .abstract p {
      margin-bottom: 0.95rem;
      font-size: 1.05rem;
    }

    footer p + p {
      margin-top: 0.6rem;
    }

    @media (max-width: 34rem) {
      .entry { grid-template-columns: 4.25rem 1fr; gap: 0.9rem; }
      .book-head { grid-template-columns: 6.5rem 1fr; gap: 1rem; }
    }"""


def _fail(message: str) -> None:
    sys.exit(f"book_summaries.py: {message}")


def _parse_front(text: str, path: pathlib.Path) -> tuple[dict[str, str], str]:
    match = _FRONT_RE.match(text)
    if not match:
        _fail(f"{path}: no YAML front matter")
    meta = {}
    for line in match.group(1).splitlines():
        if not line.strip() or line.lstrip().startswith("#"):
            continue
        key, sep, value = line.partition(":")
        if not sep:
            _fail(f"{path}: cannot parse front-matter line {line!r}")
        value = value.strip()
        if len(value) >= 2 and value[0] == value[-1] and value[0] in "\"'":
            value = value[1:-1].replace('\\"', '"')
        meta[key.strip()] = value
    missing = [k for k in _REQUIRED if not meta.get(k)]
    if missing:
        _fail(f"{path}: front matter lacks {', '.join(missing)}")
    if not re.fullmatch(r"[a-z0-9_]+", meta["slug"]):
        _fail(f"{path}: slug must be snake_case ASCII")
    return meta, text[match.end() :]


def _paragraphs(block: str) -> list[str]:
    return [" ".join(p.split()) for p in re.split(r"\n\s*\n", block.strip()) if p.strip()]


def _split_body(body: str, path: pathlib.Path) -> tuple[list[str], list[str]]:
    """(blurb, abstract) paragraphs: blurb between the ### line and the first rule, abstract under ## Abstract."""
    subtitle = _SUBTITLE_RE.search(body)
    if not subtitle:
        _fail(f"{path}: no ### subtitle line under the title")
    rest = body[subtitle.end() :]
    blurb_block, rule, _ = rest.partition("\n---\n")
    if not rule:
        _fail(f"{path}: no --- rule after the blurb")
    abstract = re.search(r"^## Abstract\b.*?$\n(.*?)(?=^## |^---\s*$|\Z)", body, re.MULTILINE | re.DOTALL)
    if not abstract:
        _fail(f"{path}: no ## Abstract section")
    blurb, paragraphs = _paragraphs(blurb_block), _paragraphs(abstract.group(1))
    if not blurb or not paragraphs:
        _fail(f"{path}: empty blurb or abstract")
    return blurb, paragraphs


def _inline(text: str) -> str:
    out = html.escape(text, quote=False)
    out = re.sub(r"\*\*(.+?)\*\*", r"<strong>\1</strong>", out)
    out = re.sub(r"(?<![\w*])\*(?!\s)(.+?)(?<!\s)\*(?![\w*])", r"<em>\1</em>", out)
    out = re.sub(r"(?<!\w)_(?!\s)(.+?)(?<!\s)_(?!\w)", r"<em>\1</em>", out)
    out = re.sub(r"\[([^\]]+)\]\((https?://[^)\s]+)\)\{[^}]*\}|\[([^\]]+)\]\((https?://[^)\s]+)\)", _link, out)
    return out.replace("\\$", "$").replace("\\%", "%")


def _link(match: re.Match[str]) -> str:
    label, url = (match.group(1), match.group(2)) if match.group(1) else (match.group(3), match.group(4))
    return f'<a href="{url}" target="_blank" rel="noopener">{label}</a>'


def _publish(summary: pathlib.Path) -> pathlib.Path:
    text = summary.read_text(encoding="utf-8")
    meta, body = _parse_front(text, summary)
    blurb, abstract = _split_body(body, summary)
    title_line = re.search(r"^# .*$", body, re.MULTILINE)
    subtitle_line = _SUBTITLE_RE.search(body)
    lines = ["---"]
    for key in _PUBLISHED_FIELDS:
        if meta.get(key):
            lines.append(f"{key}: {json.dumps(meta[key], ensure_ascii=False)}")
    lines += [
        "---",
        "",
        title_line.group(0) if title_line else f"# {meta['title']}",
        "",
        subtitle_line.group(0),
        "",
        "\n\n".join(blurb),
        "",
        "---",
        "",
        "## Abstract",
        "",
        "\n\n".join(abstract),
        "",
    ]
    _SOURCE_DIR.mkdir(exist_ok=True)
    out = _SOURCE_DIR / f"{meta['slug']}.md"
    out.write_text("\n".join(lines), encoding="utf-8")
    print(f"excerpt: {out.relative_to(_QR_DIR.parent)}")
    return out


def load_books() -> list[dict[str, object]]:
    books = []
    for path in sorted(_SOURCE_DIR.glob("*.md")):
        meta, body = _parse_front(path.read_text(encoding="utf-8"), path)
        if meta["slug"] != path.stem:
            _fail(f"{path}: slug {meta['slug']!r} does not match the file name")
        blurb, abstract = _split_body(body, path)
        books.append({**meta, "blurb": blurb, "abstract": abstract})
    return sorted(books, key=lambda b: _LEADING_ARTICLE_RE.sub("", str(b["title"])).casefold())


def _norm(text: str) -> str:
    return re.sub(r"[^a-z0-9]+", " ", text.replace("\u2019", "'").casefold()).strip()


def _surname(author: str) -> str:
    first = re.split(r",| and ", author)[0].strip()
    return _norm(first.split()[-1])


def _link_notes(books: list[dict[str, object]], check: bool) -> list[pathlib.Path]:
    """Put a link to the book's page before the title of every bibliography entry of a summarized book."""
    changed = []
    for note in sorted(_QR_DIR.glob("*.md")):
        if note.name in _NOT_NOTES:
            continue
        lines = note.read_text(encoding="utf-8").split("\n")
        edited = False
        for i, line in enumerate(lines):
            bold = _BIB_ENTRY_RE.match(line)
            if not bold:
                continue
            for book in books:
                url = f"{_SECTION}/{book['slug']}.html"
                if f"]({url}" in line or _surname(str(book["author"])) not in _norm(bold.group(1)):
                    continue
                cited = _norm(_NOTE_LINK_RE.sub("", line[bold.end() :]))
                if not f"{cited} ".startswith(f"{_norm(str(book['title']))} "):
                    continue
                link = f'[{_NOTE_LINK_ICON}]({url} "Book abstract"){{.book-summary}} '
                lines[i] = line[: bold.end()] + link + line[bold.end() :]
                edited = True
        if edited:
            changed.append(note)
            if not check:
                note.write_text("\n".join(lines), encoding="utf-8")
    for note in changed:
        print(f"{'unlinked' if check else 'linked'}: {note.relative_to(_QR_DIR.parent)}", flush=True)
    if changed and not check:
        names = " ".join(n.stem for n in changed)
        print(f"re-render: for d in {names}; do ./scripts/render_docs.sh $d; done", flush=True)
    return changed


def _buy_link(book: dict[str, object]) -> str:
    return (
        f'<a class="buy" href="{_a(amazon_url(book))}" target="_blank" rel="sponsored noopener" '
        f'title="Find on Amazon" aria-label="Find {_a(book["title"])} on Amazon">{_CART_ICON}</a>'
    )


def amazon_url(book: dict[str, object]) -> str:
    return f"https://www.amazon.com/dp/{book['asin']}?tag={_AFFILIATE_TAG}"


def _cover(book: dict[str, object]) -> pathlib.Path:
    return _OUT_DIR / "covers" / f"{book['slug']}.jpg"


def _cover_url(book: dict[str, object], absolute: bool) -> str:
    path = _cover(book)
    version = hashlib.sha256(path.read_bytes()).hexdigest()[:10] if path.exists() else "missing"
    return f"{_SECTION_URL if absolute else ''}covers/{book['slug']}.jpg?v={version}"


def _shared_head() -> tuple[str, str, str]:
    """(font links, stylesheet, reading widget): the index's styling and the documents' widget, so changes carry over."""
    index = _WIDGET_BLOCK_RE.sub("", _MAIN_INDEX.read_text(encoding="utf-8"))
    style = _STYLE_RE.search(index)
    fonts = _FONTS_RE.search(index)
    if not style or not fonts:
        _fail(f"{_MAIN_INDEX}: cannot find the <style> block or the font links")
    widget = _READING_WIDGET.read_text(encoding="utf-8").strip()
    return fonts.group(0).rstrip("\n"), style.group(1) + "\n" + _EXTRA_CSS, widget


def _a(value: object) -> str:
    return html.escape(str(value), quote=True)


def _jsonld(payload: dict[str, object]) -> str:
    body = json.dumps(payload, ensure_ascii=False, indent=2).replace("</", "<\\/")
    return f'  <script type="application/ld+json">\n{body}\n  </script>'


def _head(*, title: str, description: str, canonical: str, image: str | None, og_type: str, jsonld: list[str]) -> str:
    fonts, style, widget = _shared_head()
    image_card = "summary_large_image" if image and image.endswith("default.png") else "summary"
    lines = [
        "<!DOCTYPE html>",
        '<html lang="en">',
        "<head>",
        '  <meta charset="utf-8">',
        '  <meta name="viewport" content="width=device-width, initial-scale=1">',
        f"  <title>{html.escape(title)}</title>",
        f'  <meta name="description" content="{_a(description)}">',
        f'  <link rel="canonical" href="{_a(canonical)}">',
        *(f"  {link}" for link in favicon_links("../")),
        f'  <meta name="author" content="{_a(_AUTHOR)}">',
        f'  <meta property="og:type" content="{og_type}">',
        f'  <meta property="og:site_name" content="{_a(_SITE_NAME)}">',
        f'  <meta property="og:title" content="{_a(title)}">',
        f'  <meta property="og:description" content="{_a(description)}">',
        f'  <meta property="og:url" content="{_a(canonical)}">',
        '  <meta property="og:locale" content="en_US">',
        f'  <meta name="twitter:card" content="{image_card}">',
        f'  <meta name="twitter:title" content="{_a(title)}">',
        f'  <meta name="twitter:description" content="{_a(description)}">',
    ]
    if image:
        lines += [
            f'  <meta property="og:image" content="{_a(image)}">',
            f'  <meta name="twitter:image" content="{_a(image)}">',
        ]
    lines += jsonld
    lines += [fonts, widget, "  <style>", style, "  </style>", "</head>"]
    return "\n".join(lines)


def _footer(extra: list[str], links: list[tuple[str, str]]) -> str:
    nav = " · ".join(f'<a href="{_a(href)}">{html.escape(label)}</a>' for label, href in links)
    paragraphs = [
        "These abstracts were generated in whole or in part with the help of a large language model. "
        "The abstract text is dedicated to the public domain under the "
        f'<a href="{_LICENSE_URL}">CC0 1.0 Universal Public Domain Dedication</a>.',
        *extra,
        nav,
    ]
    return "    <footer>\n" + "\n".join(f"      <p>{p}</p>" for p in paragraphs) + "\n    </footer>"


def _render_index(books: list[dict[str, object]]) -> str:
    items = [
        {
            "@type": "ListItem",
            "position": i,
            "name": b["title"],
            "url": f"{_SECTION_URL}{b['slug']}.html",
        }
        for i, b in enumerate(books, 1)
    ]
    jsonld = [
        _jsonld(
            {
                "@context": "https://schema.org",
                "@type": "CollectionPage",
                "name": f"{_SECTION_NAME} — {_SITE_NAME}",
                "description": _SECTION_DESCRIPTION,
                "url": _SECTION_URL,
                "inLanguage": "en",
                "isPartOf": {"@type": "WebSite", "name": _SITE_NAME, "url": _SITE_URL},
                "mainEntity": {"@type": "ItemList", "numberOfItems": len(books), "itemListElement": items},
            }
        )
    ]
    head = _head(
        title=f"{_SECTION_NAME} — {_SITE_NAME}",
        description=_SECTION_DESCRIPTION,
        canonical=_SECTION_URL,
        image=f"{_SITE_URL}og/default.png",
        og_type="website",
        jsonld=jsonld,
    )
    entries = []
    for b in books:
        page = f"{b['slug']}.html"
        entries.append(
            "\n".join(
                [
                    '      <article class="doc entry">',
                    f'        <a class="thumb" href="{page}" tabindex="-1" aria-hidden="true">'
                    f'<img src="{_a(_cover_url(b, False))}" alt="" loading="lazy" width="88"></a>',
                    "        <div>",
                    f'          <div class="title"><a href="{page}">{html.escape(str(b["title"]))}</a></div>',
                    f'          <div class="byline">{html.escape(str(b["author"]))} · {html.escape(str(b["year"]))}'
                    f"{_buy_link(b)}</div>",
                    f'          <p class="desc">{_inline(" ".join(b["blurb"]))}</p>',
                    '          <div class="formats">',
                    f'            <a href="{page}">Abstract</a>',
                    "          </div>",
                    "        </div>",
                    "      </article>",
                ]
            )
        )
    listing = "\n".join(entries) if entries else '      <p class="desc">No book abstracts yet.</p>'
    body = [
        "<body>",
        "  <main>",
        "    <header>",
        f'      <div class="crumbs"><a href="../index.html">{_SITE_NAME}</a> › {_SECTION_NAME}</div>',
        f"      <h1>{_SECTION_NAME}</h1>",
        '      <p class="intro">',
        "        Abstracts of books on quantitative finance, portfolio management and trading,",
        "        in alphabetical order. Each entry states what the book covers; its page gives",
        "        the abstract: the book's main ideas, results and conclusions.",
        f'        The research notes are in the <a href="../index.html">{_SITE_NAME} index</a>.',
        "      </p>",
        "    </header>",
        "",
        f'    <nav aria-label="{_SECTION_NAME}">',
        listing,
        "    </nav>",
        "",
        _footer([], [(f"{_SITE_NAME} index", "../index.html"), ("Source", _REPO_URL)]),
        "  </main>",
        "</body>",
        "</html>",
        "",
    ]
    return head + "\n" + "\n".join(body)


def _render_book(book: dict[str, object]) -> str:
    canonical = f"{_SECTION_URL}{book['slug']}.html"
    title = f"{book['title']} — {_SECTION_NAME}"
    about: dict[str, object] = {
        "@type": "Book",
        "name": book["title"],
        "author": {"@type": "Person", "name": book["author"]},
        "publisher": {"@type": "Organization", "name": book["publisher"]},
        "datePublished": str(book["year"]),
        "image": _cover_url(book, True),
    }
    if book.get("isbn"):
        about["isbn"] = book["isbn"]
    jsonld = [
        _jsonld(
            {
                "@context": "https://schema.org",
                "@type": "WebPage",
                "name": title,
                "description": book["description"],
                "url": canonical,
                "inLanguage": "en",
                "license": _LICENSE_URL,
                "author": {"@type": "Person", "name": _AUTHOR},
                "about": about,
            }
        ),
        _jsonld(
            {
                "@context": "https://schema.org",
                "@type": "BreadcrumbList",
                "itemListElement": [
                    {"@type": "ListItem", "position": 1, "name": _SITE_NAME, "item": _SITE_URL},
                    {"@type": "ListItem", "position": 2, "name": _SECTION_NAME, "item": _SECTION_URL},
                    {"@type": "ListItem", "position": 3, "name": book["title"], "item": canonical},
                ],
            }
        ),
    ]
    head = _head(
        title=title,
        description=str(book["description"]),
        canonical=canonical,
        image=_cover_url(book, True),
        og_type="article",
        jsonld=jsonld,
    )
    subtitle = f'        <p class="subtitle">{html.escape(str(book["subtitle"]))}</p>' if book.get("subtitle") else ""
    abstract = "\n".join(f"      <p>{_inline(p)}</p>" for p in book["abstract"])
    copyright_line = (
        f"<em>{html.escape(str(book['title']))}</em> is {html.escape(str(book['copyright']))}, "
        f"published by {html.escape(str(book['publisher']))}. The cover image is shown to identify the book."
    )
    body = [
        "<body>",
        "  <main>",
        f'    <div class="crumbs"><a href="../index.html">{_SITE_NAME}</a> › '
        f'<a href="index.html">{_SECTION_NAME}</a></div>',
        '    <header class="book-head">',
        f'      <img class="cover" src="{_a(_cover_url(book, False))}" alt="Cover of {_a(book["title"])}" width="144">',
        "      <div>",
        f"        <h1>{html.escape(str(book['title']))}</h1>",
        *([subtitle] if subtitle else []),
        f'        <p class="byline">{html.escape(str(book["author"]))} · '
        f"{html.escape(str(book['publisher']))}, {html.escape(str(book['year']))}{_buy_link(book)}</p>",
        "      </div>",
        "    </header>",
        "",
        '    <section class="abstract" aria-labelledby="abstract">',
        '      <h2 id="abstract">Abstract</h2>',
        abstract,
        "    </section>",
        "",
        _footer(
            [copyright_line],
            [(_SECTION_NAME, "index.html"), (f"{_SITE_NAME} index", "../index.html"), ("Source", _REPO_URL)],
        ),
        "  </main>",
        "</body>",
        "</html>",
        "",
    ]
    return head + "\n" + "\n".join(body)


def _index_with_widget() -> str:
    """docs/index.html with the documents' reading widget copied in before its font links."""
    index = _MAIN_INDEX.read_text(encoding="utf-8")
    block = f"{_WIDGET_BEGIN}\n{_READING_WIDGET.read_text(encoding='utf-8').strip()}\n{_WIDGET_END}\n"
    if _WIDGET_BLOCK_RE.search(index):
        return _WIDGET_BLOCK_RE.sub(lambda _: block, index)
    fonts = _FONTS_RE.search(index)
    if not fonts:
        _fail(f"{_MAIN_INDEX}: cannot find the font links")
    return index[: fonts.start()] + block + index[fonts.start() :]


def _render(check: bool) -> int:
    books = load_books()
    pages = {_MAIN_INDEX: _index_with_widget(), _OUT_DIR / "index.html": _render_index(books)}
    pages.update({_OUT_DIR / f"{b['slug']}.html": _render_book(b) for b in books})
    stale = []
    for book in books:
        if not _cover(book).exists():
            print(f"! no cover: {_cover(book).relative_to(_QR_DIR)}", file=sys.stderr)
    expected = set(pages)
    orphans = [p for p in _OUT_DIR.glob("*.html") if p not in expected]
    for path, markup in pages.items():
        if path.exists() and path.read_text(encoding="utf-8") == markup:
            continue
        stale.append(path)
        if not check:
            path.parent.mkdir(parents=True, exist_ok=True)
            path.write_text(markup, encoding="utf-8")
    if check:
        for path in stale + orphans:
            print(f"✗ stale: {path.relative_to(_QR_DIR)}", file=sys.stderr)
        if stale or orphans:
            print("  run: python3 quant-research/scripts/book_summaries.py render", file=sys.stderr)
        return 1 if stale or orphans else 0
    for path in orphans:
        path.unlink()
        print(f"removed {path.relative_to(_QR_DIR)}")
    print(f"✅ book abstracts: {len(books)} book(s), {len(stale)} page(s) rewritten", flush=True)
    if stale or orphans:
        # Refresh the sitemap, which lists the section's pages.
        subprocess.run(
            [
                sys.executable,
                str(_QR_DIR / "scripts" / "inject_seo.py"),
                str(_DOCS_DIR),
                "--site-url",
                _SITE_URL,
                "--repo-root",
                str(_QR_DIR.parent),
            ],
            check=True,
        )
    return 0


def main() -> int:
    parser = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    sub = parser.add_subparsers(dest="command", required=True)
    publish = sub.add_parser("publish", help="excerpt a full summary into book_summaries/, then render")
    publish.add_argument("summary", type=pathlib.Path)
    render = sub.add_parser("render", help="rewrite the index and every book page")
    render.add_argument("--check", action="store_true", help="exit non-zero if any page is stale; write nothing")
    link = sub.add_parser("link-notes", help="link the notes' bibliography entries of summarized books to their pages")
    link.add_argument("--check", action="store_true", help="exit non-zero if an entry lacks its link; write nothing")
    args = parser.parse_args()

    if args.command == "publish":
        _publish(args.summary)
        status = _render(check=False)
        _link_notes(load_books(), check=False)
        return status
    if args.command == "link-notes":
        return 1 if _link_notes(load_books(), check=args.check) and args.check else 0
    return _render(check=args.check)


if __name__ == "__main__":
    sys.exit(main())
