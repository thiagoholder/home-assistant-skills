# ha-mcp for templating

Check the live tool schema before calling.

## Read and test

| Tool | Use |
|---|---|
| `ha_eval_template` | Render against the live instance. `variables` supplies sample `trigger` or `value_json`; `strict=True` turns undefined variables into errors; read `warnings`. With `condition` it evaluates a native condition |
| `ha_search`, `ha_get_state` | Real entity IDs and attributes |
| `ha_get_logs` | Template warnings from running config |
| `ha_config_list_helpers` with `describe=True` | Fields of a template helper flow |

`ha_eval_template` changes nothing. Its output can contain personal data (names, presence, locations): show the user what is needed and do not store it.

Test the failure case too, for example by pointing at an entity that does not exist, and check the result is what the consumer should receive.

## Write: confirm first

| Tool | Use |
|---|---|
| `ha_config_set_helper` with `helper_type="template"` | Preferred way to create a template entity. Load `ha_get_skill_guide` first |
| `ha_config_set_automation`, `ha_config_set_dashboard` | Templates inside automations or Markdown cards |
| `ha_reload_core` with `target="custom_templates"` | After editing macro files |

Macro files need file access to the configuration directory; without it, give the user the file content and the reload step.
