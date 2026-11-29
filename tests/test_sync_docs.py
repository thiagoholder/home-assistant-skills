"""Unit tests for the documentation sync tool."""

from __future__ import annotations

import sync_docs


def test_star_does_not_cross_directories():
    assert sync_docs.match("source/_docs/energy/gas.markdown", "source/_docs/energy/*.markdown")
    assert not sync_docs.match("source/_docs/energy/deep/gas.markdown", "source/_docs/energy/*.markdown")


def test_strip_markup_removes_site_tags_but_keeps_jinja(tmp_path):
    source = (
        '{% term entity %} in {% my areas title="**Areas**" %} {% icon "mdi:edit" %}\n'
        '{% icon "openmoji:check-mark" %}\n'
        "{% raw %}{% if states('sensor.a') %}{{ 1 }}{% endif %}{% endraw %}\n"
        "![alt](/images/x.png)\n"
        "{% configuration tile %}\ntype:\n{% endconfiguration %}\n"
    )
    result = sync_docs.strip_markup(source, tmp_path)
    assert "entity in **Areas**" in result
    assert "yes" in result
    assert "{% if states('sensor.a') %}{{ 1 }}{% endif %}" in result
    for leftover in ("{% term", "{% my", "{% icon", "{% raw", "{% configuration", "/images/"):
        assert leftover not in result


def test_strip_markup_expands_includes(tmp_path):
    (tmp_path / "part.md").write_text("included text", encoding="utf-8")
    assert "included text" in sync_docs.strip_markup("{% include part.md %}", tmp_path)


def test_missing_include_is_reported(tmp_path, capsys):
    sync_docs.strip_markup("{% include gone.md %}", tmp_path)
    assert "gone.md" in capsys.readouterr().err


def test_configuration_keys_reads_named_blocks():
    body = (
        "{% configuration entity %}\ntype:\n  required: true\n  type: string\n"
        "name:\n  required: false\n  keys:\n    type:\n      required: true\n"
        "{% endconfiguration %}"
    )
    assert sync_docs.configuration_keys(body) == [("type", True), ("name", False)]


def test_compare_reports_changes_and_the_affected_reference():
    source_map = {"skills": {"s": {"references": {"r.md": ["a/*.markdown"]}}}}
    old = {"a/kept.markdown": "1", "a/edited.markdown": "1", "a/gone.markdown": "1"}
    new = {"a/kept.markdown": "1", "a/edited.markdown": "2", "b/new.markdown": "1"}
    assert sync_docs.compare(old, new, source_map) == [
        ("changed", "a/edited.markdown", ["s/references/r.md"]),
        ("removed", "a/gone.markdown", ["s/references/r.md"]),
        ("added", "b/new.markdown", ["(no reference covers this file)"]),
    ]


def test_cell_escapes_table_separators():
    assert sync_docs.cell("a |\n b") == "a \\| b"
