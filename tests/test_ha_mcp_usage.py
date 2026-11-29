"""Skills only name ha-mcp tools that exist, and guard the dangerous ones."""

from __future__ import annotations

import re

import pytest

from conftest import SKILL_NAMES, SKILLS_DIR, load_json, read, skill_markdown

SNAPSHOT = load_json("tests/data/ha_mcp_tools.json")
TOOLS = set(SNAPSHOT["tools"])
DESTRUCTIVE = set(SNAPSHOT["destructive"])
TOOL = re.compile(r"\bha_(?!mcp\b|mcp_)[a-z_]+\b")


def test_snapshot_is_consistent():
    assert DESTRUCTIVE <= TOOLS
    assert set(SNAPSHOT["parameters"]) <= TOOLS
    assert len(SNAPSHOT["tools"]) == len(TOOLS)


@pytest.mark.parametrize("path", skill_markdown(), ids=lambda p: p.relative_to(SKILLS_DIR).as_posix())
def test_only_existing_tools_are_named(path):
    unknown = set(TOOL.findall(read(path))) - TOOLS
    assert not unknown, f"not in the ha-mcp snapshot: {sorted(unknown)}"


@pytest.mark.parametrize("path", skill_markdown(), ids=lambda p: p.relative_to(SKILLS_DIR).as_posix())
def test_call_examples_use_real_parameters(path):
    for tool, arguments in re.findall(r"\b(ha_[a-z_]+)\(([^()]*(?:\([^()]*\))?[^()]*)\)", read(path)):
        known = SNAPSHOT["parameters"].get(tool)
        if known is None:
            continue
        arguments = re.sub(r"\{[^{}]*\}|\[[^\[\]]*\]|\"[^\"]*\"", "", arguments)
        for keyword in re.findall(r"\b([a-z_]+)\s*=", arguments):
            assert keyword in known, f"{tool} has no parameter {keyword}"


@pytest.mark.parametrize("name", SKILL_NAMES)
def test_each_skill_documents_its_tools(name):
    assert TOOL.search(read(SKILLS_DIR / name / "references" / "ha-mcp.md"))


@pytest.mark.parametrize("name", SKILL_NAMES)
def test_destructive_tools_appear_under_a_confirmation_heading(name):
    text = read(SKILLS_DIR / name / "references" / "ha-mcp.md")
    sections = re.split(r"^## ", text, flags=re.M)
    guarded = {
        tool
        for body in sections
        if "confirm" in body.split("\n", 1)[0].lower()
        for tool in TOOL.findall(body)
    }
    unguarded = (set(TOOL.findall(text)) & DESTRUCTIVE) - guarded
    assert not unguarded, f"missing from a 'confirm first' section: {sorted(unguarded)}"
