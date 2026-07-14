#!/usr/bin/env python3
"""build_site.py — stdlib-only single-file HTML generator for the Lloyd
Mathematics & Science Encyclopedia.

Renders the markdown corpus (TAXONOMY.md, NOMENCLATURE.md, GLOSSARY.md,
branch-ledger.md, subjects/*.md) into ONE self-contained HTML file with a
sidebar nav, status badges, in-page cross-link anchors, and client-side
KaTeX math rendering (CDN). No third-party imports — Python standard
library only.

Usage:
    python3 tools/build_site.py            # writes site/index.html
"""
from __future__ import annotations

import html
import re
import sys
from pathlib import Path

# ---------------------------------------------------------------------------
# Constants
# ---------------------------------------------------------------------------

STATUS_VALUES = (
    "machine-verified",
    "proved",
    "demonstrated",
    "conjectured",
    "refuted",
    "open",
)

KATEX_VERSION = "0.16.9"
KATEX_CSS = f"https://cdn.jsdelivr.net/npm/katex@{KATEX_VERSION}/dist/katex.min.css"
KATEX_JS = f"https://cdn.jsdelivr.net/npm/katex@{KATEX_VERSION}/dist/katex.min.js"
KATEX_AUTORENDER_JS = (
    f"https://cdn.jsdelivr.net/npm/katex@{KATEX_VERSION}"
    "/dist/contrib/auto-render.min.js"
)

TOP_DOCS = [
    ("INDEX.md", "A–Z Index"),
    ("INVENTORY.md", "Inventory (master)"),
    ("TAXONOMY.md", "Taxonomy"),
    ("NOMENCLATURE.md", "Nomenclature"),
    ("GLOSSARY.md", "Glossary"),
    ("branch-ledger.md", "Open Problems"),
    ("evidence-index.md", "Evidence Index"),
    ("audit/manifest.md", "Completeness Manifest"),
    ("gaps-handoff.md", "Gaps Handoff"),
    ("README.md", "About"),
]

# ---------------------------------------------------------------------------
# Math-span protection
#
# The markdown->HTML converter must not mangle the contents of $...$ / $$...$$
# spans (e.g. escaping underscores as italics, or HTML-escaping in a way that
# breaks KaTeX). We pull math spans out into placeholders before running the
# rest of the converter, then splice the (HTML-escaped, otherwise untouched)
# LaTeX back in at the end.
# ---------------------------------------------------------------------------

_MATH_SPAN_RE = re.compile(
    r"(?P<dollar2>\$\$.+?\$\$)|(?P<dollar1>\$[^\n$]+?\$)",
    re.DOTALL,
)


def _extract_math_spans(text: str) -> tuple[str, list[str]]:
    """Replace $...$ / $$...$$ spans with placeholders; return (text, spans)."""
    spans: list[str] = []

    def _replace(m: re.Match) -> str:
        spans.append(m.group(0))
        return f"\x00MATHSPAN{len(spans) - 1}\x00"

    return _MATH_SPAN_RE.sub(_replace, text), spans


def _restore_math_spans(text: str, spans: list[str]) -> str:
    for i, span in enumerate(spans):
        # Escape HTML inside the math span itself (LaTeX may contain < > &)
        # but keep the literal $ delimiters intact for KaTeX auto-render.
        text = text.replace(f"\x00MATHSPAN{i}\x00", html.escape(span, quote=False))
    return text


# ---------------------------------------------------------------------------
# Cross-link / entry-id handling
#
# Entry ids (E-014), branch ids (B-003), nomenclature rows (N-014), gap ids
# (G-014), and verification-followup ids (VF-003) become in-page anchors
# when they appear as headings, and in-page links wherever they are
# referenced in prose (e.g. a "Connections." line).
# ---------------------------------------------------------------------------

_ID_RE = re.compile(r"\b((?:E|B|N|G|VF)-\d+)\b")

# Already-formed <code>...</code> and <a ...>...</a> spans that _linkify_ids
# runs over (because it's called after _inline_markdown) must be skipped, or
# an id inside inline code or already inside a link gets wrapped a second
# time — nested anchors / anchors inside code.
_PROTECTED_SPAN_RE = re.compile(r"<code>.*?</code>|<a\b[^>]*>.*?</a>", re.DOTALL)


def _linkify_ids(escaped_text: str) -> str:
    """Turn bare entry/branch/etc ids into anchor links.

    Must run on text that has ALREADY been HTML-escaped (so we don't
    re-escape or double-process markup). Ids that already sit inside a
    <code>...</code> span or an <a ...>...</a> span (text or href) are left
    alone so we don't produce nested anchors or anchors inside code.
    """

    def _linkify_plain(segment: str) -> str:
        return _ID_RE.sub(lambda m: f'<a href="#{m.group(1)}">{m.group(1)}</a>', segment)

    out: list[str] = []
    last = 0
    for m in _PROTECTED_SPAN_RE.finditer(escaped_text):
        out.append(_linkify_plain(escaped_text[last:m.start()]))
        out.append(m.group(0))
        last = m.end()
    out.append(_linkify_plain(escaped_text[last:]))
    return "".join(out)


# ---------------------------------------------------------------------------
# Status badge handling
# ---------------------------------------------------------------------------

_STATUS_LINE_RE = re.compile(
    r"^\*\*Status\.\*\*\s*(" + "|".join(re.escape(s) for s in STATUS_VALUES) + r")\s*$",
    re.MULTILINE,
)

