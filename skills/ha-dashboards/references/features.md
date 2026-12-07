# Card features

Quick controls inside the **tile**, **area**, **thermostat** and **humidifier** cards. Several can be stacked in `features`. Which ones work depends on the card and the entity's capabilities. In the UI: edit the card > **Features**.

```yaml
features:
  - type: cover-open-close
  - type: cover-position
```

Options for each type (for example `modes`, `controls`, `commands`, `style`) are on the documentation page; look them up before writing them.

| Domain | `type` values |
|---|---|
| Alarm | `alarm-modes` |
| Area | `area-controls` |
| Button, scene, script | `button` |
| Climate | `climate-fan-modes`, `climate-hvac-modes`, `climate-preset-modes`, `climate-swing-modes`, `climate-swing-horizontal-modes`, `target-temperature`, `target-humidity` |
| Counter | `counter-actions` |
| Cover | `cover-open-close`, `cover-position`, `cover-position-favorite`, `cover-tilt`, `cover-tilt-position`, `cover-tilt-favorite` |
| Date and time | `date-set` |
| Fan | `fan-speed`, `fan-direction`, `fan-oscillate`, `fan-preset-modes` |
| Humidifier | `humidifier-toggle`, `humidifier-modes`, `target-humidity` |
| Lawn mower | `lawn-mower-commands` |
| Light | `light-brightness`, `light-color-temp`, `light-color`, `light-color-favorites`, `light-effect` |
| Lock | `lock-commands`, `lock-open-door` |
| Media player | `media-player-playback`, `media-player-volume-slider`, `media-player-volume-buttons`, `media-player-source`, `media-player-sound-mode` |
| Number | `numeric-input` |
| Select | `select-options` |
| Sensor | `bar-gauge`, `trend-graph` |
| Switch, input boolean | `toggle` |
| Timer | `timer-actions`, `timer-presets` |
| Update | `update-actions` |
| Vacuum | `vacuum-commands`, `vacuum-fan-speed` |
| Valve | `valve-open-close`, `valve-position`, `valve-position-favorite` |
| Water heater | `water-heater-operation-modes`, `target-temperature` |
| Weather | `temperature-forecast`, `precipitation-forecast` |

Notable options:

- `bar-gauge`: `min`, `max`, and colors by value through `severity` (`green`, `yellow`, `red` start values) or `segments` (list of `from` and any CSS `color`; overrides `severity`).
- `fan-speed`: `style` `buttons` or `slider`. On/off-only fans always show buttons, more than 10 speeds always a slider; 2 to 5 default to buttons, 6 to 10 to a slider. Buttons that do not fit the card width fall back to a slider.

Controls for locks, alarms, garage covers and valves act immediately: weigh that before putting them on a shared screen.

## Sources

Adapted from the Home Assistant documentation (CC BY-NC-SA 4.0), summarised and reworded.

- https://www.home-assistant.io/dashboards/features/
