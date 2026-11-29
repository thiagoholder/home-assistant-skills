# Where templates work

## Contents

- [Accepted places](#accepted-places)
- [YAML quoting](#yaml-quoting)
- [Incoming data](#incoming-data)
- [Limited templates](#limited-templates)
- [Custom templates and macros](#custom-templates-and-macros)

## Accepted places

| Place | Notes |
|---|---|
| Action data, targets, action name | Text fields in the UI; others in YAML mode |
| Template condition | Passes only on a true result |
| Template trigger | Fires when the result goes from false to true |
| Template entities and template helpers | Computed state and attributes |
| Notifications | Title and message |
| REST, command line, MQTT | Value and command templates |
| Dashboards | **Only** the Markdown card and the template visibility condition. For other cards create a template sensor |

Entity IDs and structural YAML keys usually cannot be templated.

## YAML quoting

- Quote every single-line template. Use the quote type not used inside.
- In double quotes a backslash starts an escape (`\d` breaks loading): use single quotes or a block for regular expressions.
- `>` folds lines into one; `|` keeps line breaks; a trailing `-` makes no difference to a template result.
- All lines of a block need at least the first line's indentation.

```yaml
value_template: "{{ is_state('light.kitchen', 'on') }}"
message: |
  Temperature: {{ states('sensor.outdoor_temperature') }}
```

Errors that mean missing quotes: `invalid key: "{...}"` and `found character '%' that cannot start any token`.

## Incoming data

`value` is the raw text; `value_json` exists only when the payload is valid JSON. MQTT adds `entity_id`, `name` and `this`, and distinguishes value templates (incoming) from command templates (outgoing). Use brackets for keys with dashes or spaces, or named like dict methods (`value_json['values']`). In the editor, define a sample first:

```jinja
{% set value_json = {"sensor": {"temp": "24.5"}} %}
{{ value_json.sensor.temp | float(0) }}
```

## Limited templates

Used where Home Assistant needs a value while setting an automation up: `trigger_variables`, the `enabled` option of triggers and of conditions that are not action steps, event trigger `event_type`, `event_data` and `context`, MQTT trigger `topic`, time trigger `at`.

Not available: state functions (`states`, `is_state`, `state_attr`, `has_value`, `expand`), date and time functions, several area, floor, label, device and entity name functions, `distance`, `closest`, hash and base64 functions. The [function index](function-index.md) marks these.

Variables: trigger options and trigger `enabled` see `trigger_variables` and `this`; triggers inside a wait see all earlier variables; condition `enabled` sees none.

How a mistake shows: the trigger silently never fires while the automation looks on; a top-level condition `enabled` stops the automation loading; inside a step it stops the run. Look in the log. To depend on current state, use a condition instead.

## Custom templates and macros

- Files ending in `.jinja` under `config/custom_templates/` (subfolders allowed, 5 MiB each).
- Reload with `homeassistant.reload_custom_templates`; no restart.
- `{% from 'file.jinja' import name %}` in each template that uses it; `{% include %}` inserts a whole file.
- Imported macros cannot see the caller's variables (`trigger`, `this`, `set` values): pass them as arguments.
- A macro returns text. For a real value take a `returns` argument and apply `as_function`.

```jinja
{% macro macro_is_switch(entity_id, returns) -%}
  {% do returns(entity_id.startswith('switch.')) %}
{%- endmacro %}
{% set is_switch = macro_is_switch | as_function %}
{{ is_switch('switch.fan') }}
```

## Sources

Adapted from the Home Assistant documentation (CC BY-NC-SA 4.0), summarised and reworded.

- https://www.home-assistant.io/docs/templating/
- https://www.home-assistant.io/docs/templating/where-to-use/
- https://www.home-assistant.io/docs/templating/yaml/
- https://www.home-assistant.io/docs/templating/limited-templates/
- https://www.home-assistant.io/docs/templating/custom-templates/
