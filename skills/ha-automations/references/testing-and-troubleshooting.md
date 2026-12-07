# Testing and troubleshooting

## Contents

- [Testing](#testing)
- [Traces](#traces)
- [Does not start](#does-not-start)
- [Starts but nothing happens](#starts-but-nothing-happens)
- [Delay, wait and for](#delay-wait-and-for)
- [Runs too often or at the wrong time](#runs-too-often-or-at-the-wrong-time)
- [Condition surprises](#condition-surprises)
- [Saving, editing, visibility](#saving-editing-visibility)

## Testing

| What | How | Caveat |
|---|---|---|
| Condition | Row menu > **Test**; the row icon also shows live state | No trigger data or earlier variables |
| One action | Row menu > **Run action** | Acts on real devices; no trigger data |
| All actions | **Run actions** | Skips triggers and top-level conditions |
| Conditions and actions | `automation.trigger` with **Skip conditions** off | No trigger data |
| Real trigger data | Set a state in **Tools** > **States**, or fire an event in **Tools** > **Events** | Starts **every** automation that listens; actions are real; the faked state persists until the device reports again |
| YAML | **Tools** > **YAML** > **Check configuration** | |

Time and MQTT triggers can only be tested by causing the real thing.

## Traces

Open from the list or editor (**Traces**), or from **Activity** > **View trace**. The graph shows the path; **Step details** shows results, config and changed variables. Five runs are kept per automation (`trace: {stored_traces: 20}` raises it); runs stopped by a condition or by `single` mode also use slots. "Did not trigger" traces are stored separately. Traces need an `id`, survive restarts, and are lost on a crash or power cut.

A downloaded trace can contain secrets, webhook IDs, coordinates, addresses, phone numbers and names. Redact before sharing; change any secret already shared.

## Does not start

| Symptom | Cause and fix |
|---|---|
| No new trace | Automation disabled; enable it |
| Value already past threshold | Needs a crossing; add a start trigger with a matching condition |
| UI says "Open" but state trigger silent | Use the raw state (`on`) from **Tools** > **States** |
| `from` set, device had been unavailable | Remove `from` |
| Expected while something stays true | Trigger on the change and add conditions, or poll with `time_pattern` |
| Condition became true later | Add a trigger for that change |
| `Already running` | Mode `single`; pick another mode or silence the warning |
| Device trigger shows none | Use an entity trigger |
| Button is an `event.*` entity | Use **Event received** with the event type |
| Entity not listed | It is disabled |

## Starts but nothing happens

| Trace says | Fix |
|---|---|
| Stopped because a condition failed | Select the condition; check its values |
| Stopped on error | Select the step; fix options or the device |
| Finished, step had no effect | `continue_on_error` hid a failure; unavailable target was skipped (log: `Referenced entities ... are missing or not currently available`); or the target contains nothing suitable |
| Works with **Run actions** only | A trigger or condition problem, or actions depend on `trigger` |
| `update_entity` does nothing | Pushed entity cannot be polled; polled ones at most every 10 s. `NotImplementedError` in the log means remove that entity |

## Delay, wait and for

| Symptom | Cause and fix |
|---|---|
| Lost after restart | Use a time trigger or timer helper, plus a start trigger with a condition |
| `for` late or never | Any brief change restarts it; shorten it or use a steadier entity |
| Wait for trigger never ends | State was already there: use wait for a template, add a timeout |
| Continues after timeout | **Continue on timeout** is on by default; turn off or check `wait.completed` |
| Wait for template returns at once | Already true: use wait for a trigger |
| Delay cut short | `restart` mode |

## Runs too often or at the wrong time

| Symptom | Cause and fix |
|---|---|
| Fires on attribute changes | Set `to`, or **Any state (ignoring attribute changes)** |
| Two runs at once | Several triggers match one change (a light and its group) |
| Rapid repeats | Add `for` |
| Hours off | Wrong time zone in **Settings** > **System** > **Home information** |
| Sun triggers off | Wrong home location |
| Hourly instead of every few minutes | `minutes: "/5"` |
| Sun offset inverted | Negative is before |
| Date helper fires at midnight | Helper has no time component |
| Timestamp trigger never fires | Time is in the past, or entity unavailable |
| DST | A time in the skipped hour does not run; in the repeated hour it runs twice |
| Unknown cause of a change | Entity **Activity** shows who or what; **Settings** > **Tools** > **Action history** lists every action performed in a date range and what performed it; **Related** lists users of the entity. "No cause was recorded" usually means a change from outside Home Assistant; check Action history before blaming the device |

## Condition surprises

All conditions must pass unless wrapped in `or`. Thresholds are exclusive. Unavailable values fail numeric conditions. `for` restarts after a reboot. Templates must return true. Midnight ranges with `weekday` need two conditions. `Error evaluating condition` in the log means a missing entity or non-numeric state.

## Saving, editing, visibility

| Symptom | Fix |
|---|---|
| `Message malformed` | The message names the invalid part; check singular item keys |
| `Cannot specify both ...` | Mixed old and new keys |
| Unavailable after update | **Settings** > **System** > **Repairs**, then release notes |
| `Unknown device` after replacement | Reselect the device in each device block (removed devices are remembered 30 days) |
| Broke after an entity rename | Reselect the entity everywhere |
| Cannot edit from UI | Not in `automations.yaml` or no `id`: **Migrate** |
| Only blueprint inputs editable | **Take control** |
| Missing from list | `automation: !include automations.yaml` removed |

## Sources

Adapted from the Home Assistant documentation (CC BY-NC-SA 4.0), summarised and reworded.

- https://www.home-assistant.io/docs/automation/testing/
- https://www.home-assistant.io/docs/automation/troubleshooting/
