# Cards

## Contents

- [Adding and sizing](#adding-and-sizing)
- [Visibility conditions](#visibility-conditions)
- [Tile](#tile)
- [Heading](#heading)
- [Entities](#entities)
- [Entity filter and conditional](#entity-filter-and-conditional)
- [Picture elements](#picture-elements)
- [Headers and footers](#headers-and-footers)

## Adding and sizing

Edit mode, then **Add card** (**By entity** or **By card**, or paste). Entities without an area are under **Unassigned**. From a device page, **Add to…** > **Add to a dashboard** adds a self-updating device section (sections view) or an entities card.

In sections view the **Layout** tab sets columns and rows, **Fit height to content**, **Full width**, or restores the recommended size. Not available on nested cards or picture elements.

Pictures can be uploaded, given as a local path, or as a web URL.

Edit, move and delete cards only on dashboards you built (take control of template ones first; Overview has its own rules, see dashboards-and-views). In edit mode: open the editor by selecting the card (sections) or **Edit** below it (other views), change **Config**, **Visibility** or **Layout**, **Save**, **Done**. Move: drag in sections; elsewhere **Decrease card position**/**Increase card position** or type the position. Delete: card **Menu** (sections) or **More options** (others) > **Delete**; immediate, **Undo** in the message restores it.

## Visibility conditions

On cards, badges and sections (`visibility`); all listed conditions must pass. Edit mode always shows cards, so test outside it.

| Condition | Keys |
|---|---|
| `state` | `entity`, `state` or `state_not` |
| `numeric_state` | `entity`, `above`, `below` (values or entity IDs) |
| `screen` | `media_query` |
| `user` | `users` (user IDs) |
| `location` | `target` (zones by ID, label, area, floor), `match_mode` (`any_zone`, `active_zone`), `away`. Needs a person linked to the user, otherwise false. Old `locations` list still works |
| `time` | `after`, `before` (HH:MM), `weekdays` |
| `template`, `sun`, `zone`, `device` | As in automations |
| `and`, `or`, `not` | `conditions` |

The UI saves entity conditions in the automation format (`entity_id`); the format above keeps working.

## Tile

The recommended general card. Keys: `entity` (required), `name`, `icon`, `color`, `show_entity_picture`, `vertical`, `hide_state`, `state_content`, `time_format`, `features`, `features_position`, and tap, hold, double tap actions for the card and separately for the icon (`icon_tap_action` and so on).

Colors: `primary`, `accent`, `disabled`, named colors such as `amber` or `blue-grey`, or hex.

```yaml
type: tile
entity: light.living_room
state_content:
  - state
  - brightness
```

## Heading

`heading`, `heading_style` (`title` or `subtitle`), `icon`, `tap_action` (adds a chevron), `badges` of type `entity` or `button`.

## Entities

Rows are entity IDs or objects with `entity`, `name`, `icon`, `image`, `secondary_info`, `time_format`, `color`, actions, `confirmation` and `action_name` (script and scene rows). `type: simple-entity` shows a read-only value instead of an editable control.

Special rows: `attribute` (needs both `type: attribute` and `attribute:`, otherwise the state is shown), `button`, `buttons`, `cast`, `conditional`, `divider`, `section`, `weblink`.

## Entity filter and conditional

- `entity-filter` lists `entities` matching `conditions` (preferred) or the legacy `state_filter` (operators `==`, `<=`, `<`, `>=`, `>`, `!=`, `in`, `not in`, `regex`, optionally on an `attribute`). One of the two is required. Without a per-entity override, all listed conditions apply. `card` picks the display card.
- `conditional` shows `card` when `conditions` pass. For a single card, its own **Visibility** tab is usually enough.

## Picture elements

Required: `type`, `image`, `elements`. Element types: `state-badge`, `state-icon`, `state-label`, `action-button`, `icon`, `image`, `conditional`, and custom.

`style` positions elements with CSS; coordinates refer to the element's center unless `transform: none`. `state_image` and `state_filter` switch images or CSS filters per state.

In the card editor preview, select an element to open it, drag it, or select a spot to move the selected one there (elements covering over half the image drag only once selected). The position is written in percent to one decimal, to `right`/`bottom` if the element uses them, otherwise `left`/`top`. Dragging is blocked when the style sets both `left` and `right` (or `top` and `bottom`), uses `inset`, a non-percent position (`20px`, `calc()`), or a `position` other than `absolute`, and for conditional elements: edit those in YAML.

```yaml
type: picture-elements
image: /local/floorplan.png
elements:
  - type: state-icon
    entity: light.office
    tap_action:
      action: toggle
    style:
      left: 50%
      top: 40%
```

Files under `/local/` are served without authentication: do not put sensitive images such as detailed floor plans or camera stills there if the instance is exposed to the internet.

## Headers and footers

Only on entity, entities and statistic cards: `picture` (`image`, `alt_text`), `buttons` (`entities`), `graph` (sensor `entity`, `detail` 1 or 2, `hours_to_show` default 24, limited by recorder retention).

## Sources

Adapted from the Home Assistant documentation (CC BY-NC-SA 4.0), summarised and reworded.

- https://www.home-assistant.io/dashboards/cards/
- https://www.home-assistant.io/dashboards/header-footer/
- https://www.home-assistant.io/dashboards/conditional/
- https://www.home-assistant.io/dashboards/entities/
- https://www.home-assistant.io/dashboards/entity-filter/
- https://www.home-assistant.io/dashboards/picture-elements/
- https://www.home-assistant.io/dashboards/heading/
- https://www.home-assistant.io/dashboards/tile/
