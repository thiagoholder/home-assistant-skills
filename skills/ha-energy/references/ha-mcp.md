# ha-mcp for energy

Check the live tool schema before calling.

## Read

| Call | Use |
|---|---|
| `ha_manage_energy_prefs(mode="get", include_statistics=True)` | Configured sources and devices, with statistic metadata and units. Returns the config hash |
| `ha_manage_energy_prefs(mode="get", include_schema=True)` | Fields the running version accepts |
| `ha_get_history(source="statistics", ...)` | Totals and trends; `entity_ids` are statistic IDs, `statistic_types=["change"]` with a `period` gives consumption per period |
| `ha_search` | Candidate sensors |
| `ha_get_state` | A sensor's `device_class`, `state_class`, unit |

## Write: confirm first

`ha_manage_energy_prefs` changes the dashboard for the whole system and needs an administrator token.

| Mode | Behaviour |
|---|---|
| `add_device`, `remove_device` | One device entry; `water=True` for water; `included_in_stat` sets the upstream statistic |
| `add_source` | Appends one source. Duplicates are rejected for solar, battery, gas and water, but not for grid: check grid entries yourself |
| `set` | **Replaces each key sent, whole.** Sending one entry in `device_consumption` silently deletes all other devices. Always `get`, edit the full list, send it with the `config_hash` |

- Preview with `dry_run=True` and show the user the result before saving.
- A save persists even when `post_save_validation_errors` comes back: read them, fix, save again.
- `RESOURCE_LOCKED` means the config changed since your `get`: read again, do not force.
- Create missing sensors through their integration or helper before referencing them.

## Sensors and helpers

`ha_config_set_helper` creates integration (Riemann sum), utility meter or template helpers; `ha_config_list_helpers` shows what already exists. Look before creating a duplicate.
