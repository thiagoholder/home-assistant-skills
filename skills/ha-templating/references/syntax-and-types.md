# Syntax and types

## Contents

- [Delimiters and expressions](#delimiters-and-expressions)
- [Operators, filters, tests](#operators-filters-tests)
- [Whitespace](#whitespace)
- [Types](#types)
- [Result type](#result-type)
- [Conditions and loops](#conditions-and-loops)
- [Python methods](#python-methods)

## Delimiters and expressions

`{{ ... }}` outputs a value, `{% ... %}` runs logic, `{# ... #}` comments. Literals: text in either quote, numbers, `true`, `false`, `none`, lists, dictionaries. Reach attributes with dots or brackets; brackets are required for names that dots cannot express, such as `states.device_tracker['2008_gmc']`.

## Operators, filters, tests

- Math `+ - * / // % **`, comparison `== != < <= > >=`, logic `and or not in`, concatenation `~`.
- Filters chain left to right with `|`. Many also work as functions (`float(x, 0)` equals `x | float(0)`).
- Tests use `is` and `is not`, in lowercase: `is none`, `is number`, `is defined`.

```jinja
{{ (10 / 3) | round(2) }}
{{ 10 / 3 | round(2) }}
```

The first gives `3.33`; the second rounds only the `3`.

## Whitespace

`-` inside a delimiter strips all whitespace on that side: `{%-`, `-%}`, `{{-`, `-}}`. Home Assistant already trims the start and end of every result, so trimming matters for the middle: use it for sensor values and one-line text.

```jinja
The door is
{%- if is_state('binary_sensor.door', 'on') %} open{% else %} closed{% endif %}.
```

## Types

`str`, `int`, `float`, `bool`, `none`, list, dict, iterable, datetime. Convert with `float(default)`, `int(default)`, `bool(default)`, `string`, `list`. Without a default, a failed conversion raises. Inspect with `typeof`; test with `number`, `string`, `boolean`, `integer`, `float`, `list`, `set`, `tuple`, `iterable`, `mapping`, `none`, `defined`. Text counts as iterable but not as a list.

Text compares alphabetically (`'6' > '10'` is true), and `+` concatenates it.

## Result type

The final output is converted to what it looks like: integers, floats, `True`, `False`, `None`, lists, dicts, sets, tuples. These stay text: leading zeros (`01234`), scientific notation, lowercase `true`, `false`, `none`. Comma-separated numbers become a tuple. A sensor state holds at most 255 characters; put longer content in an attribute. Output is limited to 262144 characters.

## Conditions and loops

`if` / `elif` / `else` / `endif`, and inline `a if test else b`. `for` supports a filter (`for x in items if x.state == 'on'`), `break`, `continue`, and `loop.first`, `loop.last`, `loop.index` (from 1), `loop.index0`, `loop.length`.

```jinja
{% set ns = namespace(count=0) %}
{% for light in states.light if light.state == 'on' %}
  {% set ns.count = ns.count + 1 %}
{% endfor %}
{{ ns.count }}
```

## Python methods

- Text: `split`, `replace`, `lower`, `upper`, `title`, `capitalize`, `strip`, `startswith`, `endswith`, `find`, `index`, `count`, `join`, `format`.
- Lists: `index`, `count`.
- Dicts: `items`, `keys`, `values`, `get(key, default)`. Use `data['values']` when a key collides with a method name.
- Datetimes: parts, `weekday()` (Monday 0), `isoweekday()`, `strftime`.

The environment is sandboxed: `append`, `extend`, `insert`, `remove`, `pop`, `sort`, `reverse`, `clear`, `update`, `setdefault` and `add` raise `SecurityError`. Build new values: `items + ['x']`, `| sort`, `| reverse | list`, `| reject(...) | list`. There is no `import`, `print`, `while` or f-string.

## Sources

Adapted from the Home Assistant documentation (CC BY-NC-SA 4.0), summarised and reworded.

- https://www.home-assistant.io/docs/templating/introduction/
- https://www.home-assistant.io/docs/templating/syntax/
- https://www.home-assistant.io/docs/templating/types/
- https://www.home-assistant.io/docs/templating/loops-and-conditions/
- https://www.home-assistant.io/docs/templating/python-methods/
