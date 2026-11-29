# Actions, building blocks and modes

## Contents

- [Actions](#actions)
- [Response data](#response-data)
- [Templates in actions](#templates-in-actions)
- [Building blocks and step options](#building-blocks-and-step-options)
- [Modes](#modes)
- [When a run stops](#when-a-run-stops)
- [Patterns](#patterns)

## Actions

Steps run in order; a failing step stops the rest unless it has `continue_on_error: true`. An action has `action`, optional `target` and `data`. Pages: `https://www.home-assistant.io/actions/<key>/`. Try one in **Settings** > **Tools** > **Actions**.

Built-in actions usable only as steps: fire a manual event (`event:`) and `set_conversation_response`. The old `scene:` shortcut equals `scene.turn_on`.

## Response data

Store it with `response_variable`. Some actions require it (`calendar.get_events`), some allow it (`conversation.process`), most reject it and fail if it is given. Entity actions return one entry per entity ID, even for a single target. Scripts return data with `stop` and `response_variable`; call `script.<name>` directly, since `script.turn_on` does not wait or return data.

```yaml
- action: calendar.get_events
  target:
    entity_id: calendar.school
  data:
    duration:
      hours: 24
  response_variable: agenda
- action: notify.send_message
  target:
    entity_id: notify.family
  data:
    message: "{{ agenda['calendar.school'].events | count }} events today"
```

## Templates in actions

Templates may supply the action name, target, individual options or the whole `data` mapping. Text fields accept them in the UI; the rest needs YAML mode.

## Building blocks and step options

Blocks control flow: condition, delay, wait for a trigger, wait for a template, if, choose, repeat, sequence, parallel, variables, stop. Pages: `https://www.home-assistant.io/building-blocks/`.

Every step accepts `alias`, `enabled` (a template evaluated each time the step runs; a render error stops the run) and `continue_on_error` (not on conditions; it does not hide configuration errors such as a broken template). In blueprints set `enabled` directly from a boolean input.

An unavailable or missing target does not fail an action. An action does fail when a directly selected entity does not support it, or when response data is expected and no target matches.

## Modes

| `mode` | A new start while running |
|---|---|
| `single` (default) | Ignored, logs `Already running` |
| `restart` | Stops the current run, including delays and waits, and starts over, if conditions pass |
| `queued` | Waits its turn, if conditions pass at that moment |
| `parallel` | Runs alongside |

`max` applies to `queued` (running plus waiting) and `parallel`: default 10, minimum 2. Beyond it, `Maximum number of runs exceeded`. `max_exceeded` sets that message's log level, or `silent`. Blueprint automations have no mode option in the editor.

## When a run stops

Restart of Home Assistant (nothing resumes), saving or reloading that automation, turning it off. Changing its entity ID keeps runs going but loses pending `for` durations.

## Patterns

Long wait that survives restarts: timer helper with restore on start, `timer.start` in one automation, the rest in a second one triggered by `timer.finished`. Suitable when one wait runs at a time and later steps need no trigger data.

Throttle to once per five minutes:

```yaml
mode: single
max_exceeded: silent
triggers:
  - trigger: state
    entity_id: binary_sensor.doorbell
    to: "on"
actions:
  - action: notify.send_message
    target:
      entity_id: notify.family
    data:
      message: Doorbell
  - delay:
      minutes: 5
```

## Sources

Adapted from the Home Assistant documentation (CC BY-NC-SA 4.0), summarised and reworded.

- https://www.home-assistant.io/docs/automation/action/
- https://www.home-assistant.io/docs/automation/modes/
