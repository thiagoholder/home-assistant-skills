# Dashboards and views

## Contents

- [Interface parts](#interface-parts)
- [Built-in dashboards](#built-in-dashboards)
- [Managing dashboards](#managing-dashboards)
- [YAML dashboards](#yaml-dashboards)
- [Views](#views)
- [View types](#view-types)
- [Sections view](#sections-view)

## Interface parts

Sidebar (header with **Sidebar toggle**, dashboards and pages, then **Settings**, **Notifications** and the user profile at the bottom; hidden on phones), toolbar (page title, a tab per view, then **Add to Home Assistant**, **Search Home Assistant**, **Edit dashboard**, moved into the menu on narrow screens), and the view with badges, sections and cards. **Settings**, **Add to Home Assistant** and **Edit dashboard** are shown only to administrators. Sidebar order and hidden items are per user: **User profile** > **Appearance** > **Change the order and hide items from the sidebar** > **Edit**, drag and toggle, **Save**; three dots > **Reset to defaults** restores it.

## Built-in dashboards

Cannot be deleted and allow limited editing: Overview, Activity, History, Energy, To-do lists (sidebar by default; Overview only while it is the default), plus Lights, Security, Climate, Maintenance under **Settings** > **Dashboards**. Map can be renamed, deleted or duplicated like a user dashboard; its cards need take control. Security supports favorites and active alerts (**Alert** or **Warning**) through its edit button.

**Overview** is generated from devices and areas and stays current: favorites and areas at the top (area tiles by floor), then topic summaries (lights, climate, security, media players, maintenance, energy). An entity missing there usually has no area, or its type is not shown automatically. It cannot be taken over; **Edit overview** offers only: **Welcome message**, **Favorite entities** (**Add favorite**), **Suggested entities** (fill only space favorites leave), which **Summaries** show and their order (a summary appears only with something to show), and **Add shortcut** (navigation path, label, icon, color). Cards cannot be moved or deleted one by one: pin with favorites, reorder floors and areas, or hide the entity (entity settings > **Visible** off; it keeps working but generated dashboards drop it). For full control, build a dashboard from scratch.

**Take control** applies to dashboards made from a template (**Overview (Legacy)**, **Map**): edit > three dots > **Take control**. Irreversible: it stops updating itself; create a new one from the template to get a generated one again. **Overview (Legacy)** lets you choose **Areas to display** without taking control. Scratch dashboards need none.

## Managing dashboards

Under **Settings** > **Dashboards**.

| Task | Steps |
|---|---|
| Create | **Add dashboard**: **New dashboard from scratch** (one sections view with **New section**), a template under **Dashboards**, or a webpage; **Title** (sets the **URL**, which does not follow later title changes), **Icon**, **Admin-only**, **Add to sidebar** |
| Add cards | **Edit dashboard** > **Add card** in a section: **By entity** (pick entities, then a suggested card) or **By card**; drag to rearrange; **Done** |
| Duplicate | Overflow menu > **Duplicate**: copies views and cards with title "(copy)"; **Admin-only** and **Add to sidebar** are not copied. Links to the original are redirected to the copy, except URLs typed in card text such as Markdown. UI dashboards and Map only |
| Admin-only | Overflow menu > **Edit** > **Admin-only** > **Update**. Hides the dashboard from non-admins, not its entities. Not allowed on the default dashboard |
| Default for all (admin) | Dashboard menu > **Set as default** |
| Personal default | **User profile** > **Appearance** > **Dashboard**. Per user: give a wall tablet its own user |
| Sidebar entry | Overflow menu > **Edit** > **Add to sidebar** (not for Overview) |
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

Views are tabs. Add one with the edit button and **+**; not possible on built-in dashboards. Reorder in edit mode by dragging a tab (touch: drag handle; keyboard: <kbd>Alt</kbd>+<kbd>↑</kbd>/<kbd>↓</kbd>), then **Done**.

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

- Settings: **Max sections side by side** (`max_columns`, default 4; smaller screens fit fewer, phones stack); dense section placement fills gaps at the cost of order control.
- Header: a title card (Markdown, templates allowed) plus badges; `layout` is `start`, `center` (default) or `responsive`; `badges_position` is `top` or `bottom` (default).
- Footer: one card that stays visible while scrolling; `max_width` default 600.
- Sections: **Manual**, **Automatic** (common controls, a device, or entities by type within areas, floors, devices or labels; stays current until converted to manual), or pasted.
- Per section: visibility conditions, `theme`, `background` (`true`, or `color` and `opacity` with default 50), and **Width** on the **Appearance** tab (`column_span`, default 1, capped by `max_columns` and screen). Cards keep their size, so a wider section fits more per row; **Full width card** cards stretch.

## Sources

Adapted from the Home Assistant documentation (CC BY-NC-SA 4.0), summarised and reworded.

- https://www.home-assistant.io/dashboards/
- https://www.home-assistant.io/dashboards/dashboards/
- https://www.home-assistant.io/dashboards/views/
- https://www.home-assistant.io/dashboards/sections/
- https://www.home-assistant.io/dashboards/masonry/
- https://www.home-assistant.io/dashboards/panel/
- https://www.home-assistant.io/dashboards/sidebar/
- https://www.home-assistant.io/dashboards/customizing-the-sidebar/
