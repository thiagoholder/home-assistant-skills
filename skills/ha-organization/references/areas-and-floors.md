# Areas and floors

## Contents

- [Model](#model)
- [Areas in the UI](#areas-in-the-ui)
- [Floors in the UI](#floors-in-the-ui)
- [Which entities an area target covers](#which-entities-an-area-target-covers)
- [Repair: entity has an area but no name of its own](#repair-entity-has-an-area-but-no-name-of-its-own)

## Model

- An **area** groups devices and entities and usually matches a room. It can sit on one floor. Besides targeting, areas drive automatically generated cards such as the area card.
- A **floor** groups areas and usually matches a building level. Devices and entities reach a floor only through their area.
- Assigning a device to an area puts all its entities there, except entities given an area of their own.
- An entity with its own area keeps it when its device moves; turn on **Use device area** to follow the device again. By default it is shown by its own name, without the device name.

## Areas in the UI

All under **Settings** > **Areas, labels & zones**.

| Task | Steps |
|---|---|
| Create | **Add** > **Create area** |
| Edit | Edit button on the area card; also from the area view on the Overview dashboard |
| Move to a floor | Drag the card onto the floor, or edit the area. Areas with no floor appear under **Other areas** |
| Reorder floors and areas on built-in dashboards | Drag them, or **Menu** > **Reorder** next to a floor or **Other areas** |
| Delete | Open the area, **Menu** > **Delete** |

Area fields: name (required), icon (Material Design Icons), floor, labels, picture, aliases (alternative names for voice assistants), and the related temperature and humidity sensors that represent the area.

Assigning items:

- Device: **Settings** > **Devices & services** > **Devices**, open it, edit button, **Area**, **Update**.
- Entity in a different area from its device: **Settings** > **Devices & services** > **Entities**, open it, settings button, turn off **Use device area**, pick the area, **Update**.
- Many at once: on the automations, scripts, scenes or devices table, optionally filter by **No area**, use selection mode, then **Move to area**.
- Unassigned devices: the **Devices** tile on the **Overview** dashboard lists them, with **Assign area** per device. The tile only shows when there are some.

Deleting an area removes it from its floor and leaves its devices unassigned. Automations, scripts and voice assistants that targeted it stop working until adjusted.

## Floors in the UI

| Task | Steps |
|---|---|
| Create | **Settings** > **Areas, labels & zones** > **Add** > **Create floor** |
| Delete | Next to the floor, **Menu** > **Delete floor** |

Floor fields: name (required), level (may be negative for basements), icon, areas, aliases.

Deleting a floor leaves its areas unassigned. Anything that targeted the floor has no target any more and must be updated.

## Which entities an area target covers

An entity belongs to an area when it is assigned to that area, or when its device is in that area and the entity has no area of its own. It is part of a target only if the trigger, condition or action can also work with it (domain and, where relevant, device class).

Not part of an area, floor, label or device target:

- Hidden entities.
- Configuration and diagnostic entities, unless the label being targeted is on the entity itself. Battery triggers and conditions do include them.
- Entities moved to another area than their device, when targeting the device's area.
- For triggers and conditions, members of old-style YAML groups (`group.*`).

Targets stay current: a light added to a targeted area is included immediately. A target can also carry exclusions; see the `ha-automations` skill.

## Repair: entity has an area but no name of its own

An entity without its own name is the main entity of its device: it shows the device name and must use the device's area. When it also has its own area (for example after an integration dropped the entity name), **Settings** > **System** > **Repairs** shows **Entity … has an area but no name of its own**. In the repair, open **entity settings** and either turn on **Use device area** (stays the main entity), or turn off **Main entity of the device** and enter a **Name** (keeps its own area). **Update** clears the repair.

## Sources

Adapted from the Home Assistant documentation (CC BY-NC-SA 4.0), summarised and reworded.

- https://www.home-assistant.io/docs/organizing/
- https://www.home-assistant.io/docs/organizing/areas/
- https://www.home-assistant.io/docs/organizing/floors/
