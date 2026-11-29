# Automation YAML and blueprints

## Contents

- [Files](#files)
- [Top-level keys](#top-level-keys)
- [Old keys](#old-keys)
- [Migrating and removing](#migrating-and-removing)
- [Reload](#reload)
- [Blueprints](#blueprints)

## Files

UI automations live in `automations.yaml`, managed by the editor: do not edit it by hand. Hand-written ones can go in labelled blocks:

```yaml
automation: !include automations.yaml
automation kitchen: !include kitchen_automations.yaml
```

Without the first line, new UI automations never appear (`New automation setup timed out`). The editor can only change automations in `automations.yaml` that have an `id`; others offer **Migrate**.

## Top-level keys

| Key | Notes |
|---|---|
| `alias`, `description` | Name and description |
| `id` | Unique text; required for UI editing and for stored traces |
| `triggers`, `actions` | Required |
| `conditions` | All must pass |
| `mode`, `max`, `max_exceeded` | See actions and modes |
| `variables` | Usable in conditions and actions |
| `trigger_variables` | Limited templates, available to triggers |
| `initial_state` | YAML only; forces on or off at startup |
| `trace.stored_traces` | Default 5 |

## Old keys

Still accepted, rewritten by the editor: `service:` is now `action:` (2024.8); `platform:` is now `trigger:`, and top-level `trigger:`, `condition:`, `action:` are now plural (2024.10).

Mixing old and new in one place is an error (`Cannot specify both ...`). Worse, pasting an old example into the YAML editor next to the new key silently drops the old part. Convert keys first. Items stay singular: `- actions:` or `- conditions:` as an item start causes `Message malformed`.

## Migrating and removing

To move manual automations into the UI, copy them into `automations.yaml` (it must stay a list) and give each a unique `id`.

To remove a YAML automation: check what uses it, delete the whole item (or its file with `!include_dir_list`), check the configuration, reload, and if it had an `id`, delete the leftover entity from the entities table.

## Reload

**Settings** > **Tools** > **YAML** > **Automations**, or `automation.reload`. Only changed automations are reloaded; their running runs and pending `for` durations are lost.

## Blueprints

Under **Settings** > **Automations & scenes** > **Blueprints**.

| Task | Notes |
|---|---|
| Import | **Import blueprint**, from forum, GitHub, gist or home-assistant.io; other addresses only if trusted. Re-using an address overrides the existing blueprint |
| Create automation | Select the blueprint, fill inputs, **Save** |
| Take control | Converts one automation into a normal one. **One way**; only for editable automations |
| Re-import | Overwrites the blueprint and can break automations using it. Needs a source URL |
| Delete | Impossible while an automation or script uses it |
| Manual update | Edit the file under `blueprints/automation/<author>/`, then reload |

A blueprint is executable logic from a third party: read its actions before importing it.

```yaml
use_blueprint:
  path: homeassistant/motion_light.yaml
  input:
    motion_entity: binary_sensor.hallway_motion
    light_target:
      entity_id: light.hallway
```

Writing blueprints is covered by the best-practices skill's blueprint guide.

## Sources

Adapted from the Home Assistant documentation (CC BY-NC-SA 4.0), summarised and reworded.

- https://www.home-assistant.io/docs/automation/yaml/
- https://www.home-assistant.io/docs/automation/using_blueprints/
