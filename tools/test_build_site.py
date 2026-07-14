"""Tests for build_site.py — the stdlib-only single-file HTML generator.

Run with: cd tools && python3 -m pytest test_build_site.py -x
"""
from pathlib import Path

import build_site


def test_empty_renders_shell(tmp_path):
    (tmp_path / "subjects").mkdir()
    (tmp_path / "TAXONOMY.md").write_text("# Taxonomy\n")
    html = build_site.render_site(tmp_path)
    assert "<!doctype html" in html.lower()
    assert "katex" in html.lower()            # KaTeX CDN present
    assert "Taxonomy" in html


def test_missing_top_docs_still_renders(tmp_path):
    # No subjects/ dir at all, no TAXONOMY/NOMENCLATURE/GLOSSARY/branch-ledger.
    html = build_site.render_site(tmp_path)
    assert "<!doctype html" in html.lower()
    assert "katex" in html.lower()


def test_desktop_mobile_layout_toggle_is_persistent_and_accessible(tmp_path):
    html = build_site.render_site(tmp_path)
    assert "localStorage.getItem('lloyd-layout')" in html
    assert "localStorage.setItem('lloyd-layout', layout)" in html
    assert "window.matchMedia('(max-width: 900px)')" in html
    assert 'id="layoutBtn"' in html
    assert 'id="layoutBtnMobile"' in html
    assert 'aria-label="Switch to mobile view"' in html
    assert 'aria-expanded="false"' in html
    assert 'html[data-layout="mobile"] main' in html
    assert 'html[data-layout="mobile"] nav.sidebar' in html
    assert "event.key === 'Escape'" in html


def test_latex_delimiters_preserved(tmp_path):
    (tmp_path / "subjects").mkdir()
    subj = tmp_path / "subjects" / "periods-elliptic.md"
    subj.write_text(
        "# Elliptic integrals & periods\n\n"
        "### E-014 · The bilinear pinning invariant\n"
        "**Precise statement.** The value $E(m)$ satisfies "
        "$$E(m) = \\int_0^{\\pi/2}\\sqrt{1-m\\sin^2\\theta}\\,d\\theta$$\n"
    )
    html = build_site.render_site(tmp_path)
    assert "$E(m)$" in html
    assert r"$$E(m) = \int_0^{\pi/2}\sqrt{1-m\sin^2\theta}\,d\theta$$" in html


def test_status_badge_rendered(tmp_path):
    (tmp_path / "subjects").mkdir()
    subj = tmp_path / "subjects" / "periods-elliptic.md"
    subj.write_text(
        "# Elliptic integrals & periods\n\n"
        "### E-014 · The bilinear pinning invariant\n"
        "**Status.** machine-verified\n"
    )
    html = build_site.render_site(tmp_path)
    assert 'class="badge badge-machine-verified"' in html
    assert "machine-verified" in html


def test_cross_link_anchor(tmp_path):
    (tmp_path / "subjects").mkdir()
    subj = tmp_path / "subjects" / "periods-elliptic.md"
    subj.write_text(
        "# Elliptic integrals & periods\n\n"
        "### E-012 · The E-atom\n\n"
        "### E-014 · The bilinear pinning invariant\n"
        "**Connections.** E-012 · B-003 · subject: periods-elliptic\n"
    )
    html = build_site.render_site(tmp_path)
    assert 'id="E-014"' in html
    # a cross-ref whose target entry exists becomes a live in-page anchor
    assert 'href="#E-012"' in html
    # a cross-ref with no target (B-003 here) is pruned to plain text, not a dead link
    assert 'href="#B-003"' not in html


def test_dead_anchor_pruned(tmp_path):
    (tmp_path / "subjects").mkdir()
    (tmp_path / "subjects" / "s.md").write_text(
        "# S\n\n### E-001 · x\n**Connections.** N-999\n"
    )
    html = build_site.render_site(tmp_path)
    assert 'href="#N-999"' not in html  # no id="N-999" target -> unwrapped
    assert "N-999" in html  # text preserved


def test_html_escaped_in_text_nodes(tmp_path):
    (tmp_path / "subjects").mkdir()
    subj = tmp_path / "subjects" / "malicious.md"
    subj.write_text(
        "# Injection test\n\n"
        "### E-999 · Something\n"
        "**In plain terms.** <script>alert('xss')</script> and 5 < 6 & 7 > 3.\n"
    )
    html = build_site.render_site(tmp_path)
    assert "<script>alert" not in html
    assert "&lt;script&gt;" in html


