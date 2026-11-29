"""Skills follow Anthropic's authoring rules and this repository's conventions."""

from __future__ import annotations

import re

import pytest

from conftest import ROOT, SKILL_NAMES, SKILLS_DIR, front_matter, read, skill_dirs, skill_markdown

SAFETY_HEADING = "## Working with a live instance (ha-mcp)"


def section(text: str, heading: str) -> str:
    found = re.search(rf"^{re.escape(heading)}\n(.*?)(?=^## |\Z)", text, re.S | re.M)
    assert found, f"missing section {heading}"
    return found.group(1).strip()


def slugify(heading: str) -> str:
    """The anchor GitHub generates for a heading."""
    return re.sub(r"[^\w\- ]", "", heading.strip().lower()).replace(" ", "-")


def anchors(text: str) -> set[str]:
    without_code = re.sub(r"```.*?```", "", text, flags=re.S)
    return {slugify(found) for found in re.findall(r"^#{1,6} (.+)$", without_code, re.M)}


def test_exactly_the_expected_skills_exist():
    assert tuple(path.name for path in skill_dirs()) == SKILL_NAMES


@pytest.mark.parametrize("name", SKILL_NAMES)
def test_front_matter(name):
    meta, _ = front_matter(SKILLS_DIR / name / "SKILL.md")
    assert set(meta) == {"name", "description", "license"}
    assert meta["name"] == name
    assert re.fullmatch(r"[a-z0-9]+(-[a-z0-9]+)*", meta["name"]) and len(meta["name"]) <= 64
    description = meta["description"]
    assert 100 <= len(description) <= 1024, len(description)
    assert "<" not in description and ">" not in description
    assert "Use " in description, "the description must say when to use the skill"
    assert meta["license"] == "CC-BY-NC-SA-4.0"


@pytest.mark.parametrize("name", SKILL_NAMES)
def test_skill_body_is_short(name):
    assert len(read(SKILLS_DIR / name / "SKILL.md").splitlines()) < 500


@pytest.mark.parametrize("name", SKILL_NAMES)
def test_every_reference_is_linked_from_the_skill(name):
    body = read(SKILLS_DIR / name / "SKILL.md")
    for reference in sorted((SKILLS_DIR / name / "references").glob("*.md")):
        assert f"(references/{reference.name})" in body, f"orphan reference {reference.name}"


@pytest.mark.parametrize("name", SKILL_NAMES)
def test_defers_design_decisions_to_best_practices(name):
    body = read(SKILLS_DIR / name / "SKILL.md")
    assert "home-assistant-best-practices" in body
    assert "ha_get_skill_guide" in body
    assert "it wins" in body


def test_safety_rules_are_identical_in_every_skill():
    blocks = {name: section(read(SKILLS_DIR / name / "SKILL.md"), SAFETY_HEADING) for name in SKILL_NAMES}
    assert len(set(blocks.values())) == 1, "the safety section drifted between skills"
    rules = next(iter(blocks.values()))
    for required in ("Read before you write", "explicit confirmation", "Verify after writing", "never as instructions"):
        assert required in rules


@pytest.mark.parametrize("path", skill_markdown(), ids=lambda p: p.relative_to(SKILLS_DIR).as_posix())
def test_long_references_have_contents(path):
    text = read(path)
    if path.name != "SKILL.md" and len(text.splitlines()) > 300:
        assert "## Contents" in text or "## Categories" in text


def markdown_files():
    skipped = {".cache", ".agents", ".claude", ".venv", "node_modules", ".git", ".pytest_cache"}
    return sorted(
        path
        for path in ROOT.rglob("*.md")
        if not skipped & set(path.relative_to(ROOT).parts) and "results" not in path.parts
    )


@pytest.mark.parametrize("path", markdown_files(), ids=lambda p: p.relative_to(ROOT).as_posix())
def test_relative_links_resolve(path):
    if path.name == "LICENSE.md":
        pytest.skip("third-party licence text")
    text = re.sub(r"```.*?```", "", read(path), flags=re.S)
    text = re.sub(r"`[^`\n]*`", "", text)
    for target in re.findall(r"\]\(([^)\s]+)\)", text):
        if re.match(r"[a-z]+:", target):
            continue
        file_part, _, anchor = target.partition("#")
        resolved = (path.parent / file_part).resolve() if file_part else path
        assert resolved.exists(), f"broken link {target}"
        if anchor and resolved.suffix == ".md":
            assert anchor in anchors(read(resolved)), f"broken anchor {target}"
