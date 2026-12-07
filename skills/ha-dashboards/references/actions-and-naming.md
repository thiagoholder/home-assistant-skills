# Actions and naming

## Actions

Supported by alert, button, entities, gauge, glance, light, Markdown, picture, picture elements, picture entity, picture glance, shortcut, tile and weather forecast cards.

| Key | When | Default |
|---|---|---|
| `tap_action` | Tap | `toggle`, or `more-info` where the entity cannot toggle |
| `hold_action` | Held half a second and released, fires once | `more-info` |
| `double_tap_action` | Double tap | `more-info` |

| `action` | Extra keys |
|---|---|
| `more-info` | `entity` to show another one |
| `toggle` | |
| `perform-action` | `perform_action`, `target`, `data` |
| `navigate` | `navigation_path`, `navigation_replace` |
| `url` | `url_path` |
| `assist` | `pipeline_id`, `start_listening` |
| `none` | |

`confirmation` is `true` or an object with `text`, `title`, `confirm_text`, `dismiss_text` and `exemptions` (`user:` IDs that skip it).

```yaml
tap_action:
  action: perform-action
  perform_action: script.restart_router
  confirmation:
    text: Restart the router?
```

Templates are not allowed in actions; call a script that does the templating.

## Naming

The default name combines parent device (child devices), device and entity name. The device part is left out when the entity has its own area. A main entity shows just the device name; an entity without a device shows its own name. Area and floor are never part of the default name; add them with `name`. Rename the entity or device to change it everywhere; set `name` to change one card or badge. In a card with several entities, such as the entities card, `name` is set per entity.

`name` accepts a string, an object, or a list of objects joined with spaces (missing parts are skipped):

| `type` | Shows |
|---|---|
| `entity` | Entity name only (device name for a main entity) |
| `device`, `parent_device` | Device or parent device |
| `area`, `floor` | Where it is |
| `text` | The `text` value |

```yaml
type: tile
entity: media_player.living_room_tv
name:
  - type: area
  - type: device
```

## Sources

Adapted from the Home Assistant documentation (CC BY-NC-SA 4.0), summarised and reworded.

- https://www.home-assistant.io/dashboards/actions/
- https://www.home-assistant.io/dashboards/naming/
