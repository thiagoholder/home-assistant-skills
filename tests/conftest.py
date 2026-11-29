"""Shared helpers: where things live and how to read the skills."""

from __future__ import annotations

import json
import re
import sys
from pathlib import Path
from typing import Iterator

import yaml

ROOT = Path(__file__).resolve().parents[1]
SKILLS_DIR = ROOT / "skills"
sys.path.insert(0, str(ROOT / "tools"))

SKILL_NAMES = (
    "ha-automations",
    "ha-dashboards",
    "ha-energy",
    "ha-maintenance",
    "ha-organization",
    "ha-templating",
)

FENCE = re.compile(r"^([ \t]*)```([\w-]*)[ \t]*\n(.*?)^\1```[ \t]*$", re.S | re.M)


def load_json(relative: str) -> dict:
    return json.loads((ROOT / relative).read_text(encoding="utf-8"))


def read(path: Path) -> str:
    return path.read_text(encoding="utf-8")


def skill_dirs() -> list[Path]:
    return sorted(path for path in SKILLS_DIR.iterdir() if path.is_dir())


def skill_markdown() -> list[Path]:
    return sorted(path for skill in skill_dirs() for path in skill.rglob("*.md"))


def front_matter(path: Path) -> tuple[dict, str]:
    found = re.match(r"\A---\n(.*?)\n---\n(.*)\Z", read(path), re.S)
    assert found, f"{path} has no front matter"
    return yaml.safe_load(found.group(1)), found.group(2)


def fences(language: str) -> Iterator[tuple[Path, int, str]]:
    """Every fenced block of one language in the skills, with its start line."""
    for path in skill_markdown():
        text = read(path)
        for found in FENCE.finditer(text):
            if found.group(2) != language:
                continue
            indent = len(found.group(1))
            body = "\n".join(line[indent:] for line in found.group(3).split("\n"))
            yield path, text[: found.start()].count("\n") + 1, body


def block_id(item: tuple[Path, int, str]) -> str:
    path, line, _ = item
    return f"{path.relative_to(SKILLS_DIR).as_posix()}:{line}"


class HomeAssistantLoader(yaml.SafeLoader):
    """Accept Home Assistant tags such as !input and !include."""


HomeAssistantLoader.add_multi_constructor("!", lambda loader, suffix, node: f"!{suffix}")


def load_yaml(text: str):
    return yaml.load(text, Loader=HomeAssistantLoader)
