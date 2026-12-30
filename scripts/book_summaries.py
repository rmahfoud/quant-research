#!/usr/bin/env python3
"""
Builds the site's pages that are not chapters: the Book Abstracts section,
docs/book-summaries/, and docs/about.html.

Sources are book_summaries/<slug>.md, one per book: YAML front matter, the
title, a subtitle line, a two-to-three-sentence blurb and the abstract. The
full summaries they are excerpted from live beside the book files in Phoenix's
references/ folder and are not published.

    book_summaries.py publish <summary.md>   excerpt a full summary, then render
    book_summaries.py render [--check]       rewrite the section, About and the index's widget
    book_summaries.py link-notes [--check]   link the notes' citations of summarized books

publish also runs link-notes: in every research note, a bibliography entry
("- **Author, ...**") whose author surname matches a summarized book and whose
cited title starts with that book's title gets a small book-icon link to
book-summaries/<slug>.html before its title. The link is relative; absolute_html_links.lua (PDF) and
epub_chapter.lua (e-book) point it at the published site. The notes it changes need a
re-render; it prints the command. `link-notes --check` exits non-zero while an
entry lacks its link; push_to_repo.sh runs it before mirroring.

The pages have the chapters' layout. Pandoc renders them with its default
template and the chapters' assets: the reading widget, the outline sidebar and
the abstract card. Unlike render_docs.sh this leaves out MathJax and
--embed-resources, which these pages do not need. The About page's text is
assets/about.md. `render` also copies assets/reading_widget.html into
docs/index.html, between reading-widget sentinels. `render --check` exits
non-zero when a page on disk differs from what render would write;
push_to_repo.sh runs it before mirroring.

Covers are docs/book-summaries/covers/<slug>.jpg, drawn from the book file by
the book-summary skill. Needs pandoc.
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
import tempfile
from concurrent.futures import ThreadPoolExecutor

from inject_seo import favicon_links

_QR_DIR = pathlib.Path(__file__).resolve().parent.parent
_SOURCE_DIR = _QR_DIR / "book_summaries"
_DOCS_DIR = _QR_DIR / "docs"
_OUT_DIR = _DOCS_DIR / "book-summaries"
_MAIN_INDEX = _DOCS_DIR / "index.html"
_ABOUT_PAGE = _DOCS_DIR / "about.html"
_ASSETS = _QR_DIR / "assets"
_READING_WIDGET = _ASSETS / "reading_widget.html"
_ABOUT_SOURCE = _ASSETS / "about.md"
_LAYOUT_ASSETS = ("reading_widget.html", "sidebar.html", "abstract.html")

_SITE_URL = "https://rmahfoud.github.io/quant-research/"
_SECTION = "book-summaries"
_SECTION_URL = f"{_SITE_URL}{_SECTION}/"
_SITE_NAME = "Quant Research"
_SECTION_NAME = "Book Abstracts"
_AUTHOR = "Robert Mahfoud"
_LICENSE_URL = "https://creativecommons.org/licenses/by/4.0/"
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
_FONTS_RE = re.compile(r"[ \t]*<link rel=\"preconnect\".*?rel=\"stylesheet\">\n", re.DOTALL)
_SUBTITLE_RE = re.compile(r"^### .*$", re.MULTILINE)
_MARKDOWN_SPECIAL_RE = re.compile(r"([\\`*_{}\[\]<>#$~^|@&])")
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
_ABOUT_DESCRIPTION = "How the Quant Research notes on quantitative finance were written, and the license and attribution for reusing them."

# On the reading widget's tokens, so the rules follow the theme control.
_CSS = """<style>
  .crumbs {
    margin-bottom: 1.5rem;
    color: var(--rdw-muted);
    font-size: 0.9em;
  }

  .crumbs p, .byline p { margin: 0; }

  .book-head {
    display: grid;
    grid-template-columns: 9rem 1fr;
    gap: 1.75rem;
    align-items: start;
  }

  .book-head h1 { margin-top: 0; }

  .entry {
    display: grid;
    grid-template-columns: 5.5rem 1fr;
    gap: 1.25rem;
    align-items: start;
    padding: 1.4rem 0;
    border-top: 1px solid var(--rdw-rule);
  }

  .entry h2 { margin: 0 0 0.2rem; }
  .entry h2 a, .entry h2 a:visited { color: inherit; text-decoration: none; }
  .entry h2 a:hover, .entry h2 a:focus-visible { color: var(--rdw-link); text-decoration: underline; }
  .entry p { margin: 0.5rem 0 0; }

  .cover {
    display: block;
    width: 100%;
    height: auto;
    border: 1px solid var(--rdw-rule);
    box-shadow: 0 2px 8px rgba(20, 24, 29, 0.12);
  }

  .byline { color: var(--rdw-muted); font-size: 0.95em; }
  .byline .buy { margin-left: 0.35rem; text-decoration: none; }
  .book-rights { color: var(--rdw-muted); font-size: 0.9em; }

  /* Below pandoc's narrow breakpoint the breadcrumb would sit under the sidebar's toggle. */
  @media (max-width: 600px) {
    .crumbs { margin-top: 44px; }
  }

  @media (max-width: 34rem) {
    .entry { grid-template-columns: 4.25rem 1fr; gap: 0.9rem; }
    .book-head { grid-template-columns: 6.5rem 1fr; gap: 1rem; }
  }
