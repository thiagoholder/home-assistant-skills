# Labels and categories

## Labels

Labels group things regardless of location or type. They can be put on areas, devices, entities, automations, scenes, scripts and helpers, used to filter tables, and used as targets in automations and scripts. A label on a device or an area brings that device's or area's matching entities into a label target.

| Task | Steps |
|---|---|
| Create | **Settings** > **Areas, labels & zones** > **Labels** tab > **Create label**. Name (required), icon, color |
| Apply to an area | Edit the area and pick labels |
| Apply to devices, entities, helpers | **Settings** > **Devices & services**, open the tab, selection mode, select rows, **Add label** |
| Apply to automations, scenes, scripts | **Settings** > **Automations & scenes**, open the tab, selection mode, **Add label** |
| Remove from items | Selection mode, **Add label**, then clear the checkbox of the label to remove |
| Delete | **Labels** tab, overflow menu > **Delete**. Several at once: selection mode > **Delete** |

If **Add label** is not in the selection bar, it is in the bar's three-dot menu (on a phone, **Action** > **Add label**).

Deleting a label removes it from everything that carried it. Automations and scripts that targeted it need adjusting. When deleting several, a dialog reports any that could not be deleted; details are in the system log.

## Categories

Categories group and filter the rows of one table, and have no effect elsewhere. The automations, scenes, scripts and helpers tables each keep their own set. They cannot be used as targets.

| Task | Steps |
|---|---|
| Create | Open the table, **Filters** > **Category** > **Add category**. Name and icon |
| Assign to one item | Item's three-dot menu > **Assign category** (can create a new one there) |
| Assign to many | Selection mode, select rows, **Move to category** (on a phone, **Action** > **Move to category**) |
| Edit or delete | **Filters**, category's three-dot menu > **Edit category** or **Delete category** |

Once categories are assigned, the table groups rows by them.

## Sources

Adapted from the Home Assistant documentation (CC BY-NC-SA 4.0), summarised and reworded.

- https://www.home-assistant.io/docs/organizing/labels/
- https://www.home-assistant.io/docs/organizing/categories/
