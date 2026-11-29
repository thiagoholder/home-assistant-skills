"""Examples in the skills must parse, use current syntax and invent nothing."""

from __future__ import annotations

import re

import pytest
from jinja2 import Environment, nodes

from conftest import SKILLS_DIR, block_id, fences, load_yaml, read

YAML_BLOCKS = list(fences("yaml"))
JINJA_BLOCKS = list(fences("jinja"))
EXTENSIONS = ["jinja2.ext.do", "jinja2.ext.loopcontrols"]
ENV = Environment(extensions=EXTENSIONS)


def walk(node):
    """Every mapping and scalar in a parsed YAML document."""
    yield node
    if isinstance(node, dict):
        for value in node.values():
            yield from walk(value)
    elif isinstance(node, list):
        for value in node:
            yield from walk(value)


def templates():
    """Jinja blocks, plus the templates embedded in YAML strings."""
    for item in JINJA_BLOCKS:
        yield block_id(item), item[2]
    for item in YAML_BLOCKS:
        for node in walk(load_yaml(item[2])):
            if isinstance(node, str) and ("{{" in node or "{%" in node):
                yield block_id(item), node


TEMPLATES = list(templates())


def test_there_are_examples_to_check():
    assert len(YAML_BLOCKS) >= 15 and len(JINJA_BLOCKS) >= 15


@pytest.mark.parametrize("item", YAML_BLOCKS, ids=block_id)
def test_yaml_parses(item):
    assert load_yaml(item[2]) is not None


@pytest.mark.parametrize("label,source", TEMPLATES, ids=[label for label, _ in TEMPLATES])
def test_template_parses(label, source):
    ENV.parse(source)


def function_names() -> set[str]:
    index = read(SKILLS_DIR / "ha-templating" / "references" / "function-index.md")
    return set(re.findall(r"^- \[`([\w]+)`\]", index, re.M))


def used_names(source: str) -> set[str]:
    """Names of filters, tests and global functions a template relies on."""
    tree = ENV.parse(source)
    local = {macro.name for macro in tree.find_all(nodes.Macro)}
    local |= {arg.name for macro in tree.find_all(nodes.Macro) for arg in macro.args}
    for imported in tree.find_all(nodes.FromImport):
        local |= {name if isinstance(name, str) else name[1] for name in imported.names}
    for assign in tree.find_all(nodes.Assign):
        if isinstance(assign.target, nodes.Name):
            local.add(assign.target.name)

    names = {node.name for kind in (nodes.Filter, nodes.Test) for node in tree.find_all(kind)}
    for call in tree.find_all(nodes.Call):
        if isinstance(call.node, nodes.Name):
            names.add(call.node.name)
    # Filters and tests passed by name, as in map('float') or select('has_value').
    for node in tree.find_all(nodes.Filter):
        position = {"map": 0, "select": 0, "reject": 0, "selectattr": 1, "rejectattr": 1}.get(node.name)
        if position is not None and len(node.args) > position and isinstance(node.args[position], nodes.Const):
            names.add(node.args[position].value)
    return names - local


def test_function_index_is_complete_enough():
    names = function_names()
    assert len(names) > 150
    assert {"states", "state_attr", "has_value", "area_entities", "average"} <= names


@pytest.mark.parametrize("label,source", TEMPLATES, ids=[label for label, _ in TEMPLATES])
def test_templates_only_use_documented_functions(label, source):
    known = function_names() | set(ENV.filters) | set(ENV.tests) | set(ENV.globals)
    unknown = used_names(source) - known
    assert not unknown, f"undocumented in the function reference: {sorted(unknown)}"


@pytest.mark.parametrize("item", YAML_BLOCKS, ids=block_id)
def test_yaml_uses_current_syntax(item):
    for node in walk(load_yaml(item[2])):
        if not isinstance(node, dict):
            continue
        assert "service" not in node, "use action:, not service:"
        assert "color_temp" not in node, "use color_temp_kelvin"
        assert "device_id" not in node, "examples use entity_id or area_id"
        assert not ("platform" in node and ("to" in node or "at" in node)), "use trigger:, not platform:"
        for old in ("trigger", "condition", "action"):
            assert not isinstance(node.get(old), list), f"use {old}s: for lists"


def automations():
    for item in YAML_BLOCKS:
        document = load_yaml(item[2])
        if isinstance(document, dict) and "triggers" in document and "actions" in document:
            yield item


@pytest.mark.parametrize("item", list(automations()), ids=block_id)
def test_automation_examples_are_well_formed(item):
    document = load_yaml(item[2])
    assert document.get("mode", "single") in {"single", "restart", "queued", "parallel"}
    for trigger in document["triggers"]:
        assert "trigger" in trigger or "triggers" in trigger
    for condition in document.get("conditions", []):
        assert "condition" in condition


def test_dashboard_examples_use_real_card_and_feature_types():
    references = SKILLS_DIR / "ha-dashboards" / "references"
    cards = set(re.findall(r"/dashboards/([\w-]+)/\)", read(references / "card-index.md")))
    features = set(re.findall(r"`([a-z]+(?:-[a-z]+)*)`", read(references / "features.md").split("| Domain |")[1]))
    checked = 0
    for path, line, body in YAML_BLOCKS:
        if "ha-dashboards" not in path.parts:
            continue
        for node in walk(load_yaml(body)):
            if not isinstance(node, dict):
                continue
            for card in node.get("cards") or []:
                if isinstance(card, dict) and "type" in card:
                    assert card["type"] in cards, f"{path.name}:{line} unknown card {card['type']}"
                    checked += 1
            for feature in node.get("features") or []:
                assert feature["type"] in features, f"{path.name}:{line} unknown feature {feature['type']}"
                checked += 1
    assert checked >= 5