</style>"""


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


def _md(value: object) -> str:
    return _MARKDOWN_SPECIAL_RE.sub(r"\\\1", str(value))


def _raw(markup: str) -> str:
    return f"```{{=html}}\n{markup}\n```"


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


def _a(value: object) -> str:
    return html.escape(str(value), quote=True)


def _jsonld(payload: dict[str, object]) -> str:
    body = json.dumps(payload, ensure_ascii=False, indent=2).replace("</", "<\\/")
    return f'  <script type="application/ld+json">\n{body}\n  </script>'


def _page(
    body: list[str],
    *,
    title: str,
    description: str,
    canonical: str,
    image: str,
    og_type: str,
    jsonld: list[str],
    root: str = "",
) -> str:
    """A page in the chapters' layout, from markdown blocks; root is the relative path from the page to docs/."""
    image_card = "summary_large_image" if image.endswith("default.png") else "summary"
    head = [
        f'  <link rel="canonical" href="{_a(canonical)}">',
        *(f"  {link}" for link in favicon_links(root)),
        f'  <meta property="og:type" content="{og_type}">',
        f'  <meta property="og:site_name" content="{_a(_SITE_NAME)}">',
        f'  <meta property="og:title" content="{_a(title)}">',
        f'  <meta property="og:description" content="{_a(description)}">',
        f'  <meta property="og:url" content="{_a(canonical)}">',
        '  <meta property="og:locale" content="en_US">',
        f'  <meta property="og:image" content="{_a(image)}">',
        f'  <meta name="twitter:card" content="{image_card}">',
        f'  <meta name="twitter:title" content="{_a(title)}">',
        f'  <meta name="twitter:description" content="{_a(description)}">',
        f'  <meta name="twitter:image" content="{_a(image)}">',
        *jsonld,
        _CSS,
    ]
    sidebar = f'<qr-sidebar index="{root}index.html" about="{root}about.html"></qr-sidebar>'
    with tempfile.NamedTemporaryFile("w", suffix=".html", encoding="utf-8") as extra:
        extra.write("\n".join(head) + "\n")
        extra.flush()
        # The layout options match HTML_ARGS in render_docs.sh.
        result = subprocess.run(
            [
                "pandoc",
                "--from=markdown",
                "--to=html",
                "--standalone",
                "--toc",
                "--toc-depth=2",
                f"--include-in-header={extra.name}",
                *(f"--include-in-header={_ASSETS / name}" for name in _LAYOUT_ASSETS),
                *("-V", "maxwidth=64em", "-V", "margin-left=32px", "-V", "margin-right=32px"),
                *("-V", f"include-before={sidebar}"),
                *("-M", f"pagetitle={title}", "-M", f"description={description}"),
                *("-M", f"author-meta={_AUTHOR}", "-M", "lang=en"),
            ],
            input="\n\n".join(body) + "\n",
            capture_output=True,
            text=True,
            check=False,
        )
    if result.returncode:
        _fail(f"pandoc failed on {canonical}: {result.stderr}")
    return result.stdout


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
    body = [
        f"::: crumbs\n[{_SITE_NAME}](../index.html) › {_SECTION_NAME}\n:::",
        f"# {_SECTION_NAME}",
        "### Books on quantitative finance, portfolio management and trading",
        "---",
        "The books are in alphabetical order. Each entry states what the book covers. Its page gives the abstract: "
        "the book's main ideas, results and conclusions.",
    ]
    for b in books:
        page = f"{b['slug']}.html"
        body += [
            _raw(
                f'<div class="entry">\n<a href="{page}" tabindex="-1" aria-hidden="true">'
                f'<img class="cover" src="{_a(_cover_url(b, False))}" alt="" loading="lazy" width="88"></a>\n<div>'
            ),
            f"## [{_md(b['title'])}]({page}) {{#{b['slug']}}}",
            _raw(f'<div class="byline">{html.escape(f"{b['author']} · {b['year']}")}{_buy_link(b)}</div>'),
            *b["blurb"],
            f"[Abstract]({page})",
            _raw("</div>\n</div>"),
        ]
    body += ["---", "[Index](../index.html) · [About](../about.html)"]
    return _page(
        body,
        title=f"{_SECTION_NAME} — {_SITE_NAME}",
        description=_SECTION_DESCRIPTION,
        canonical=_SECTION_URL,
        image=f"{_SITE_URL}og/default.png",
        og_type="website",
        jsonld=jsonld,
        root="../",
    )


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
    byline = html.escape(f"{book['author']} · {book['publisher']}, {book['year']}")
    body = [
        f"::: crumbs\n[{_SITE_NAME}](../index.html) › [{_SECTION_NAME}](index.html)\n:::",
        _raw(
            f'<div class="book-head">\n<img class="cover" src="{_a(_cover_url(book, False))}" '
            f'alt="Cover of {_a(book["title"])}" width="144">\n<div>'
        ),
        f"# {_md(book['title'])}",
        *([f"### {_md(book['subtitle'])}"] if book.get("subtitle") else []),
        _raw(f'<div class="byline">{byline}{_buy_link(book)}</div>\n</div>\n</div>'),
        "---",
        _raw('<aside class="abstract">'),
        "# Abstract {#abstract}",
        *book["abstract"],
        _raw("</aside>"),
        f"::: book-rights\n*{_md(book['title'])}* is {_md(book['copyright'])}, published by {_md(book['publisher'])}. "
        "The cover image is shown to identify the book.\n:::",
        "---",
        f"[{_SECTION_NAME}](index.html) · [Index](../index.html) · [About](../about.html)",
    ]
    return _page(
        body,
        title=title,
        description=str(book["description"]),
        canonical=canonical,
        image=_cover_url(book, True),
        og_type="article",
        jsonld=jsonld,
        root="../",
    )