# Spec §3 entries lay out fields ("**Standard name.** ...", "**Corpus
# alias.** ...", "**Precise statement.** ...", etc.) as consecutive lines
# with no blank line between them. Each such line must become its own
# block instead of being merged into one paragraph by the gather loop.
_FIELD_LABEL_RE = re.compile(r"^\*\*[^*]+\*\*")


def _badge_span(status: str) -> str:
    return f'<span class="badge badge-{status}">{status}</span>'


# ---------------------------------------------------------------------------
# Minimal stdlib markdown -> HTML converter
#
# Supports: headings (# .. ######), bold (**x**), italic (*x* / _x_),
# unordered/ordered lists, links ([text](url)), inline code (`x`), fenced
# code blocks (```), tables (GFM pipe tables), and paragraphs. LaTeX math
# spans are protected before conversion and restored after. HTML is escaped
# on all text nodes.
# ---------------------------------------------------------------------------

_HEADING_RE = re.compile(r"^(#{1,6})\s+(.*)$")
_FENCE_RE = re.compile(r"^```(\w*)\s*$")
_UL_ITEM_RE = re.compile(r"^(\s*)[-*]\s+(.*)$")
_OL_ITEM_RE = re.compile(r"^(\s*)\d+\.\s+(.*)$")
_TABLE_ROW_RE = re.compile(r"^\s*\|(.+)\|\s*$")
_TABLE_SEP_RE = re.compile(r"^\s*\|?[\s:|-]+\|?\s*$")


def _slugify(text: str) -> str:
    text = re.sub(r"[^\w\s-]", "", text).strip().lower()
    return re.sub(r"[\s_]+", "-", text)


def _escape_attr_quotes(url: str) -> str:
    """Escape quote characters in an already-HTML-escaped string so it is
    safe to splice into a double-quoted HTML attribute value. The input has
    already been through html.escape(quote=False) as part of the whole-text
    escaping pass, so &, <, > are already entities; only " and ' (which
    quote=False leaves alone) can break out of the attribute here."""
    return url.replace('"', "&quot;").replace("'", "&#x27;")


def _link_sub(m: re.Match) -> str:
    text, url = m.group(1), m.group(2)
    return f'<a href="{_escape_attr_quotes(url)}">{text}</a>'


def _inline_markdown(escaped: str) -> str:
    """Apply inline markdown formatting to already-HTML-escaped text."""
    # inline code: `code`
    escaped = re.sub(r"`([^`]+?)`", r"<code>\1</code>", escaped)
    # links: [text](url) — the URL is escaped for attribute context so that
    # a literal " in the URL cannot close the href attribute early.
    escaped = re.sub(r"\[([^\]]+)\]\(([^)\s]+)\)", _link_sub, escaped)
    # bold: **text** or __text__
    escaped = re.sub(r"\*\*(.+?)\*\*", r"<strong>\1</strong>", escaped)
    escaped = re.sub(r"__(.+?)__", r"<strong>\1</strong>", escaped)
    # italic: *text* or _text_ (single, not part of already-consumed bold).
    # For underscores, apply CommonMark's intraword rule: an opening `_`
    # must not be preceded by a word character and a closing `_` must not
    # be followed by a word character, so snake_case identifiers like
    # `legendre_native.py` or `E_ATOM_DERIVATION.md` are left untouched.
    escaped = re.sub(r"(?<!\*)\*(?!\*)(.+?)(?<!\*)\*(?!\*)", r"<em>\1</em>", escaped)
    escaped = re.sub(r"(?<!\w)_(?!_)(.+?)(?<!_)_(?!\w)", r"<em>\1</em>", escaped)
    return escaped


