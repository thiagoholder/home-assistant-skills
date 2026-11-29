# ha-mcp for automations

Check the live tool schema before calling. Before writing, load the best-practices content (`ha_get_skill_guide`); the write tools expect it.

## Read

| Tool | Use |
|---|---|
| `ha_search` | Find entities, and search configs for who uses one |
| `ha_config_get_automation` | Stored config, `config_hash`, load error in `validation`, `references` |
| `ha_get_automation_traces` | Without `run_id` lists runs; with it, full trace. `sections` trims output |
| `ha_get_state`, `ha_get_history` | Current and past states |
| `ha_get_logs` | `source="system"` for errors, `logbook` for what changed an entity |
| `ha_list_services` | Action fields |
| `ha_eval_template` | Test a template before putting it in config |
| `ha_manage_blueprints` with `list`, `get`, `substitute` | Inspect and preview; `get` shows `used_by` |

## Write

| Tool | Use |
|---|---|
| `ha_config_set_automation` with `config` | Create or replace. Pass `config_hash` when replacing or renaming |
| `ha_config_set_automation` with `python_transform` | Surgical edit; needs `config_hash` |
| `ha_config_set_automation` with `enabled` | Turn on or off |
| `ha_config_set_script`, `ha_config_set_scene`, `ha_config_set_helper` | When another tool fits better |

## Confirm first

| Call | Effect |
|---|---|
| `ha_config_set_automation` with `run_actions` | Runs the actions on real devices, ignoring conditions |
| `ha_config_set_automation` with `take_control_of_blueprint` | One way |
| `ha_call_service`, `ha_call_event` | Real effects; an event can start several automations |
| `ha_config_remove_automation` | Permanent |
| `ha_manage_blueprints` with `delete` or `overwrite` | Overwriting reloads every user of the blueprint |

Undo a bad edit with `ha_manage_backup(scope="edits", ...)` or by writing back the config fetched before the change.

## Debug sequence

1. `ha_config_get_automation`: loaded? what does it really contain?
2. State of the automation entity: `on`? `last_triggered`?
3. `ha_get_automation_traces`: did the trigger fire, where did it stop?
4. No trace: check the trigger entity's history for the expected change.
5. Report the cause with evidence, propose the fix, then apply it after approval.
