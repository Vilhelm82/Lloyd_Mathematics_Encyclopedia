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
        "### E-014 · The bilinear pinning invariant\n"
        "**Connections.** E-012 · B-003 · subject: periods-elliptic\n"
    )
    html = build_site.render_site(tmp_path)
    assert 'id="E-014"' in html
    assert 'href="#E-012"' in html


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
