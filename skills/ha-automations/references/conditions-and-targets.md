# Conditions and targets

## Contents

- [Conditions](#conditions)
- [Combining](#combining)
- [Disabling](#disabling)
- [Targets](#targets)
- [Coverage](#coverage)
- [Several targets](#several-targets)
- [Exclusions and YAML](#exclusions-and-yaml)

## Conditions

A condition tests the present moment. Integration conditions are named after what they check (`light.is_on`); built-in ones (`state`, `numeric_state`, `time`, `template`, and others) work across integrations. Pages: `https://www.home-assistant.io/conditions/<key>/`.

Exact behaviour worth remembering:

- `above` and `below` exclude the threshold value itself.
- `numeric_state` fails when the value (or a threshold entity) is unavailable or unknown.
- A `template` condition passes only on a true result; `on`, `yes` or `1` do not pass.
- A condition that raises an error does not pass and logs a warning.
- `state` with `for` counts from startup after a restart.
- A `time` range may cross midnight, but `weekday` checks the current day. "Friday 22:00 to Saturday 06:00" needs two time conditions inside `or`.

## Combining

Listed conditions must all pass. Use `or`, `not` (none inside may pass) and `and` blocks to combine otherwise. Between actions, a condition step stops the rest of the sequence; `if` and `choose` branch.

## Disabling

`enabled: false` makes a condition count as absent. In the top-level `conditions` list `enabled` takes a limited template evaluated once at load, without `trigger`, `this` or `variables`. A condition used as an action step accepts a normal template.

## Targets

A target is what a trigger watches, a condition checks or an action controls: any mix of entity, device (including child devices), area, floor or label. Label targets include entities of labelled devices and areas. Membership updates live as things change.

## Coverage

For device, area, floor and label targets, an entity counts only if it belongs there and the block can work with it. Excluded:

- other domains or device classes than the block handles;
- hidden entities;
- configuration and diagnostic entities, unless the targeted label is on the entity itself (battery blocks do include them);
- entities moved to another area than their device, when targeting the device's area;
- for triggers and conditions, members of old-style `group.*` groups.

A directly selected entity is always included. A target that matches nothing is skipped silently.

## Several targets

| Block | `options.behavior` | Notes |
|---|---|---|
| Trigger | `each` (default), `first`, `all` | With `for`: timed per entity for `each`, once for the set otherwise |
| Condition | `any` (default), `all` | Unavailable and unknown are ignored. **If all are, `any` fails and `all` passes** |
| Action | - | Acts on every target |

That last condition rule matters for safety checks: "all windows closed" passes when the window hub is offline.

Trigger data describes the single entity that changed, not the whole target.

## Exclusions and YAML

Keys: `entity_id`, `device_id`, `area_id`, `floor_id`, `label_id`, each one ID or a list, using IDs rather than names. `exclude` takes the same keys, applies to all targets, cannot nest, cannot be used alone and cannot use `all` or `none`. An entity excluded through an area, device, floor or label cannot be added back individually. Excluding a group excludes only the group entity, except that actions excluding an old-style group also exclude its members.

Actions (only) accept `entity_id: all` or `none`; `none` also works for the other keys, handy in templates.

```yaml
- action: light.turn_on
  target:
    floor_id: ground_floor
    exclude:
      area_id: kitchen
      label_id: night_light
```

## Sources

Adapted from the Home Assistant documentation (CC BY-NC-SA 4.0), summarised and reworded.

- https://www.home-assistant.io/docs/automation/condition/
- https://www.home-assistant.io/docs/automation/targets/
