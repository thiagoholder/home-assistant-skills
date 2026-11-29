"""Rules of a public repository: community files, licensing, workflows and protection."""

from __future__ import annotations

import re

import pytest

from conftest import ROOT, SKILL_NAMES, SKILLS_DIR, load_json, load_yaml, read

COMMUNITY_FILES = (
    "README.md",
    "LICENSE",
    "NOTICE.md",
    "CODE_OF_CONDUCT.md",
    "CONTRIBUTING.md",
    "SECURITY.md",
    "SUPPORT.md",
    ".github/CODEOWNERS",
    ".github/PULL_REQUEST_TEMPLATE.md",
    ".github/dependabot.yml",
    ".github/ISSUE_TEMPLATE/config.yml",
)
WORKFLOWS = sorted((ROOT / ".github" / "workflows").glob("*.yml"))
FORMS = sorted(p for p in (ROOT / ".github" / "ISSUE_TEMPLATE").glob("*.yml") if p.name != "config.yml")


@pytest.mark.parametrize("name", COMMUNITY_FILES)
def test_community_file_exists(name):
    assert (ROOT / name).is_file()


def test_code_of_conduct_has_a_contact():
    assert "[INSERT" not in read(ROOT / "CODE_OF_CONDUCT.md")


def test_root_licence_warns_about_the_second_licence():
    text = read(ROOT / "LICENSE")
    assert "CC BY-NC-SA 4.0" in text and "MIT License" in text


@pytest.mark.parametrize("skill", SKILL_NAMES)
def test_a_copied_skill_keeps_its_licence(skill):
    notice = read(SKILLS_DIR / skill / "LICENSE.txt")
    assert "CC BY-NC-SA 4.0" in notice and "Attribution:" in notice and "Changes:" in notice
    assert notice == read(SKILLS_DIR / SKILL_NAMES[0] / "LICENSE.txt")


@pytest.mark.parametrize("path", WORKFLOWS, ids=lambda p: p.name)
def test_workflow_is_least_privilege_and_pinned(path):
    text = read(path)
    assert "pull_request_target" not in text and "secrets." not in text
    assert load_yaml(text)["permissions"] == {"contents": "read"}
    uses = re.findall(r"uses:\s*(\S+)", text)
    assert uses
    for action in uses:
        assert re.fullmatch(r"actions/[\w-]+@[0-9a-f]{40}", action), action


@pytest.mark.parametrize("path", FORMS, ids=lambda p: p.name)
def test_issue_form_requires_a_privacy_confirmation(path):
    checks = [item for item in load_yaml(read(path))["body"] if item["type"] == "checkboxes"]
    assert any(option.get("required") for item in checks for option in item["attributes"]["options"])


def rules(name):
    ruleset = load_json(f".github/rulesets/{name}.json")
    assert ruleset["enforcement"] == "active"
    return ruleset, {rule["type"]: rule.get("parameters", {}) for rule in ruleset["rules"]}


def test_main_cannot_be_rewritten_or_merged_red_by_anyone():
    ruleset, found = rules("main-integrity")
    assert ruleset["bypass_actors"] == []
    assert {"deletion", "non_fast_forward", "required_linear_history"} <= set(found)
    jobs = load_yaml(read(ROOT / ".github" / "workflows" / "ci.yml"))["jobs"]
    required = [check["context"] for check in found["required_status_checks"]["required_status_checks"]]
    assert required and set(required) <= set(jobs)


def test_changes_to_main_need_the_code_owner():
    ruleset, found = rules("main-review")
    assert found["pull_request"]["require_code_owner_review"]
    assert found["pull_request"]["required_approving_review_count"] >= 1
    assert all(actor["bypass_mode"] == "pull_request" for actor in ruleset["bypass_actors"])
