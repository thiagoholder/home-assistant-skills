# Electricity: grid, solar and battery

## Contents

- [The dashboard model](#the-dashboard-model)
- [Suggested meters](#suggested-meters)
- [Grid connection](#grid-connection)
- [Tariffs](#tariffs)
- [Dedicated solar export connection](#dedicated-solar-export-connection)
- [Solar panels](#solar-panels)
- [Batteries](#batteries)
- [Where the data comes from](#where-the-data-comes-from)
- [Customizing dashboard cards](#customizing-dashboard-cards)
- [Combining sources of the same type](#combining-sources-of-the-same-type)

## The dashboard model

Electricity, gas and water, each described as what is consumed, produced and stored. One source is enough to start. Setup is under **Settings** > **Dashboards** > **Energy**.

## Suggested meters

The **Electricity**, **Gas** and **Water** tabs list energy, gas and water meters not yet on the dashboard, but only those that already have long-term statistics (a missing one: see the troubleshooting reference). Pick what it measures in **Add as** if shown (for example **Grid consumption**, **Solar production**, **Individual device**), **Add**, check the prefilled settings, **Save**. **Dismiss** (or **Dismiss all** when more than three) stops suggesting it without deleting the sensor; tab menu > **Show dismissed meters** > **Restore** brings it back.

## Grid connection

1. Under **Electricity grid**, **Add grid connection**.
2. Pick the statistic for energy consumed from the grid.
3. If the home exports, pick the statistic for energy returned.
4. Optional live power: set **Type of power measurement** and pick the sensor or sensors. With **Two sensors**, choose **Power imported from grid** and **Power exported to grid**.
5. Save.

**Type of power measurement** (grid and total in/out batteries, live power only): **Standard** is one sensor, grid positive when importing, battery positive when discharging; **Inverted** reverses the signs and avoids an inverting template sensor; **Two sensors** are both positive, one per direction. Energy (kWh) always uses separate non-negative sensors per direction.

A meter or CT clamp that only reports power: create an **Integral sensor** helper (Integration, Riemann sum) on it with **Metric prefix** `k` and **Time unit** **Hours**, then add it. It counts from creation. Each needs a power sensor that is only positive: split a signed import/export sensor into two positive ones first (for example with template sensors), then make one energy sensor per direction.

Only compatible statistics are listed. They can come from sensor entities or directly from an integration; the latter do not appear as entities. For integrations with historical usage statistics, choose the consumption statistic their documentation names, not billing summaries or forecasts. Data from a provider may arrive days late: check an earlier date before calling it broken.

Sensors built by hand (for example MQTT or template) need `device_class`, `state_class` and `unit_of_measurement`.

## Tariffs

- The provider already splits the tariffs: add one grid connection per tariff, each with its own consumed (and returned) statistic. Put the whole-meter power sensor on only one of them.
- A single meter must be split by Home Assistant: use the `utility_meter` integration with the contract's tariffs.

## Dedicated solar export connection

For a second grid connection used only to export production:

1. Keep the household connection as a **Grid** source with import, export and power as usual. Add no separate solar production sensor to it.
2. Add the inverter's energy and power as a **Solar panels** source.
3. Add the export connection as another **Grid** source: set **Energy exported to grid**, leave imported empty.
4. Point its **Power measurement** at the export power sensor and set **Type of power measurement** to **Inverted** (inverters usually report export as positive; the dashboard expects negative).
5. Choose an **Export compensation** option and set **Cost tracking** to **Do not track costs**.

## Solar panels

Add the production energy (and optionally power) statistics as a solar source. Data can come from the inverter's integration or a CT clamp meter. The Forecast.Solar integration adds expected production, usable in automations.

**Solar production power** must be one sensor, positive when producing; solar has no **Type of power measurement**. With only a power sensor, adding it as solar production offers to create the energy sensor (see the individual-devices flow in the gas-water-devices reference); create an Integral sensor helper first to choose its settings.

## Batteries

Data comes from the vendor integration or a CT clamp meter. **Home battery storage** > **Add battery system**, then **What does your battery measure?**; add each battery separately, each with its own option:

| Option | Energy sensors | Power sensors | Dashboard flows |
|---|---|---|---|
| **Only total in and out** | **Energy charged into the battery** and **Energy discharged from the battery** | Optional, with **Type of power measurement** | Estimated |
| **Separately for grid, solar and home** | Charging from grid and from solar, discharging to home and to grid; at least one charging and one discharging | Optional per direction, never negative (warning otherwise); a missing one counts 0 W | Measured |

Prefer the second when the battery has per-direction sensors. Leave a direction empty only if that flow never happens: empty counts as zero and is not estimated. From the per-direction power sensors HA creates a net battery power sensor (positive discharging, negative charging), used by single-value views such as the power profile graph; changing the power sensors creates a new one. A battery with a single up-and-down energy sensor must be split into two cumulative sensors first (for example template sensors).

Warnings (saving still works) when grid charging is measured but no grid has **Energy imported from grid**, grid discharging but no **Energy exported to grid**, or solar charging but no **Solar panels** source. Add the missing source.

**Capacity** (optional): **Enter manually** in kWh, or **Use a sensor** reporting total usable capacity in Wh, kWh or MWh (not remaining or lifetime energy); ignored when unavailable, zero or another unit. With several batteries it weights the combined state of charge.

A charge level sensor needs `device_class: battery`, `state_class: measurement`, unit `%`.

## Where the data comes from

| Method | Notes |
|---|---|
| P1 port reader | Netherlands, Belgium, Luxembourg |
| Zigbee Energy Profile | Some meters in US, UK, Canada, Australia; certified hardware, utility provisioning |
| Pulse counter on the meter LED | Works with many older meters, for example via ESPHome |
| IEC 62056-21 infrared port | ESPHome or ready-made readers |
| SML (Smart Message Language) | Typical in Germany; ESPHome or MQTT bridge |
| Camera reading the display | AI-on-the-edge-device on ESP32-CAM, MQTT discovery |
| RTL-SDR radio | AMR/ERT meters in US and Canada; compatibility and encryption vary |
| CT clamp | Off-the-shelf or DIY. Requires opening the electrical cabinet: qualified person, possibly a licensed professional. A current-only clamp assumes voltage and power factor and cannot tell direction, so it can report power that is not flowing (an idle inverter's standby draw shown as tens to hundreds of watts of production). A dedicated energy meter (often DIN-rail, Modbus or ESPHome, reporting kWh) also measures voltage and power factor and is the most accurate |
| Energy provider integration | Real-time or delayed historical data |

## Customizing dashboard cards

1. **Settings** > **Dashboards** > **Energy** > **Edit dashboard** > **Customize cards**.
2. Expand a section, toggle cards, **Save**.

At least one source or device must exist first. A card is unavailable when its source is not configured. The choice applies to the whole system, for every user. Hiding all cards of a tab hides the tab; at least one tab remains.

## Combining sources of the same type

On the **Electricity**, **Gas** or **Water** tab, date picker **Menu** > **Combine sources** shows several sources of one type (two tariffs, several solar arrays) as one series. Display only; configuration is unchanged. Offered only where a type has two or more sources; remembered per browser across those three tabs; **Summary** always combines. Select again to separate.

## Sources

Adapted from the Home Assistant documentation (CC BY-NC-SA 4.0), summarised and reworded.

- https://www.home-assistant.io/docs/energy/
- https://www.home-assistant.io/docs/energy/electricity-grid/
- https://www.home-assistant.io/docs/energy/solar-panels/
- https://www.home-assistant.io/docs/energy/battery/