def markdown_to_html(md_text: str, id_prefix: str = "") -> str:
    """Convert a markdown document to an HTML fragment.

    id_prefix is unused directly (anchors are derived from heading text /
    entry ids) but kept for future namespacing needs.
    """
    md_text, math_spans = _extract_math_spans(md_text)
    lines = md_text.split("\n")

    out: list[str] = []
    i = 0
    n = len(lines)

    list_stack: list[str] = []  # stack of "ul"/"ol" currently open

    def close_lists():
        while list_stack:
            out.append(f"</{list_stack.pop()}>")

    while i < n:
        line = lines[i]

        # Fenced code block
        fence_m = _FENCE_RE.match(line)
        if fence_m:
            close_lists()
            lang = fence_m.group(1)
            code_lines = []
            i += 1
            while i < n and not _FENCE_RE.match(lines[i]):
                code_lines.append(lines[i])
                i += 1
            i += 1  # skip closing fence
            code_escaped = html.escape("\n".join(code_lines), quote=False)
            cls = f' class="language-{html.escape(lang)}"' if lang else ""
            out.append(f"<pre><code{cls}>{code_escaped}</code></pre>")
            continue

        # Table
        if _TABLE_ROW_RE.match(line) and i + 1 < n and _TABLE_SEP_RE.match(lines[i + 1]):
            close_lists()
            header_cells = [c.strip() for c in _TABLE_ROW_RE.match(line).group(1).split("|")]
            out.append("<table>")
            out.append("<thead><tr>" + "".join(
                f"<th>{_inline_markdown(html.escape(c, quote=False))}</th>" for c in header_cells
            ) + "</tr></thead>")
            i += 2
            out.append("<tbody>")
            while i < n and _TABLE_ROW_RE.match(lines[i]):
                row_cells = [c.strip() for c in _TABLE_ROW_RE.match(lines[i]).group(1).split("|")]
                out.append("<tr>" + "".join(
                    f"<td>{_inline_markdown(html.escape(c, quote=False))}</td>" for c in row_cells
                ) + "</tr>")
                i += 1
            out.append("</tbody></table>")
            continue

        # Heading
        heading_m = _HEADING_RE.match(line)
        if heading_m:
            close_lists()
            level = len(heading_m.group(1))
            raw_text = heading_m.group(2).strip()
            escaped_text = html.escape(raw_text, quote=False)
            # An entry/branch/etc id at the start of the heading becomes the
            # anchor id (e.g. "### E-014 · The bilinear pinning invariant").
            id_m = re.match(r"^((?:E|B|N|G|VF)-\d+)\b", raw_text)
            anchor_id = id_m.group(1) if id_m else _slugify(raw_text)
            rendered = _inline_markdown(escaped_text)
            rendered = _linkify_ids(rendered) if not id_m else rendered
            if id_m:
                # Don't self-link the heading's own id.
                rest = rendered[len(id_m.group(1)):]
                rendered = id_m.group(1) + _linkify_ids(rest)
            out.append(f'<h{level} id="{anchor_id}">{rendered}</h{level}>')
            i += 1
            continue

        # List items
        ul_m = _UL_ITEM_RE.match(line)
        ol_m = _OL_ITEM_RE.match(line)
        if ul_m or ol_m:
            tag = "ul" if ul_m else "ol"
            if not list_stack or list_stack[-1] != tag:
                close_lists()
                out.append(f"<{tag}>")
                list_stack.append(tag)
            item_text = (ul_m or ol_m).group(2)
            escaped_item = html.escape(item_text, quote=False)
            out.append(f"<li>{_linkify_ids(_inline_markdown(escaped_item))}</li>")
            i += 1
            continue
        else:
            close_lists()

        # Blank line
        if not line.strip():
            i += 1
            continue

        # Paragraph line — check for Status./badge special-case first.
        status_m = _STATUS_LINE_RE.match(line)
        if status_m:
            status = status_m.group(1)
            out.append(
                f'<p><strong>Status.</strong> {_badge_span(status)}</p>'
            )
            i += 1
            continue

        # Regular paragraph: gather contiguous non-blank, non-structural lines.
        para_lines = [line]
        i += 1
        while (
            i < n
            and lines[i].strip()
            and not _HEADING_RE.match(lines[i])
            and not _FENCE_RE.match(lines[i])
            and not _UL_ITEM_RE.match(lines[i])
            and not _OL_ITEM_RE.match(lines[i])
            and not _STATUS_LINE_RE.match(lines[i])
            and not (_TABLE_ROW_RE.match(lines[i]) and i + 1 < n and _TABLE_SEP_RE.match(lines[i + 1]))
            and not _FIELD_LABEL_RE.match(lines[i])
        ):
            para_lines.append(lines[i])
            i += 1
        para_text = " ".join(para_lines)
        escaped_para = html.escape(para_text, quote=False)
        escaped_para = _linkify_ids(_inline_markdown(escaped_para))
        out.append(f"<p>{escaped_para}</p>")

    close_lists()
    html_fragment = "\n".join(out)
    html_fragment = _restore_math_spans(html_fragment, math_spans)
    return html_fragment


# ---------------------------------------------------------------------------
# Site assembly
# ---------------------------------------------------------------------------

_TITLE_RE = re.compile(r"^#\s+(.+)$", re.MULTILINE)


def _doc_title(md_text: str, fallback: str) -> str:
    m = _TITLE_RE.search(md_text)
    return m.group(1).strip() if m else fallback


def _read_text(path: Path) -> str:
    try:
        return path.read_text(encoding="utf-8")
    except (FileNotFoundError, IsADirectoryError):
        return ""


def _corpus_web_bases(src_dir: Path) -> dict:
    """Parse CORPORA.md for namespace -> web-base blob URL. Rows whose web-base is
    'REPLACE_ME' or empty are treated as unconfigured (skipped)."""
    bases = {}
    text = _read_text(src_dir / "CORPORA.md")
    for line in text.splitlines():
        cells = [c.strip() for c in line.split("|") if c.strip() != ""]
        # expect: namespace | root | web-base | status
        if len(cells) >= 3 and cells[0] not in ("namespace",) and not cells[0].startswith("-"):
            ns, web = cells[0], cells[2]
            if web and web.upper() != "REPLACE_ME" and web.startswith(("http://", "https://")):
                bases[ns] = web.rstrip("/")
    return bases


_MD_HREF_RE = re.compile(r'href="([^"#][^"]*?\.md)"')


def _rewrite_internal_links(html_text: str, top_anchor_map: dict) -> str:
    """Rewrite internal markdown file-path links (subjects/x.md, ../inventory/x.md,
    README.md, ../INVENTORY.md, ...) into in-page #anchors, since the whole site is
    one HTML file. Unknown .md targets are left untouched."""
    def repl(m: re.Match) -> str:
        href = html.unescape(m.group(1))
        norm = href.lstrip("./")
        base = norm.split("/")[-1]
        if "subjects/" in ("/" + norm) and base.endswith(".md"):
            return f'href="#subject-{base[:-3]}"'
        if "inventory/" in ("/" + norm) and base.endswith(".md"):
            return f'href="#inventory-{base[:-3]}"'
        if base in top_anchor_map:
            return f'href="#{top_anchor_map[base]}"'
        return m.group(0)
    return _MD_HREF_RE.sub(repl, html_text)


_ANCHOR_LINK_RE = re.compile(r'<a href="#([^"]+)">(.*?)</a>', re.DOTALL)


