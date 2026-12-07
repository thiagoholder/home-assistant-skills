# Gas, water, individual devices and home meter

## Gas

Sensor with `device_class: gas` and `state_class: total` or `total_increasing`. The usual source is the gas meter itself; tank or cylinder setups need a different measurement.

Reading options: P1 port (via the electricity meter in the Netherlands, Belgium and Luxembourg), camera on the display, magnetometer on diaphragm meters, reed switch on meters with a magnetic pulse, RTL-SDR for AMR/ERT meters. Gas appliances such as heat pumps often report their own consumption and can be added as individual gas devices.

## Water

Sensor with `device_class: water` and `state_class: total` or `total_increasing`. With `total_increasing`, a drop from a meter reset or replacement starts a new cycle and keeps the accumulated history.

Reading options: integrations for commercial meters and monitors (for example Flume, Flo, HomeWizard, Droplet), Zigbee, Z-Wave or Matter devices, optical or proximity sensors on the rotary disk, camera reading, Wireless M-Bus. Verify compatibility with the user's meter before they buy anything.

Add it under **Settings** > **Dashboards** > **Energy**; consumption is computed from long-term statistics.

## Individual devices

Energy, water or gas of single appliances, from smart plugs, smart relays, inline flow meters or the appliance itself.

A device that only reports power or a flow rate can still be added: select that sensor, **Save**, and a dialog offers to **Create** an Integration (Riemann sum integral) helper, or to **Use sensor** if one already exists. It counts from its creation. To control its settings, create the helper yourself first and then add it.

## Upstream devices

A hierarchy prevents double counting, for example a circuit breaker meter above the plugs on that circuit, a main water meter above appliance meters, or a main gas meter above a heat pump.

1. Add every related consumption entity as an individual device first. Only listed devices can be chosen as a parent.
2. On each child, set the parent as its **upstream device**.

## Whole-home consumption meter

A meter measuring total consumption replaces the total otherwise computed from grid, solar and battery.

- Needs an energy sensor (`total` or `total_increasing`); a power sensor (`measurement`) is optional and feeds live views such as the **Now** tab.
- Only one can be configured: **Home consumption** > **Add home meter**.
- Individual devices stay a breakdown of it; the rest shows as untracked.
- Grid, solar and battery keep their own values. If the meter reads higher than the sources, the difference appears under the home's name; if lower, sources are still shown as measured.

## Sources

Adapted from the Home Assistant documentation (CC BY-NC-SA 4.0), summarised and reworded.

- https://www.home-assistant.io/docs/energy/gas/
- https://www.home-assistant.io/docs/energy/water/
- https://www.home-assistant.io/docs/energy/individual-devices/
- https://www.home-assistant.io/docs/energy/home-consumption/
