# ha-mcp for organization

Check the live tool schema before calling; parameters below are the ones that matter for safety.

## Read

| Tool | Use |
|---|---|
| `ha_list_floors_areas` | Floors with nested areas, unassigned areas, areas pointing at a missing floor |
| `ha_config_get_label` | All labels; with `label_id`, a `related` set of what carries or targets it |
| `ha_config_get_category` | Categories of one `scope`: `automation`, `script`, `scene`, `helpers` |
| `ha_get_entity` | Registry entry: area, labels, categories, name override, hidden, disabled |
| `ha_get_device` | A device and its entities |
| `ha_search` | Find by name, `domain_filter`, `area_filter`; `result_fields` can add `area`, `floor`, `labels`. Results are paginated |
| `ha_eval_template` | Reports such as entities without an area |

Entities with no area, as a template:

```jinja
{% for s in states if area_id(s.entity_id) is none %}
{{ s.entity_id }}
{%- endfor %}
```

## Write

| Tool | Use | Trap |
|---|---|---|
| `ha_set_area_or_floor` | Create, update, reorder (`kind`) | `labels` replaces the area's set. `order` must list every existing ID |
| `ha_config_set_label` | Create or update a label | `areas` adds the label to those areas without removing others |
| `ha_config_set_category` | Create or update a category | Needs `scope` |
| `ha_set_entity` | Area, labels, categories, aliases, hidden, rename | `labels` replaces by default; use `label_operation` `add` or `remove`. `area_id: ""` returns to the device's area |
| `ha_set_device` | Device area, name, labels | `labels` replaces the whole set. Renaming a device leaves entity IDs unchanged |

Assign a category with `ha_set_entity(categories={"automation": "<category_id>"})`.

## Destructive: confirm first

| Tool | Effect |
|---|---|
| `ha_remove_area_or_floor` | Unassigns its entities and devices, or the floor's areas. The auto-backup restores only the area or floor itself |
| `ha_config_remove_label` | Strips the label from everything; targets keep a reference that matches nothing |
| `ha_config_remove_category` | Removes it from every item in the scope; a restore creates a new ID |

Before removing a label, call `ha_config_get_label` with its ID, and also search templates for `label_entities`, `label_areas` or `label_devices`: templates are not listed in `related`, so an empty result does not prove the label is unused.