def _prune_dead_anchors(html_text: str) -> str:
    """Unwrap in-page links whose target id doesn't exist, keeping the link
    text. Cross-ref ids (E-/B-/N-/G-/VF-) get linkified wherever they appear,
    but only some render as heading anchors; the rest would be dead links."""
    ids = set(re.findall(r'id="([^"]+)"', html_text))

    def repl(m: re.Match) -> str:
        return m.group(0) if m.group(1) in ids else m.group(2)

    return _ANCHOR_LINK_RE.sub(repl, html_text)


_POINTER_CODE_RE = re.compile(r"<code>((?:cella|lev4):[^<]+)</code>")


def _linkify_pointers(html_text: str, bases: dict) -> str:
    """Turn <code>cella:path</code> into a link to <web-base>/<url-encoded-path>
    when the namespace has a configured web-base. Leaves it as code otherwise."""
    if not bases:
        return html_text
    import urllib.parse

    def repl(m: re.Match) -> str:
        ptr = html.unescape(m.group(1))
        ns, _, path = ptr.partition(":")
        base = bases.get(ns)
        if not base:
            return m.group(0)
        # URL-encode each path segment, preserving the slashes
        enc = "/".join(urllib.parse.quote(seg) for seg in path.split("/"))
        href = _escape_attr_quotes(f"{base}/{enc}")
        return f'<a class="src-link" href="{href}" target="_blank" rel="noopener">{m.group(0)}</a>'

    return _POINTER_CODE_RE.sub(repl, html_text)


def render_site(src_dir: Path) -> str:
    """Render the encyclopedia markdown corpus rooted at src_dir into one
    self-contained HTML string. Robust to missing/empty subjects/ and to
    missing top-level docs (renders an empty-state page for each)."""
    src_dir = Path(src_dir)

    nav_sections: list[str] = []
    main_sections: list[str] = []

    # --- Top-level docs (Taxonomy, Nomenclature, Glossary, Branch Ledger, ...)
    top_nav_links = []
    for filename, label in TOP_DOCS:
        path = src_dir / filename
        text = _read_text(path)
        anchor = _slugify(label)
        top_nav_links.append(f'<a href="#{anchor}">{html.escape(label, quote=False)}</a>')
        if text.strip():
            body = markdown_to_html(text)
        else:
            body = f"<p><em>No content yet for {html.escape(label, quote=False)}.</em></p>"
        main_sections.append(
            f'<section id="{anchor}" class="top-doc">\n{body}\n</section>'
        )

    nav_sections.append(
        '<div class="nav-group"><h3>Reference</h3>' + "".join(
            f"<div>{link}</div>" for link in top_nav_links
        ) + "</div>"
    )

    # --- Subjects
    subjects_dir = src_dir / "subjects"
    subject_files = []
    if subjects_dir.is_dir():
        subject_files = sorted(subjects_dir.glob("*.md"))

    if subject_files:
        subject_links = []
        for path in subject_files:
            text = _read_text(path)
            slug = path.stem
            title = _doc_title(text, fallback=slug)
            anchor = f"subject-{slug}"
            subject_links.append(
                f'<a href="#{anchor}">{html.escape(title, quote=False)}</a>'
            )
            body = markdown_to_html(text)
            main_sections.append(
                f'<section id="{anchor}" class="subject">\n{body}\n</section>'
            )
        nav_sections.append(
            '<div class="nav-group"><h3>Subjects (prose)</h3>' + "".join(
                f"<div>{link}</div>" for link in subject_links
            ) + "</div>"
        )

        # --- Inventory (itemised, consolidated companion)
        inv_dir = src_dir / "inventory"
        if inv_dir.is_dir():
            inv_links = []
            for path in sorted(inv_dir.glob("*.md")):
                text = _read_text(path)
                slug = path.stem
                title = _doc_title(text, fallback=slug)
                anchor = f"inventory-{slug}"
                inv_links.append(
                    f'<a href="#{anchor}">{html.escape(title, quote=False)}</a>'
                )
                body = markdown_to_html(text)
                main_sections.append(
                    f'<section id="{anchor}" class="inventory">\n{body}\n</section>'
                )
            if inv_links:
                nav_sections.append(
                    '<div class="nav-group"><h3>Inventory (itemised)</h3>' + "".join(
                        f"<div>{link}</div>" for link in inv_links
                    ) + "</div>"
                )
    else:
        main_sections.append(
            '<section id="subjects-empty" class="subject">'
            "<h2>Subjects</h2>"
            "<p><em>No subject pages yet — the audit and authoring pipeline "
            "populates <code>subjects/*.md</code>.</em></p>"
            "</section>"
        )
        nav_sections.append(
            '<div class="nav-group"><h3>Subjects</h3>'
            "<div><em>none yet</em></div></div>"
        )

    title = "Lloyd Mathematics & Science Encyclopedia"
    nav_html = "\n".join(nav_sections)
    main_html = "\n".join(main_sections)
    top_anchor_map = {fn.split("/")[-1]: _slugify(label) for fn, label in TOP_DOCS}
    main_html = _rewrite_internal_links(main_html, top_anchor_map)
    main_html = _linkify_pointers(main_html, _corpus_web_bases(src_dir))
    main_html = _prune_dead_anchors(main_html)

    return _HTML_TEMPLATE.format(
        title=html.escape(title, quote=False),
        katex_css=KATEX_CSS,
        katex_js=KATEX_JS,
        katex_autorender_js=KATEX_AUTORENDER_JS,
        nav=nav_html,
        main=main_html,
        css=_CSS,
    )


