# Template patterns

Check first whether a group, min/max, threshold or statistics helper already does the job; the best-practices skill prefers them.

## Contents

- [Count](#count)
- [Aggregate numbers](#aggregate-numbers)
- [Which one is extreme](#which-one-is-extreme)
- [Sentences](#sentences)
- [Missing values](#missing-values)
- [Attributes, JSON and labels](#attributes-json-and-labels)
- [Latch and hold](#latch-and-hold)
- [Tutorial outcomes](#tutorial-outcomes)

## Count

```jinja
{{ states.binary_sensor
   | selectattr('attributes.device_class', 'eq', 'door')
   | selectattr('state', 'eq', 'on')
   | list | count }}
```

## Aggregate numbers

Drop unavailable entities **before** converting.

```jinja
{{ states.sensor
   | selectattr('attributes.device_class', 'eq', 'power')
   | selectattr('entity_id', 'has_value')
   | map(attribute='state') | map('float') | sum | round(1) }}
```

Replace `sum` with `min`, `max` or `average` as needed, and handle an empty list when the result must not fail.

## Which one is extreme

```jinja
{% set temps = states.sensor
   | selectattr('attributes.device_class', 'eq', 'temperature')
   | selectattr('entity_id', 'has_value') | list %}
{% set ns = namespace(top=none) %}
{% for sensor in temps %}
  {% if ns.top is none or sensor.state | float(0) > ns.top.state | float(0) %}
    {% set ns.top = sensor %}
  {% endif %}
{% endfor %}
{{ ns.top.name ~ ': ' ~ ns.top.state if ns.top is not none else 'No readings' }}
```

Most recently changed: `entities | max(attribute='last_changed')`.

## Sentences

```jinja
{% set names = states.light | selectattr('state', 'eq', 'on')
   | map(attribute='name') | list %}
{% if not names %}
  No lights are on.
{% elif names | count == 1 %}
  {{ names[0] }} is on.
{% else %}
  {{ names[:-1] | join(', ') }} and {{ names[-1] }} are on.
{% endif %}
```

Plurals: `{{ 's' if count != 1 }}`.

## Missing values

```jinja
{{ state_attr('sensor.example', 'unit') | default('not available', true) }}
```

`default` does not help with `states()`, which returns the text `unknown`; branch on `has_value` instead.

## Attributes, JSON and labels

List every attribute, guarding against a missing entity (its state object is `none`):

```jinja
{% set entity = states.sensor.outdoor_temperature %}
{% if entity is not none %}
  {% for key, value in entity.attributes.items() %}
    {{ key }}: {{ value }}
  {% endfor %}
{% endif %}
```

```jinja
{% set data = '{"temp": 22.5, "humidity": 60}' | from_json %}
{{ data.temp }}
```

```jinja
{{ label_entities('Heating Zone')
   | select('is_state_attr', 'hvac_action', 'heating')
   | list | count > 0 }}
```

## Latch and hold

Hysteresis in a template binary sensor, on below 18 and off at 20 (a threshold helper or generic thermostat may fit better):

```jinja
{{ states('sensor.temperature') | float(20) < 18
   or (this.state == 'on' and states('sensor.temperature') | float(20) < 20) }}
```

Keep the last good value through dropouts with a trigger-based template (YAML only):

```yaml
template:
  - triggers:
      - trigger: state
        entity_id: sensor.outdoor_temperature
        not_to:
          - unknown
          - unavailable
    sensor:
      - name: Outdoor temperature (held)
        unique_id: outdoor_temperature_held
        state: "{{ states('sensor.outdoor_temperature') }}"
        device_class: temperature
        state_class: measurement
        unit_of_measurement: "°C"
```

## Tutorial outcomes

The documentation walks through two complete builds:

- Average home temperature: write the averaging template in the editor, create it as a template sensor helper with unit, device class and state class, then add it to a dashboard.
- Low battery alert: list `device_class: battery` sensors under a threshold with their area, optionally add low-battery binary sensors and exclusions, send it from a scheduled automation, and test it.

## Sources

Adapted from the Home Assistant documentation (CC BY-NC-SA 4.0), summarised and reworded.

- https://www.home-assistant.io/docs/templating/patterns/
- https://www.home-assistant.io/docs/templating/tutorial-average-temperature/
- https://www.home-assistant.io/docs/templating/tutorial-battery-alerts/
