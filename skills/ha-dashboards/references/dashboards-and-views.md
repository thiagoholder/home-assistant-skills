# Dashboards and views

## Contents

- [Built-in dashboards](#built-in-dashboards)
- [Managing dashboards](#managing-dashboards)
- [YAML dashboards](#yaml-dashboards)
- [Views](#views)
- [View types](#view-types)
- [Sections view](#sections-view)

## Built-in dashboards

Cannot be deleted and allow limited editing: Overview (Home), Activity, History, Energy, To-do lists (sidebar by default; Home only while it is the default), plus Lights, Security, Climate, Maintenance under **Settings** > **Dashboards**. Map is editable. Home groups entities by area, so an entity missing there usually has no area, or its type is not shown automatically. Security supports favorites and active alerts (**Alert** or **Warning**) through its edit button.

Editing a generated dashboard asks you to take control: it stops updating itself, and that dashboard cannot be returned to automatic updates. A new default dashboard can be created instead.

## Managing dashboards

Under **Settings** > **Dashboards**.

| Task | Steps |
|---|---|
| Create | **Add dashboard**: a suggested template or **New dashboard from scratch**; name, icon, admin only, show in sidebar |
| Default for all (admin) | Dashboard menu > **Set as default** |
| Personal default | **User profile** > **Appearance** > **Dashboard**. Per user: give a wall tablet its own user |
| Sidebar entry | Overflow menu > **Edit** > **Add to sidebar** (not for Overview) |
| Sidebar order | **User profile** > **Appearance** > **Change the order and hide items from the sidebar**; **Reset to defaults** |
| Background for all views | Edit dashboard > **Edit title** > **Background** (not YAML or generated dashboards) |
| Undo, redo | Buttons at the top while editing |
| Delete | Select > **Delete**. Permanent. Only UI-created dashboards can be deleted |

A webpage dashboard embeds a page; some sites forbid embedding.

## YAML dashboards

```yaml
lovelace:
  resource_mode: yaml
  resources:
    - url: /local/my-card.js
      type: module
  dashboards:
    wall-tablet:
      mode: yaml
      filename: wall-tablet.yaml
      title: Tablet
      icon: mdi:tablet-dashboard
      show_in_sidebar: true
      require_admin: false
```

Dashboard keys need a hyphen. Required: `mode`, `filename`, `title`. `resources` load only with `resource_mode: yaml`; resource types are `module` and `css`. After editing the file, use the dashboard's **Refresh** menu (a browser reload may not be enough). After changing resources, use **Reload resources** or `lovelace.reload_resources`.

## Views

Views are tabs. Add one with the edit button and **+**; not possible on built-in dashboards.

| Key | Notes |
|---|---|
| `title` | Tab name, tooltip when an icon is set |
| `icon`, `show_icon_and_title` | Icon replaces the title unless both are enabled |
| `path` | URL segment. No special characters, never starting with a digit (read as an index) |
| `type` | See below |
| `badges` | Entity IDs or badge objects |
| `theme` | Theme for the view |
| `background` | `image`, `opacity` (0-100), `size` (`auto`, `cover`, `contain`), `alignment`, `repeat`, `attachment` |
| `visible` | Boolean or a list of `user:` IDs; hides the tab only |
| `subview`, `back_path` | Not in the tab bar; reached through navigate actions, with a back button |

Background priority: view, then dashboard, then the theme variable `lovelace-background`.

Converting a view to sections creates an **additional** view with the cards under **Imported cards**; the original stays. A sections view cannot be converted into another type.

## View types

| `type` | Layout |
|---|---|
| `sections` | Grid of sections; default in the UI; cards can be dragged and resized |
| `masonry` | Columns filled by card size; group with stack or grid cards |
| `panel` | Exactly one full-width card, no badges |
| `sidebar` | Wide main column and a narrow one; set `view_layout: {position: sidebar}` on a card. One column on phones, in YAML order |

## Sections view

- Settings: maximum sections wide; dense section placement fills gaps at the cost of order control.
- Header: a title card (Markdown, templates allowed) plus badges; `layout` is `start`, `center` (default) or `responsive`; `badges_position` is `top` or `bottom` (default).
- Footer: one card that stays visible while scrolling; `max_width` default 600.
- Sections: **Manual**, **Automatic** (common controls, a device, or entities by type within areas, floors, devices or labels; stays current until converted to manual), or pasted.
- Per section: visibility conditions, `theme`, and `background` (`true`, or `color` and `opacity` with default 50).

## Sources

Adapted from the Home Assistant documentation (CC BY-NC-SA 4.0), summarised and reworded.

- https://www.home-assistant.io/dashboards/
- https://www.home-assistant.io/dashboards/dashboards/
- https://www.home-assistant.io/dashboards/views/
- https://www.home-assistant.io/dashboards/sections/
- https://www.home-assistant.io/dashboards/masonry/
- https://www.home-assistant.io/dashboards/panel/
- https://www.home-assistant.io/dashboards/sidebar/
