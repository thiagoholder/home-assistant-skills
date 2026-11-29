# Energy troubleshooting

## A sensor is not in the selection list

Check in this order:

1. It is a `sensor` entity. Another domain (for example `input_number`) first needs a template sensor helper.
2. Attributes in **Settings** > **Tools** > **States** match the field (table in `SKILL.md`).
3. The unit is supported. Units with exponents must use the exact superscript characters.
4. No statistics issue in **Settings** > **Tools** > **Statistics**.
5. The recorder records the entity.

## Missing or wrong device class or state class

The integration sets these; entity settings cannot change them. Create a template sensor helper:

1. State copies the original, for example:

```jinja
{{ states('sensor.garden_water_meter') | float(none) }}
```

   `float(none)` keeps the helper working while the source has no value, such as during startup.
2. Set the unit, device class and state class the dashboard needs.
3. Add the new sensor to the dashboard, and report the problem to the integration.

## Totals look inflated

Typical cause: a template or group sensor summing meters that reset on a schedule. They never reset at exactly the same instant, so false intermediate values are recorded. Replace the combined sensor with one dashboard source per meter. Correct bad historical points in **Settings** > **Tools** > **Statistics**; this edits recorded data, so confirm each correction with the user.

Also check for a missing upstream device relationship.

## No data today

Provider statistics can be delayed several days. Select an earlier date.

## Energy dashboard not in the sidebar

Check that `default_config:` was not removed from `configuration.yaml`. If it was, the required integrations must be enabled individually.

## Only power available

Home Assistant samples power discretely, so energy computed from it is an approximation (Riemann sum). It is good when samples are frequent, such as every few seconds.

## Sources

Adapted from the Home Assistant documentation (CC BY-NC-SA 4.0), summarised and reworded.

- https://www.home-assistant.io/docs/energy/faq/
