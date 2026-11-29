# Debugging templates

## Contents

- [Method](#method)
- [Works in Tools, not elsewhere](#works-in-tools-not-elsewhere)
- [Undefined values](#undefined-values)
- [Types and conversion](#types-and-conversion)
- [Syntax](#syntax)
- [Other](#other)

## Method

1. For automations and scripts, open the trace: it shows the failing step.
2. Render in **Settings** > **Tools** > **Template**, which shows result, result type, warnings and what the template listens to.
3. Reduce to the smallest piece and add one step at a time.
4. Inspect with `typeof` and `tojson`.

## Works in Tools, not elsewhere

- `trigger` and `this` do not exist in the editor: set sample values there, and remove them afterwards.
- A true result in the editor does not fire a template trigger: it needs a change from false to true.
- Literal `{{ }}` in output means the field does not take templates.
- An entity not listed under "listens to" will not cause updates.

## Undefined values

Printing an undefined value only warns and renders empty; using it further raises.

| Message | Fix |
|---|---|
| `'foo' is undefined` | Spelling, `set` order, or a context-only variable |
| `'dict object' has no attribute 'foo'` | `data.get('foo', default)` or `'foo' in data` |
| `'None' has no attribute 'state'` | Wrong entity ID; use `states()` |
| `No first item, sequence was empty` | `\| default(...)` or check the length |

## Types and conversion

| Message | Fix |
|---|---|
| `can only concatenate str (not "int") to str`, `unsupported operand type(s)` | Convert the state first |
| `'>' not supported between instances of 'str' and 'int'` | Convert before comparing |
| `float got invalid input 'unavailable' ... but no default was specified` (also `int`, `round`, `strptime`, `as_timestamp`, `timestamp_*`) | Give a default or check `has_value` (states only) |
| `object of type 'generator' has no len()` | Add `\| list` |

## Syntax

| Message | Fix |
|---|---|
| `expected token 'end of statement block'` / `'end of print statement'` | Typo, missing comma, bracket or quote; `is not`, never `not is` |
| `Unexpected end of template` | Close `if`, `for`, `set`, `macro` |
| `tag name expected` | Empty `{% %}` |
| `No test named ...` / `No filter named ...` | Check the name in the function index; tests are lowercase. Inside an untaken branch it only fails later |

## Other

| Message | Fix |
|---|---|
| `Invalid entity ID` | Lowercase ID from **Tools** > **States** |
| `Use of 'states' is not supported in limited templates` | Move the logic to `variables` or a condition |
| `access to attribute 'append' ... is unsafe` | Build a new list (`items + ['x']`, `namespace`) |
| `Template output exceeded maximum size of 262144 characters` | Return less |
| `invalid key` while loading YAML | Quote the template |

When asking for help, give the template, expected and actual result, and entity IDs, after removing personal information.

## Sources

Adapted from the Home Assistant documentation (CC BY-NC-SA 4.0), summarised and reworded.

- https://www.home-assistant.io/docs/templating/debugging/
- https://www.home-assistant.io/docs/templating/errors/
