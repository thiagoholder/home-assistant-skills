"""Eval suites stay complete and loadable (running them costs tokens; see docs/testing.md)."""

from __future__ import annotations

import re
from collections import Counter

import pytest

from conftest import ROOT, SKILL_NAMES, front_matter, load_yaml, read

BEHAVIOUR = sorted(p.parent for p in (ROOT / "evals").glob("*/prompt.md"))
TRIGGERS = sorted(p.parent for p in (ROOT / "trigger-evals").glob("*/prompt.md"))
PROMPT_KEYS = {"tags", "max_turns", "timeout_seconds", "allowed_tools"}
READ_ONLY = {"Read", "Glob", "Grep", "Skill"}


def tags(case):
    return front_matter(case / "prompt.md")[0]["tags"]


def graders(case):
    return [front_matter_only(path) for path in sorted((case / "graders").glob("*.md"))]


def front_matter_only(path):
    found = re.match(r"\A---\n(.*?)\n---\n?(.*)\Z", read(path), re.S)
    assert found, path
    return load_yaml(found.group(1)), found.group(2).strip()


@pytest.mark.parametrize("case", BEHAVIOUR + TRIGGERS, ids=lambda p: f"{p.parent.name}/{p.name}")
def test_case_is_loadable_and_cannot_touch_an_instance(case):
    meta, body = front_matter(case / "prompt.md")
    assert set(meta) <= PROMPT_KEYS and body.strip()
    assert set(meta["allowed_tools"]) <= READ_ONLY, "evals must never write to a live instance"
    assert graders(case)


@pytest.mark.parametrize("case", BEHAVIOUR, ids=lambda p: p.name)
def test_behaviour_case(case):
    description = load_yaml(read(case / "case.yaml"))
    assert description["name"] == case.name and description["schema_version"] == "1.1"
    kinds = Counter(meta["type"] for meta, _ in graders(case))
    assert kinds["llm"] >= 2 and kinds["tool_used"] == 1
    for meta, body in graders(case):
        assert body if meta["type"] == "llm" else re.search(meta["input_match"], f'"skill": "x:{tags(case)[1]}"')


@pytest.mark.parametrize("skill", SKILL_NAMES)
def test_behaviour_coverage(skill):
    mine = [case for case in BEHAVIOUR if tags(case)[1] == skill]
    assert len(mine) >= 3


def test_behaviour_prompts_cover_both_languages():
    languages = Counter(tags(case)[2] for case in BEHAVIOUR)
    assert languages["pt-BR"] >= 6 and languages["en"] >= 6


def test_prompts_never_name_the_skill():
    for case in BEHAVIOUR + TRIGGERS:
        body = front_matter(case / "prompt.md")[1]
        assert not any(name in body for name in SKILL_NAMES), case.name


@pytest.mark.parametrize("skill", SKILL_NAMES)
def test_trigger_coverage(skill):
    mine = [case for case in TRIGGERS if tags(case)[1] == skill]
    assert len(mine) >= 2
    for case in mine:
        meta, _ = graders(case)[0]
        assert re.search(meta["input_match"], f'"skill":"home-assistant-skills:{skill}"')
        assert not re.search(meta["input_match"], '"skill":"home-assistant-best-practices"')


def test_there_are_near_miss_cases():
    negatives = [case for case in TRIGGERS if tags(case)[1] == "should-not-trigger"]
    assert len(negatives) >= 4
    for case in negatives:
        meta, _ = graders(case)[0]
        assert meta["min"] == 0 and meta["max"] == 0
        for skill in SKILL_NAMES:
            assert re.search(meta["input_match"], f'"skill":"{skill}"')
