# ha-mcp for dashboards

Check the live tool schema before calling. Before writing, load the best-practices content (`ha_get_skill_guide`); the write tool expects it.

## Read

| Call | Use |
|---|---|
| `ha_config_get_dashboard(list_only=True)` | All dashboards |
| `ha_config_get_dashboard(url_path=..., view_path=...)` | Config and `config_hash` |
| `ha_config_get_dashboard(entity_id=...)` | Which cards use an entity, with the path for editing |
| `ha_config_get_dashboard(card_type="tile", describe=True)` | Fields the running version accepts; prefer this over memory |
| `ha_config_list_dashboard_resources` | Custom card resources and `resource_mode` |
| `ha_get_hacs_info` | Installed custom cards |
| `ha_search`, `ha_get_state` | Real entity IDs and capabilities |
| `ha_manage_theme` with `list` | Themes |

## Write

| Call | Use |
|---|---|
| `ha_config_set_dashboard` with `patch` | Known paths; needs `config_hash` |
| `ha_config_set_dashboard` with `python_transform` | Pattern edits across cards; needs `config_hash`; indices shift after inserts or deletes |
| `ha_config_set_dashboard` with `config` | New dashboards or a full rebuild only: **replaces everything** |

It manages storage-mode dashboards only; YAML dashboards are edited in their file. Strategy (generated) dashboards cannot be converted through this tool: the user takes control in the UI.

## Confirm first

| Tool | Effect |
|---|---|
| `ha_config_delete_dashboard` | Removes the dashboard; recoverable only if an auto-backup exists |
| `ha_config_set_dashboard_resource` | Loads code into every user's browser: use trusted sources only |
| `ha_config_delete_dashboard_resource` | Cards depending on it stop rendering |
| `ha_manage_theme` with `set` | Changes the default theme for users who did not choose one |
| `ha_manage_hacs` | Installs third-party code |

Undo an edit with `ha_manage_backup(scope="edits", ...)` or by writing back the config read before.
