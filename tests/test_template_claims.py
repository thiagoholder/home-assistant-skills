"""Behaviour the templating skill states that plain sandboxed Jinja can prove."""

from __future__ import annotations

import pytest
from jinja2.exceptions import SecurityError
from jinja2.sandbox import ImmutableSandboxedEnvironment

ENV = ImmutableSandboxedEnvironment(extensions=["jinja2.ext.loopcontrols"])


def render(source: str, **variables) -> str:
    return ENV.from_string(source).render(**variables).strip()


def test_filters_bind_tighter_than_math():
    assert render("{{ (10 / 3) | round(2) }}") == "3.33"
    assert render("{{ 10 / 3 | round(2) }}").startswith("3.3333333")


def test_loop_assignment_does_not_escape_but_namespace_does():
    lost = "{% set n = 0 %}{% for x in items %}{% set n = n + 1 %}{% endfor %}{{ n }}"
    kept = "{% set ns = namespace(n=0) %}{% for x in items %}{% set ns.n = ns.n + 1 %}{% endfor %}{{ ns.n }}"
    assert render(lost, items=[1, 2, 3]) == "0"
    assert render(kept, items=[1, 2, 3]) == "3"


def test_default_does_not_replace_none_without_second_argument():
    assert render("{{ value | default('x') }}", value=None) == "None"
    assert render("{{ value | default('x', true) }}", value=None) == "x"


def test_text_compares_alphabetically():
    assert render("{{ '6' > '10' }}") == "True"


def test_iterables_cannot_be_counted():
    with pytest.raises(TypeError):
        render("{{ items | select('odd') | count }}", items=[1, 2, 3])
    assert render("{{ items | select('odd') | list | count }}", items=[1, 2, 3]) == "2"


def test_sandbox_blocks_mutation():
    with pytest.raises(SecurityError):
        render("{{ items.append(1) }}", items=[])