def test_link_href_attribute_injection(tmp_path):
    # FIX 1: a " in a markdown link URL must not be able to break out of
    # the href="..." attribute and inject a live event handler.
    (tmp_path / "subjects").mkdir()
    subj = tmp_path / "subjects" / "malicious-link.md"
    subj.write_text(
        "# Injection test\n\n"
        "### E-998 · Something\n"
        '**In plain terms.** [click](x"onmouseover="alert(1)")\n'
    )
    html = build_site.render_site(tmp_path)
    # If the URL's " were left unescaped, it would close the href attribute
    # right after the "x" prefix and open a live onmouseover="..." handler
    # attribute on the <a> tag — that exact raw sequence must not appear.
    assert '<a href="x"' not in html
    # The " must instead be entity-escaped, keeping it inert inside the
    # single href attribute value.
    assert 'href="x&quot;onmouseover=&quot;alert(1' in html


def test_snake_case_not_emphasized(tmp_path):
    # FIX 2: underscores inside identifiers/paths must not be treated as
    # emphasis delimiters (CommonMark intraword rule).
    (tmp_path / "subjects").mkdir()
    subj = tmp_path / "subjects" / "snake-case.md"
    subj.write_text(
        "# Snake case test\n\n"
        "### E-997 · Something\n"
        "**In plain terms.** cella:research/derivations/legendre_native.py "
        "· cella:archive/pre-canon/E_ATOM_DERIVATION.md\n"
    )
    html = build_site.render_site(tmp_path)
    start = html.index('id="subject-snake-case"')
    end = html.index("</section>", start)
    section = html[start:end]
    assert "<em>" not in section
    assert "legendre_native.py" in section
    assert "E_ATOM_DERIVATION.md" in section


def test_entry_fields_render_as_separate_blocks(tmp_path):
    # FIX 3: consecutive "**Label.**" field lines with no blank line
    # between them must each render as their own block, not merge into
    # one <p>.
    (tmp_path / "subjects").mkdir()
    subj = tmp_path / "subjects" / "entry-fields.md"
    subj.write_text(
        "# Entry fields test\n\n"
        "### E-996 · Something\n"
        "**Standard name.** The thing.\n"
        "**Corpus alias.** the-thing\n"
        "**In plain terms.** It is a thing.\n"
        "**Precise statement.** The thing is precisely a thing.\n"
        "**Status.** proved\n"
        "**Evidence.** See the paper.\n"
        "**Relationship.** Related to other things.\n"
        "**Connections.** E-001 · B-002\n"
    )
    html = build_site.render_site(tmp_path)
    labels = [
        "Standard name.",
        "Corpus alias.",
        "In plain terms.",
        "Precise statement.",
        "Evidence.",
        "Relationship.",
        "Connections.",
    ]
    # Each field label must open its own block element, not be merged
    # together with the others inside a single <p>.
    for label in labels:
        marker = f"<strong>{label}</strong>"
        idx = html.index(marker)
        # Walk backward to the nearest block-opening tag before this label;
        # the text between that tag and the label must contain no other
        # field label (i.e. this label starts its own block).
        preceding = html[:idx]
        block_start = max(preceding.rfind("<p>"), preceding.rfind("</p>"))
        segment = html[block_start:idx]
        other_labels_in_segment = [
            other for other in labels if other != label and f"<strong>{other}</strong>" in segment
        ]
        assert not other_labels_in_segment, (
            f"{label!r} shares a block with {other_labels_in_segment!r}"
        )
    # And the Status field (rendered via the badge path) is its own block too.
    assert '<p><strong>Status.</strong>' in html


def test_linkify_skips_inline_code(tmp_path):
    # FIX 4: an id inside inline code must not gain a nested <a>.
    (tmp_path / "subjects").mkdir()
    subj = tmp_path / "subjects" / "linkify-nesting.md"
    subj.write_text(
        "# Linkify nesting test\n\n"
        "### E-995 · Something\n"
        "**In plain terms.** See `E-014` for details.\n"
    )
    html = build_site.render_site(tmp_path)
    assert "<code>E-014</code>" in html
    assert '<a href="#E-014">E-014</a>' not in html
    assert "<code><a" not in html


if __name__ == "__main__":
    import inspect
    import sys

    failures = 0
    tests = {
        name: fn
        for name, fn in list(globals().items())
        if name.startswith("test_") and callable(fn)
    }
    for name, fn in tests.items():
        import tempfile

        with tempfile.TemporaryDirectory() as td:
            try:
                fn(Path(td))
                print(f"PASS {name}")
            except AssertionError as e:
                failures += 1
                print(f"FAIL {name}: {e}")
            except Exception as e:
                failures += 1
                print(f"ERROR {name}: {e!r}")
    print(f"\n{len(tests) - failures}/{len(tests)} passed")
    sys.exit(1 if failures else 0)
