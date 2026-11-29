# Badges

Small widgets above the cards of a view (not in panel or sidebar views). Add in edit mode with **+**; hover > three dots > **Delete** removes. They support visibility conditions like cards.

| `type` | Required | Notes |
|---|---|---|
| `entity` | `entity` | `name`, `icon`, `color`, `show_entity_picture`, `show_name` (default off), `show_icon`, `show_state`, `state_content`, `time_format`, actions (tap opens more info) |
| `alert` | `entity` | Only alarm panel, binary sensor, cover or lock. `alert_color`, `clear_color`, `pulse`. Add a visibility condition to hide it when clear |
| `shortcut` | `tap_action` | `text`, `icon`, `color`; label and icon derive from the action |
| `entity-filter` | `entities`, and `conditions` or `state_filter` | Shows only entities that match; entries may set `type`, `name`, `icon`, `image` |

```yaml
badges:
  - type: entity
    entity: sensor.outdoor_temperature
    show_name: true
  - type: shortcut
    text: Good night
    color: indigo
    tap_action:
      action: perform-action
      perform_action: script.good_night
```

Heading cards have their own, smaller badges of type `entity` (state hidden by default) or `button` (`icon`, `text`, `color`, actions).

## Sources

Adapted from the Home Assistant documentation (CC BY-NC-SA 4.0), summarised and reworded.

- https://www.home-assistant.io/dashboards/badges/