# ---------------------------------------------------------------------------
# Templates (CSS is inline; only KaTeX is loaded from a CDN)
# ---------------------------------------------------------------------------

_CSS = """
/* ═══════════════════════════════════════════════════════════════
   Lloyd Encyclopedia — Sexy Modern Dark Theme
   Bigger math • Smooth interactions • Mobile-first
   ═══════════════════════════════════════════════════════════════ */

:root {
  /* Dark sexy base */
  --bg: #0b0f19;
  --bg-elevated: #111827;
  --fg: #e2e8f0;
  --muted: #94a3b8;
  --border: #1e293b;
  --link: #38bdf8;
  --link-hover: #7dd3fc;
  --code-bg: #1e293b;
  --sidebar-bg: #0f172a;
  --accent: #22d3ee;
  --accent-soft: rgba(34, 211, 238, 0.12);
  --card: #1e293b;
  --shadow: 0 4px 24px -4px rgba(0,0,0,0.5);
  --radius: 12px;
  --font-sans: 'Inter', system-ui, -apple-system, sans-serif;
  --font-mono: 'JetBrains Mono', ui-monospace, monospace;
  --font-serif: Georgia, 'Times New Roman', serif;
}

/* Light theme override */
[data-theme="light"] {
  --bg: #f8fafc;
  --bg-elevated: #ffffff;
  --fg: #0f172a;
  --muted: #64748b;
  --border: #e2e8f0;
  --link: #0284c7;
  --link-hover: #0369a1;
  --code-bg: #f1f5f9;
  --sidebar-bg: #ffffff;
  --accent: #0ea5e9;
  --accent-soft: rgba(14, 165, 233, 0.1);
  --card: #ffffff;
  --shadow: 0 4px 24px -4px rgba(0,0,0,0.08);
}

* { box-sizing: border-box; }

html { scroll-behavior: smooth; }

body {
  margin: 0;
  font-family: var(--font-sans);
  color: var(--fg);
  background: var(--bg);
  display: flex;
  min-height: 100vh;
  line-height: 1.65;
  font-size: 16px;
  -webkit-font-smoothing: antialiased;
}

/* ─── Sidebar ─── */
nav.sidebar {
  width: 280px;
  flex-shrink: 0;
  background: var(--sidebar-bg);
  border-right: 1px solid var(--border);
  padding: 1.25rem 1rem 2rem;
  overflow-y: auto;
  position: sticky;
  top: 0;
  height: 100vh;
  transition: transform 0.3s cubic-bezier(0.4, 0, 0.2, 1);
  z-index: 50;
}

nav.sidebar h1 {
  font-size: 1.05rem;
  font-weight: 700;
  margin: 0 0 1.25rem 0;
  letter-spacing: -0.02em;
  background: linear-gradient(135deg, var(--accent), #a78bfa);
  -webkit-background-clip: text;
  -webkit-text-fill-color: transparent;
  background-clip: text;
  line-height: 1.3;
}

nav.sidebar .nav-group h3 {
  font-size: 0.7rem;
  font-weight: 600;
  text-transform: uppercase;
  letter-spacing: 0.08em;
  color: var(--muted);
  margin: 1.4rem 0 0.4rem 0;
  opacity: 0.85;
}

nav.sidebar .nav-group div {
  margin: 0.12rem 0;
  font-size: 0.875rem;
}

nav.sidebar a {
  color: var(--fg);
  text-decoration: none;
  display: block;
  padding: 0.35rem 0.6rem;
  border-radius: 8px;
  transition: all 0.15s ease;
  opacity: 0.9;
}

nav.sidebar a:hover {
  background: var(--accent-soft);
  color: var(--link);
  opacity: 1;
  text-decoration: none;
}

/* ─── Main content ─── */
main {
  flex: 1;
  padding: 2.5rem 3.5rem 4rem;
  max-width: 920px;
  width: 100%;
}

main section {
  margin-bottom: 3.5rem;
}

main h1, main h2, main h3, main h4 {
  font-family: var(--font-sans);
  font-weight: 700;
  letter-spacing: -0.025em;
  color: var(--fg);
  line-height: 1.25;
}

main h1 {
  font-size: 2.1rem;
  margin: 0 0 1rem;
  background: linear-gradient(135deg, #e2e8f0 0%, var(--accent) 100%);
  -webkit-background-clip: text;
  -webkit-text-fill-color: transparent;
  background-clip: text;
}

[data-theme="light"] main h1 {
  background: linear-gradient(135deg, #0f172a 0%, var(--accent) 100%);
  -webkit-background-clip: text;
  -webkit-text-fill-color: transparent;
}

main h2 {
  font-size: 1.55rem;
  margin: 2.5rem 0 0.9rem;
  padding-bottom: 0.4rem;
  border-bottom: 1px solid var(--border);
}

main h3 {
  font-size: 1.2rem;
  margin: 1.8rem 0 0.6rem;
  color: var(--accent);
}

main h4 {
  font-size: 1.05rem;
  margin: 1.4rem 0 0.5rem;
}

main p {
  margin: 0.8rem 0;
  color: var(--fg);
}

main ul, main ol {
  padding-left: 1.4rem;
  margin: 0.8rem 0;
}

main li {
  margin: 0.35rem 0;
}

main a {
  color: var(--link);
  text-decoration: none;
  border-bottom: 1px solid transparent;
  transition: all 0.15s ease;
}

main a:hover {
  color: var(--link-hover);
  border-bottom-color: var(--link-hover);
}

/* ─── Code & Pre ─── */
main code, main pre code {
  font-family: var(--font-mono);
  font-size: 0.9em;
  background: var(--code-bg);
  padding: 0.15rem 0.4rem;
  border-radius: 6px;
}

main pre {
  background: var(--code-bg);
  padding: 1rem 1.25rem;
  overflow-x: auto;
  border-radius: var(--radius);
  border: 1px solid var(--border);
  margin: 1.2rem 0;
  box-shadow: var(--shadow);
}

main pre code {
  padding: 0;
  background: none;
  font-size: 0.88em;
  line-height: 1.55;
}

/* ─── Tables ─── */
main table {
  border-collapse: separate;
  border-spacing: 0;
  width: 100%;
  margin: 1.5rem 0;
  border-radius: var(--radius);
  overflow: hidden;
  border: 1px solid var(--border);
  box-shadow: var(--shadow);
  font-size: 0.92rem;
}

main table th, main table td {
  border-bottom: 1px solid var(--border);
  padding: 0.7rem 1rem;
  text-align: left;
}

main table th {
  background: var(--card);
  font-weight: 600;
  color: var(--accent);
  font-size: 0.8rem;
  text-transform: uppercase;
  letter-spacing: 0.04em;
}

main table tr:last-child td {
  border-bottom: none;
}

main table tr:hover td {
  background: var(--accent-soft);
}

/* ─── Badges ─── */
.badge {
  display: inline-block;
  padding: 0.18rem 0.65rem;
  border-radius: 999px;
  font-size: 0.72rem;
  font-family: var(--font-sans);
  font-weight: 600;
  color: #fff;
  letter-spacing: 0.02em;
  text-transform: uppercase;
  box-shadow: 0 2px 8px rgba(0,0,0,0.25);
}

.badge-machine-verified { background: linear-gradient(135deg, #059669, #10b981); }
.badge-proved { background: linear-gradient(135deg, #2563eb, #3b82f6); }
.badge-demonstrated { background: linear-gradient(135deg, #d97706, #f59e0b); }
.badge-conjectured { background: linear-gradient(135deg, #64748b, #94a3b8); }
.badge-refuted { background: linear-gradient(135deg, #dc2626, #ef4444); }
.badge-open { background: linear-gradient(135deg, #7c3aed, #a78bfa); }

/* ─── Bigger, prettier KaTeX ─── */
.katex {
  font-size: 1.28em !important;
}

.katex-display {
  font-size: 1.42em !important;
  margin: 1.6rem 0 !important;
  padding: 1rem 1.25rem;
  background: var(--accent-soft);
  border-radius: var(--radius);
  border-left: 3px solid var(--accent);
  overflow-x: auto;
  overflow-y: hidden;
}

.katex-display > .katex {
  font-size: 1em !important;
}

/* Inline math slightly larger too */
.katex .base {
  font-size: 1.05em;
}

/* ─── Layout controls & mobile header bar ─── */
.top-bar {
  display: none;
  position: fixed;
  top: 0;
  left: 0;
  right: 0;
  min-height: 60px;
  background: var(--sidebar-bg);
  border-bottom: 1px solid var(--border);
  z-index: 60;
  align-items: center;
  padding: 0 1rem;
  gap: 0.75rem;
}

.menu-btn, .theme-btn, .layout-btn {
  background: var(--accent-soft);
  border: 1px solid var(--border);
  color: var(--fg);
  width: 40px;
  height: 40px;
  border-radius: 10px;
  display: flex;
  align-items: center;
  justify-content: center;
  cursor: pointer;
  font-size: 1.15rem;
  transition: all 0.15s ease;
}

.menu-btn:hover, .theme-btn:hover, .layout-btn:hover {
  background: var(--accent);
  color: #0b0f19;
}

.top-bar-title {
  font-weight: 600;
  font-size: 0.95rem;
  flex: 1;
  white-space: nowrap;
  overflow: hidden;
  text-overflow: ellipsis;
}

.layout-btn {
  flex: 0 0 auto;
  width: auto;
  min-width: 4.6rem;
  padding: 0 0.65rem;
  font-size: 0.72rem;
  font-weight: 700;
}

/* Theme toggle floating (desktop) */
.theme-toggle-float {
  position: fixed;
  bottom: 1.5rem;
  right: 1.5rem;
  z-index: 40;
  background: var(--card);
  border: 1px solid var(--border);
  color: var(--fg);
  width: 48px;
  height: 48px;
  border-radius: 50%;
  display: flex;
  align-items: center;
  justify-content: center;
  cursor: pointer;
  font-size: 1.3rem;
  box-shadow: var(--shadow);
  transition: all 0.2s ease;
}

.theme-toggle-float:hover {
  transform: scale(1.08);
  background: var(--accent);
  color: #0b0f19;
}

/* Explicit desktop/mobile mode switch. It remains available in desktop mode,
   including when desktop mode is forced on a narrow screen. */
.view-toggle-float {
  position: fixed;
  bottom: 1.5rem;
  right: 5.25rem;
  z-index: 40;
  min-height: 48px;
  padding: 0 1rem;
  border-radius: 999px;
  border: 1px solid var(--border);
  background: var(--card);
  color: var(--fg);
  box-shadow: var(--shadow);
  font: 600 0.82rem/1 var(--font-sans);
  cursor: pointer;
  transition: all 0.2s ease;
}

.view-toggle-float:hover {
  transform: translateY(-2px);
  background: var(--accent);
  color: #0b0f19;
}

/* Overlay for mobile sidebar */
.sidebar-overlay {
  display: none;
  position: fixed;
  inset: 0;
  background: rgba(0,0,0,0.55);
  z-index: 45;
  backdrop-filter: blur(4px);
}

/* ─── Mobile reading mode ───
   JavaScript selects the initial mode from viewport width, then persists an
   explicit user choice. Using a data attribute makes the toggle deterministic
   and allows either mode to be previewed at any viewport width. */
html[data-layout="mobile"] .top-bar { display: flex; }

html[data-layout="mobile"] body {
  display: block;
  padding-top: 60px;
  font-size: 17px;
  line-height: 1.72;
  overflow-x: hidden;
}

html[data-layout="mobile"] nav.sidebar {
  width: min(88vw, 340px);
  position: fixed;
  left: 0;
  top: 0;
  transform: translateX(-105%);
  box-shadow: 8px 0 32px rgba(0,0,0,0.4);
  height: 100dvh;
  padding: 1.25rem 0.9rem 2rem;
}

html[data-layout="mobile"] nav.sidebar.open {
  transform: translateX(0);
}

html[data-layout="mobile"] nav.sidebar .nav-group div {
  margin: 0.18rem 0;
  font-size: 0.95rem;
}

html[data-layout="mobile"] nav.sidebar a {
  min-height: 44px;
  display: flex;
  align-items: center;
  padding: 0.55rem 0.7rem;
}

html[data-layout="mobile"] .sidebar-overlay.visible {
  display: block;
}

html[data-layout="mobile"] main {
  padding: 1.4rem max(1rem, env(safe-area-inset-right)) 4rem max(1rem, env(safe-area-inset-left));
  max-width: 100%;
  overflow-wrap: anywhere;
}

html[data-layout="mobile"] main section {
  margin-bottom: 2.75rem;
  scroll-margin-top: 72px;
}

html[data-layout="mobile"] main h1 { font-size: 1.75rem; }
html[data-layout="mobile"] main h2 { font-size: 1.4rem; margin-top: 2rem; }
html[data-layout="mobile"] main h3 { font-size: 1.16rem; }

html[data-layout="mobile"] main table {
  display: block;
  max-width: 100%;
  overflow-x: auto;
  -webkit-overflow-scrolling: touch;
  font-size: 0.86rem;
}

html[data-layout="mobile"] main table th,
html[data-layout="mobile"] main table td {
  min-width: 8rem;
  padding: 0.65rem 0.75rem;
}

html[data-layout="mobile"] main pre {
  max-width: 100%;
  padding: 0.85rem;
  -webkit-overflow-scrolling: touch;
}

html[data-layout="mobile"] .katex-display {
  max-width: 100%;
  font-size: 1.12em !important;
  margin: 1.2rem 0 !important;
  padding: 0.75rem;
  -webkit-overflow-scrolling: touch;
}

html[data-layout="mobile"] .theme-toggle-float,
html[data-layout="mobile"] .view-toggle-float { display: none; }

/* ─── Print ─── */
@media print {
  nav.sidebar, .top-bar, .theme-toggle-float, .view-toggle-float, .sidebar-overlay { display: none !important; }
  body { display: block; padding: 0; background: white; color: black; }
  main { max-width: none; padding: 0; }
  .katex-display {
    background: none;
    border: none;
    padding: 0.5rem 0;
  }
  a { color: #000; text-decoration: underline; }
}

/* Subtle selection */
::selection {
  background: var(--accent);
  color: #0b0f19;
}
"""

