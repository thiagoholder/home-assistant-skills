# States, entities and time

## Contents

- [Reading states](#reading-states)
- [State object](#state-object)
- [Finding entities](#finding-entities)
- [When templates update](#when-templates-update)
- [`this` and `trigger`](#this-and-trigger)
- [Dates and times](#dates-and-times)

## Reading states

| Function | Missing entity gives |
|---|---|
| `states('sensor.x')` | `'unknown'` |
| `state_attr('sensor.x', 'a')` | `none` |
| `is_state(id, value)`, `is_state_attr(id, attr, value)` | false |
| `has_value(id)` | false, also for `unknown` and `unavailable` |

`unknown`: the entity exists without a value. `unavailable`: it cannot be reached. Check actual names under **Settings** > **Tools** > **States**.

Entity IDs are lowercase letters, digits and underscores; dot or bracket access raises `Invalid entity ID` for anything else, while the functions simply return nothing.

## State object

`states.<domain>.<object_id>` offers `state`, `state_with_unit` (templates only, rounded as displayed), `attributes`, `name` (full name, including the device name by default; `entity_name()` gives only the entity part, same as `name` for an entity without a unique ID), `entity_id`, `domain`, `object_id`, `last_changed`, `last_updated`, `last_reported` (all UTC) and `context`. For a missing entity the object is `none`, so check before going deeper.

## Finding entities

`states.light` iterates a domain. `area_entities`, `device_entities`, `label_entities`, `floor_entities` and `integration_entities` list members; each family has reverse lookups such as `area_devices` or `area_name`.

```jinja
{{ area_entities('bedroom')
   | select('match', 'light\\.')
   | select('is_state', 'on')
   | map('state_attr', 'friendly_name')
   | list }}
```

## When templates update

Where a template is watched (template entity, template trigger, Markdown card, editor):

- A directly named entity re-renders it immediately.
- Iterating a domain re-renders at most once per second.
- Iterating all states re-renders at most once per minute (a bare `states | count` only on add or remove).
- `now`, `utcnow`, `today_at`, `relative_time`, `time_since`, `time_until` re-render every minute.
- A template that reads no entity and no time function renders once.

A template in an action runs only when the action runs.

## `this` and `trigger`

`this` is the entity's own state (template entities, some automation contexts). `trigger` exists in triggered automations and trigger-based templates. Neither exists in the template editor: define sample values with `{% set %}`.

A template entity that changes its own value on every render creates a loop, which Home Assistant stops with `Template loop detected`. Use a counter helper to count.

```jinja
{{ states('sensor.outdoor_temperature') if has_value('sensor.outdoor_temperature')
   else this.state | float(none) }}
```

## Dates and times

| Need | Use |
|---|---|
| Now, local or UTC | `now()`, `utcnow()` |
| A time today | `today_at('22:00')` |
| Format | `.strftime('%H:%M')`; names from `%A`, `%B` are always English |
| Parse | `strptime(text, format)`, or the forgiving `as_datetime` |
| To timestamp | `as_timestamp(value)` |
| Timestamp to text | `timestamp_local`, `timestamp_utc`, `timestamp_custom` (they return text) |
| Human duration | `time_since`, `time_until`, `timedelta_string` |
| Local time of a state | `as_local(states.sensor.x.last_changed)` |

Rules:

- Subtracting datetimes gives a timedelta: call `.total_seconds()`.
- Comparing a datetime with time zone against one without raises. `as_datetime` and `strptime` (without `%z`) return naive values: wrap with `as_local` or compare timestamps.
- Adding a `timedelta` keeps the clock time across daylight saving changes. For exact elapsed hours start from `utcnow()` or subtract `as_timestamp` values.
- Never compare date strings alphabetically.

```jinja
{% set door = states.binary_sensor.front_door %}
{{ door is not none and (now() - door.last_changed).total_seconds() > 600 }}
```

`last_changed` resets on restart, so long durations measured this way are unreliable.

## Sources

Adapted from the Home Assistant documentation (CC BY-NC-SA 4.0), summarised and reworded.

- https://www.home-assistant.io/docs/templating/states/
- https://www.home-assistant.io/docs/templating/dates-and-times/
