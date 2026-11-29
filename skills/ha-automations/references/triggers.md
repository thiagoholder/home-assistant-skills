# Triggers and durations

## Contents

- [Choosing](#choosing)
- [Types](#types)
- [Several triggers](#several-triggers)
- [IDs, variables, disabling, merging](#ids-variables-disabling-merging)
- [Sun](#sun)
- [Durations](#durations)

## Choosing

Prefer the trigger named after what should happen (`door.opened`, temperature or power crossed threshold): it handles details such as unit conversion. Generic `state` and `numeric_state` triggers remain for exact states, attributes and cases with no specific trigger. Each trigger has its own page at `https://www.home-assistant.io/triggers/<key>/`; fetch it instead of guessing option names.

## Types

| Purpose | Key or page |
|---|---|
| Entity-specific | `<domain>.<name>` with `target` and `options` |
| State, numeric state, template | `state`, `numeric_state`, `template` |
| Time | `time`, `time_pattern`, sun triggers, calendar |
| Events and external | `event`, `event.received` for event entities, `webhook`, `mqtt`, `tag`, `conversation` (sentence), `persistent_notification`, `geo_location` |
| System | `homeassistant` (start, shutdown), `homeassistant.restart_required` |
| Presence | `zone.entered`, `zone.left` (older `zone` form still works) |
| Device | `device` |

In a `time_pattern` trigger a bare number is an exact value: `minutes: 5` fires once an hour, `minutes: "/5"` every five minutes.

## Several triggers

Any one of them starts the run; the mode decides what happens if it is already running. One trigger may watch several entities. To branch on which fired, use the **Triggered by** condition (`condition: trigger`). To require two things together, add a trigger per change plus conditions.

With a multi-entity target, `options.behavior` is `each` (default), `first` (again only after none matches) or `all` (when the last one matches). `first` and `all` skip unavailable and unknown targets.

## IDs, variables, disabling, merging

```yaml
triggers:
  - trigger: state
    id: door_open
    entity_id: binary_sensor.front_door
    to: "on"
    variables:
      door_name: "{{ trigger.to_state.name }}"
```

- Without `id`, the ID is the position in the list. IDs need not be unique, though the editor warns. The editor can generate and edit them.
- `variables` on a trigger are set when it fires and may use `trigger`.
- `trigger_variables` (automation level) are available while attaching triggers, accept only limited templates, and do not re-apply when they change. Meant for blueprint inputs.
- `enabled: false` disables one trigger. A limited template or blueprint input also works, evaluated only when triggers are attached.
- A trigger list item holding only `triggers:` is flattened into the list (2024.10+), useful with the blueprint trigger selector.

## Sun

Sunrise and sunset take an offset (negative is before). For twilight prefer `sun.dawn`, `sun.dusk` or an elevation threshold, because twilight length changes with the season. Civil twilight lies between 0 and -6 degrees, nautical -6 to -12, astronomical -12 to -18.

## Durations

Used by `for`, `delay` and wait timeouts:

| Form | Meaning |
|---|---|
| `300` | seconds |
| `"00:01:30"` | HH:MM:SS |
| `"01:30"` | **hours and minutes**, not minutes and seconds |
| mapping | `days`, `hours`, `minutes`, `seconds`, `milliseconds` |

- Device triggers and conditions accept only the mapping.
- Most entity-specific blocks expect `for` under `options:` and do not accept templates there.
- Templates are accepted in `for` of `state`, `numeric_state` and `template` triggers and the `state` condition, and in delay and wait timeouts.

```yaml
for: "{{ states('input_number.delay_in_seconds') | int(60) }}"
```

- Milliseconds or templated mapping values on state blocks, and templated delays, switch the editor to YAML.

## Sources

Adapted from the Home Assistant documentation (CC BY-NC-SA 4.0), summarised and reworded.

- https://www.home-assistant.io/docs/automation/trigger/
- https://www.home-assistant.io/docs/automation/durations/