_HTML_TEMPLATE = """<!doctype html>
<html lang="en">
<head>
<meta charset="utf-8">
<meta name="viewport" content="width=device-width, initial-scale=1">
<meta name="color-scheme" content="dark light">
<title>{title}</title>
<script>
(function() {{
  let layout = null;
  try {{ layout = localStorage.getItem('lloyd-layout'); }} catch (_) {{}}
  if (layout !== 'desktop' && layout !== 'mobile') {{
    layout = window.matchMedia('(max-width: 900px)').matches ? 'mobile' : 'desktop';
  }}
  document.documentElement.setAttribute('data-layout', layout);
}})();
</script>
<link rel="stylesheet" href="{katex_css}" crossorigin="anonymous">
<link rel="preconnect" href="https://fonts.googleapis.com">
<link rel="preconnect" href="https://fonts.gstatic.com" crossorigin>
<link href="https://fonts.googleapis.com/css2?family=Inter:wght@400;500;600;700&family=JetBrains+Mono:wght@400;500&display=swap" rel="stylesheet">
<script defer src="{katex_js}" crossorigin="anonymous"></script>
<script defer src="{katex_autorender_js}" crossorigin="anonymous"
  onload="renderMathInElement(document.body, {{
    delimiters: [
      {{left: '$$', right: '$$', display: true}},
      {{left: '$', right: '$', display: false}}
    ],
    throwOnError: false
  }});"></script>
<style>
{css}
</style>
</head>
<body>
<!-- Mobile top bar -->
<div class="top-bar">
  <button class="menu-btn" id="menuBtn" aria-label="Open navigation" aria-expanded="false">☰</button>
  <div class="top-bar-title">Lloyd Mathematics Encyclopedia</div>
  <button class="layout-btn" id="layoutBtnMobile" aria-label="Switch to desktop view" title="Switch view">Desktop</button>
  <button class="theme-btn" id="themeBtnMobile" aria-label="Toggle theme">☾</button>
</div>

<!-- Overlay -->
<div class="sidebar-overlay" id="overlay"></div>

<nav class="sidebar" id="sidebar">
<h1>{title}</h1>
{nav}
</nav>
<main>
{main}
</main>

<!-- Floating theme toggle (desktop) -->
<button class="view-toggle-float" id="layoutBtn" aria-label="Switch to mobile view" title="Switch to mobile view">Mobile view</button>
<button class="theme-toggle-float" id="themeBtn" aria-label="Toggle light/dark theme" title="Toggle theme">☾</button>

<script>
(function() {{
  const root = document.documentElement;
  const sidebar = document.getElementById('sidebar');
  const overlay = document.getElementById('overlay');
  const menuBtn = document.getElementById('menuBtn');
  const themeBtn = document.getElementById('themeBtn');
  const themeBtnMobile = document.getElementById('themeBtnMobile');
  const layoutBtn = document.getElementById('layoutBtn');
  const layoutBtnMobile = document.getElementById('layoutBtnMobile');
  const layoutMedia = window.matchMedia('(max-width: 900px)');

  // Theme persistence
  const saved = localStorage.getItem('lloyd-theme');
  if (saved === 'light') {{
    root.setAttribute('data-theme', 'light');
    updateIcons('light');
  }} else {{
    root.setAttribute('data-theme', 'dark');
    updateIcons('dark');
  }}

  function updateIcons(theme) {{
    const icon = theme === 'light' ? '☀' : '☾';
    if (themeBtn) themeBtn.textContent = icon;
    if (themeBtnMobile) themeBtnMobile.textContent = icon;
  }}

  function toggleTheme() {{
    const current = root.getAttribute('data-theme');
    const next = current === 'light' ? 'dark' : 'light';
    root.setAttribute('data-theme', next);
    localStorage.setItem('lloyd-theme', next);
    updateIcons(next);
  }}

  if (themeBtn) themeBtn.addEventListener('click', toggleTheme);
  if (themeBtnMobile) themeBtnMobile.addEventListener('click', toggleTheme);

  // Desktop/mobile reading-mode persistence. With no explicit preference,
  // track the responsive breakpoint; once toggled, honor the user's choice.
  let savedLayout = null;
  try {{ savedLayout = localStorage.getItem('lloyd-layout'); }} catch (_) {{}}

  function updateLayoutControls(layout) {{
    const next = layout === 'mobile' ? 'desktop' : 'mobile';
    const label = `Switch to ${{next}} view`;
    if (layoutBtn) {{
      layoutBtn.textContent = next === 'mobile' ? 'Mobile view' : 'Desktop view';
      layoutBtn.setAttribute('aria-label', label);
      layoutBtn.title = label;
    }}
    if (layoutBtnMobile) {{
      layoutBtnMobile.textContent = next === 'mobile' ? 'Mobile' : 'Desktop';
      layoutBtnMobile.setAttribute('aria-label', label);
      layoutBtnMobile.title = label;
    }}
  }}

  function applyLayout(layout, persist) {{
    root.setAttribute('data-layout', layout);
    if (persist) {{
      try {{ localStorage.setItem('lloyd-layout', layout); }} catch (_) {{}}
      savedLayout = layout;
    }}
    updateLayoutControls(layout);
    if (layout === 'desktop') closeSidebar();
  }}

  function toggleLayout() {{
    const current = root.getAttribute('data-layout') || 'desktop';
    applyLayout(current === 'mobile' ? 'desktop' : 'mobile', true);
  }}

  if (layoutBtn) layoutBtn.addEventListener('click', toggleLayout);
  if (layoutBtnMobile) layoutBtnMobile.addEventListener('click', toggleLayout);
  updateLayoutControls(root.getAttribute('data-layout') || 'desktop');

  const followViewport = event => {{
    if (!savedLayout) applyLayout(event.matches ? 'mobile' : 'desktop', false);
  }};
  if (layoutMedia.addEventListener) layoutMedia.addEventListener('change', followViewport);
  else if (layoutMedia.addListener) layoutMedia.addListener(followViewport);

  // Mobile sidebar
  function openSidebar() {{
    sidebar.classList.add('open');
    overlay.classList.add('visible');
    document.body.style.overflow = 'hidden';
    menuBtn.setAttribute('aria-expanded', 'true');
  }}
  function closeSidebar() {{
    sidebar.classList.remove('open');
    overlay.classList.remove('visible');
    document.body.style.overflow = '';
    menuBtn.setAttribute('aria-expanded', 'false');
  }}

  if (menuBtn) menuBtn.addEventListener('click', () => {{
    if (sidebar.classList.contains('open')) closeSidebar();
    else openSidebar();
  }});
  if (overlay) overlay.addEventListener('click', closeSidebar);
  document.addEventListener('keydown', event => {{
    if (event.key === 'Escape' && sidebar.classList.contains('open')) closeSidebar();
  }});

  // Close sidebar when a link is clicked (mobile)
  sidebar.querySelectorAll('a').forEach(a => {{
    a.addEventListener('click', () => {{
      if (root.getAttribute('data-layout') === 'mobile') closeSidebar();
    }});
  }});
}})();
</script>
</body>
</html>
"""


# ---------------------------------------------------------------------------
# CLI entry point
# ---------------------------------------------------------------------------

def main() -> int:
    repo_root = Path(__file__).resolve().parent.parent
    html_out = render_site(repo_root)
    site_dir = repo_root / "site"
    site_dir.mkdir(parents=True, exist_ok=True)
    out_path = site_dir / "index.html"
    out_path.write_text(html_out, encoding="utf-8")
    print(f"wrote {out_path} ({len(html_out)} bytes)")
    return 0


if __name__ == "__main__":
    sys.exit(main())
