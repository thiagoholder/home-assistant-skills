# Trigger data, `this` and `context`

## Availability

`trigger` exists in conditions and actions of a triggered run. A manual run or `automation.trigger` has none: `trigger.platform` is `None` and other properties fail. Inspect real data in the trace (**Changed variables**) or the editor's **Triggered** message.

## All triggers

| Property | Value |
|---|---|
| `trigger.platform` | Type, or the full key for dotted triggers (`light.turned_on`) |
| `trigger.id` | Trigger ID; equals `idx` when unset |
| `trigger.idx` | Position as a **string**: compare with `"0"` |
| `trigger.alias` | Alias or `None` |
| `trigger.description` | Short text (absent for sentence and persistent notification) |

## By type

| Type | Extra properties |
|---|---|
| Entity-specific | `entity_id`, `from_state`, `to_state`, `for` |
| `state` | `entity_id`, `from_state` (`None` if new), `to_state` (`None` if removed), `for`, `attribute` |
| `numeric_state` | `entity_id`, `above`, `below` (an entity ID if the threshold is an entity), `from_state`, `to_state`, `for` |
| `template` | `entity_id`, `from_state`, `to_state`, `for`; all state fields are `None` when time caused the change |
| `event` | `event.event_type`, `event.data`, `event.context` |
| `mqtt` | `topic`, `payload`, `payload_json` (valid JSON only), `qos` |
| `webhook` | `webhook_id`, `json`, `data` (form), `query` |
| `time` | `now`, `entity_id` when the time came from an entity |
| `time_pattern` | `now` (UTC when firing every second: use `as_local`) |
| `sun` (old form) | `event`, `offset` |
| `sun.*` | `description`; `type` for dawn and dusk; `period` for golden and blue hour |
| calendar | `entity_id`, `event`, `offset`, `calendar_event.summary`, `.start`, `.end`, `.all_day`, `.description`, `.location`, `.status`, `.uid`, `.rrule`, `.recurrence_id`. All-day `end` is the following day |
| `conversation` | `sentence`, `slots`, `details`, `device_id`, `satellite_id`, `user_input` |
| `tag` | `event.data.tag_id`, `.name`, `.device_id` |
| `zone` (old form) | `entity_id`, `from_state`, `to_state`, `zone`, `event` (`enter` or `leave`) |
| `geo_location` | as zone, plus `source` |
| `persistent_notification` | `update_type`, `notification.notification_id`, `.title`, `.message`, `.created_at` |
| `homeassistant` | `event` (`start`, `shutdown`) |
| `device` | Properties of the underlying trigger; `platform` is usually `device` |
| `moon.phase_changed` | `phase`, `previous_phase` |

## `this`

The automation's state object as it was at trigger time; it does not change during the run. Useful: `this.entity_id`, `this.attributes.friendly_name`, `.last_triggered` (previous run, or `None`), `.current` (runs already existing), `.id`. Also usable in `trigger_variables`.

## `context`

Only in actions and scripts: `context.id`, `context.parent_id`, `context.user_id` (empty in automations). To know which user caused a run, use `trigger.to_state.context.user_id` or `trigger.event.context.user_id`.

## Example

```yaml
triggers:
  - trigger: state
    entity_id:
      - light.closet
      - light.pantry
    to: "on"
    for: "00:10:00"
actions:
  - action: light.turn_off
    target:
      entity_id: "{{ trigger.entity_id }}"
```

Where one automation mixes trigger types, guard on `trigger.platform` or `trigger.id` before reading type-specific properties.

## Sources

Adapted from the Home Assistant documentation (CC BY-NC-SA 4.0), summarised and reworded.

- https://www.home-assistant.io/docs/automation/trigger-data/