def _render_about() -> str:
    canonical = f"{_SITE_URL}{_ABOUT_PAGE.name}"
    title = f"About — {_SITE_NAME}"
    jsonld = _jsonld(
        {
            "@context": "https://schema.org",
            "@type": "AboutPage",
            "name": title,
            "description": _ABOUT_DESCRIPTION,
            "url": canonical,
            "inLanguage": "en",
            "isPartOf": {
                "@type": "WebSite",
                "name": _SITE_NAME,
                "url": _SITE_URL,
                "license": _LICENSE_URL,
                "author": {"@type": "Person", "name": _AUTHOR},
            },
        }
    )
    return _page(
        [_ABOUT_SOURCE.read_text(encoding="utf-8").strip(), "---", "[Index](index.html)"],
        title=title,
        description=_ABOUT_DESCRIPTION,
        canonical=canonical,
        image=f"{_SITE_URL}og/default.png",
        og_type="website",
        jsonld=[jsonld],
    )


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
    pages = {
        _MAIN_INDEX: _index_with_widget(),
        _ABOUT_PAGE: _render_about(),
        _OUT_DIR / "index.html": _render_index(books),
    }
    with ThreadPoolExecutor() as pool:
        pages.update(zip((_OUT_DIR / f"{b['slug']}.html" for b in books), pool.map(_render_book, books), strict=True))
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
        # Refresh the sitemap, which lists these pages.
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
    render = sub.add_parser("render", help="rewrite the section, the About page and the index's widget")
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
