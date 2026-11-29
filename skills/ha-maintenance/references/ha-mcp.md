# ha-mcp for maintenance

Check the live tool schema before calling.

## Read

| Tool | Use |
|---|---|
| `ha_get_overview` | Version, installation facts, repairs |
| `ha_get_system_health` | Health checks; `include="config_check"` validates before a restart; `repairs`, `supervisor`, `dead_entities` |
| `ha_manage_updates` with `list` or `get` | Pending updates; `include_release_notes=True` on the Core update lists breaking changes |
| `ha_manage_backup` with `scope="snapshot", action="list"` | Existing backups; non-empty `agent_errors` means a partial list |
| `ha_get_logs` | `source="system"` for deduplicated errors with tracebacks; `error_log`, `supervisor`, `fault_log` |
| `ha_get_integration` | Entries, options, `include_diagnostics=True` |

## Write: confirm first

| Tool | Effect |
|---|---|
| `ha_reload_core` | Reloads without restart; prefer it. Single-domain reloads do not check the configuration first, so read the result back |
| `ha_restart` | Everything unavailable for minutes; `confirm=True`. In safe mode, an ha-mcp running inside Home Assistant stays unreachable until a normal restart |
| `ha_manage_updates` with `install` | Takes minutes; Core or OS restarts HA. `backup=True` backs up first |
| `ha_manage_backup` `create` | A full backup is large and can push an older one out of retention: only when the user asks |
| `ha_manage_backup` `restore` | `scope="snapshot"` discards later changes and restarts HA; offer `safety_backup`. `scope="edits"` rolls back one automation, script, scene, dashboard or helper without restart: prefer it |
| `ha_manage_backup` `delete` | Irreversible, disabled by default on the server |
| `ha_manage_logs` | Purges and statistics clears cannot be undone |
| `ha_set_integration` | Disable, reconfigure, `log_level`. Reset debug logging with `DEFAULT` when done |
| `ha_remove_helpers_integrations` | Removes the entry with its devices and entities |
| `ha_remove_device` | Registry removal; disabling is usually enough |

Log output can contain personal data and credentials. Summarise it and redact before quoting; never send it to outside services.
