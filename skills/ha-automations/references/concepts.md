# Automation concepts

## Contents

- [Parts](#parts)
- [Which tool](#which-tool)
- [Reacting to changes](#reacting-to-changes)
- [Startup, reload and restart](#startup-reload-and-restart)
- [The automation as an entity](#the-automation-as-an-entity)
- [Editor](#editor)

## Parts

A trigger (required) starts the automation, conditions (optional) decide whether to continue, actions (required) do the work. Create in **Settings** > **Automations & scenes**.

## Which tool

| Tool | Use for | Not for |
|---|---|---|
| Automation | Responding to a change | Steps you mostly start yourself |
| Script | Reusable steps started from a dashboard, Assist or automations; accepts fields | Reacting on its own |
| Scene | Applying saved states to several devices at once | Sequences, waits, decisions |
| Blueprint | The same automation for several rooms, or a community one | Something needed once |
| Helper | Storing a value, calculating one, grouping entities | Running steps |

Common combinations: automation activates a scene; several automations share a script; a toggle helper pauses an automation from a dashboard; a timer helper (with restore on start) replaces a long delay; a schedule helper replaces several time triggers (`schedule.block_started`, condition `schedule.is_on`). A timer that expires while Home Assistant is off does not fire `timer.finished` at startup.

## Reacting to changes

- A threshold trigger fires only on crossing it.
- A "dark outside" automation starts when it becomes dark, not because it is dark.
- A `state` trigger with no `from` or `to` also fires on attribute changes.
- Setting the same state again is normally no change.
- Most entity-specific triggers ignore recovery from `unavailable` or `unknown`. The `state` trigger sees it, unless its `from` excludes it.
- With `for`, only a change that lasts counts.
- A condition sees the state at evaluation time, which may differ from the triggering change.

## Startup, reload and restart

Triggers are attached at the end of startup and on save or reload. Earlier changes are lost.

| Event | Re-attached | Runs and `for` timers | `homeassistant` start trigger |
|---|---|---|---|
| Reload or save | Only changed automations | Cancelled for changed ones | Does not fire |
| Turn off and on | That automation | Cancelled | Does not fire |
| Restart | All | All cancelled | Fires |

A cancelled `for` restarts only after a new qualifying change.

## The automation as an entity

State: `on` (enabled), `off` (disabled), `unavailable` (invalid configuration). The state says nothing about whether it is running. It survives restarts unless `initial_state` is set.

Attributes: `last_triggered` (only updates when a run actually starts), `current` (runs now, including queued), `mode`, `max` (queued and parallel), `id`.

Actions: `automation.turn_on`, `automation.turn_off` (stops running actions by default), `automation.toggle`, `automation.trigger` (skips conditions by default), `automation.reload`.

## Editor

- The table can be searched, filtered (area, floor, device, entity, label, category, blueprint), grouped and bulk edited. YAML automations without `id` cannot be selected.
- Bulk **Delete selected** (selection mode, **Action** menu) is permanent and removes only automations stored in `automations.yaml` (UI-created ones); a **Delete failed** dialog counts the rest, and the others are still deleted.
- Menu offers **Edit in YAML**, **Rename** (does not change the entity ID; change it under **Settings** in the same menu), **Change mode**, **Duplicate**, **Disable**, **Delete** (irreversible), **Run actions**, **Traces**.
- Each trigger, condition and action can be renamed (`alias`), noted, disabled, duplicated, copied or moved. Undo and redo work after saving too.
- **Replace** (row menu) swaps one for another in the same place. Kept: the target (minus items the new one cannot use), options with the same name and input kind, trigger ID, trigger variables, note, **Continue on error**, disabled state, and the response variable if the new action returns one. Dropped: the name, and options the new one lacks or takes in another form. **Undo** reverts it. Blocks that contain others (**Choose**, **If-then**, **Repeat**, parallel, sequence, **Wait for a trigger**, **And**, **Or**, **Not**) cannot be replaced.
- Pasting YAML into the visual editor adds it, or asks to append or replace.
- Selecting a target that covers several entities shows how many and which are included.

## Sources

Adapted from the Home Assistant documentation (CC BY-NC-SA 4.0), summarised and reworded.

- https://www.home-assistant.io/docs/automation/
- https://www.home-assistant.io/docs/automation/basics/
- https://www.home-assistant.io/docs/automation/how-automations-react-to-changes/
- https://www.home-assistant.io/docs/automation/which-tool-to-use/
- https://www.home-assistant.io/docs/automation/building-blocks/
- https://www.home-assistant.io/docs/automation/editor/
