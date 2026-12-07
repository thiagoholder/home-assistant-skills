# Working with settings tables

Many pages under **Settings** (devices, entities, automations, helpers and others) are tables. What each one offers varies.

| Task | Steps |
|---|---|
| Select several items | **Enter selection mode** above the table, tick rows, or **Select all** from the selection menu, then apply a change such as adding labels or enabling and disabling entities |
| Filter | **Filters** above the table; options depend on the table, including floors, areas, labels and categories once they exist. **No area** finds unassigned items. **Clear filter** removes one |
| Filter by floor | In **Areas**, areas sit under their floor; selecting a floor selects all its areas (on automations and scripts also items targeting the floor itself). Clearing one area leaves the floor partly selected |
| Filter entities by status | **Status** pairs **Available**/**Unavailable**, **Enabled**/**Disabled**, **Visible**/**Hidden**; the pair name selects both. A disabled entity counts as **Unavailable** |
| Filter entities by device class | **Device class** filter, multi-select; typing a device class in the search also works. It comes from the state, so disabled entities match none |
| Group | **Group by** (for example devices by manufacturer, entities by domain). **Don't group** returns to a flat list. Select a heading to collapse it, or use **Collapse all** / **Expand all** |
| Sort | **Sort by** or select a column header; select again to reverse |
| Columns | **Customize table**: show or hide columns, drag to reorder, **Restore defaults** to reset. Hidden by default: **Device class** (entities), **Serial number** (devices); both sortable and searchable |

Grouping hides nothing; filtering does. Sorting, grouping and column settings are remembered per browser, so another device starts with the default layout.

These are UI-only actions. Through ha-mcp, use the search and registry tools instead.

## Sources

Adapted from the Home Assistant documentation (CC BY-NC-SA 4.0), summarised and reworded.

- https://www.home-assistant.io/docs/organizing/tables/
