# Entities, polling and integrations

## Disabled entities

Many integrations ship less-used entities (for example signal strength) disabled. Enable or disable them singly or in bulk: https://www.home-assistant.io/docs/configuration/customizing-entities/. A "missing" entity is often just disabled.

## Polling or push

Find the entity's integration (**Settings** > **Devices & services** > **Entities**, **Integration** column), then its documentation: the IoT class ending in Push or Polling is a general indication, and a **Data updates** section gives per-entity detail.

## Custom polling interval

Use it to poll rarely, only at certain times, or within a provider's rate limit.

1. **Settings** > **Devices & services** > integration > entry's three dots > **System options** > turn off **Enable polling for changes** > **Update** (restart if asked).
2. Create an automation with the wanted triggers and conditions, calling `homeassistant.update_entity` on the entities. It accepts entities only, not areas, devices or labels.

Many integrations update at most once every 10 seconds; faster requests wait.

```yaml
alias: Poll the inverter during daylight
triggers:
  - trigger: time_pattern
    minutes: "/5"
conditions:
  - condition: sun
    after: sunrise
    before: sunset
actions:
  - action: homeassistant.update_entity
    target:
      entity_id: sensor.inverter_power
```

## Adding an integration or another instance

**Settings** > **Devices & services** > **Add integration** > search > follow the integration's own steps > in **Name and assign**, optionally name each device or service and pick an area > **Finish** (**Skip and finish** if nothing changed). For another instance, open the integration and use its add button (**Add device**, **Add hub**, **Add service** or **Add entry**); no button means only one instance is allowed, as with MQTT.

## Removing an integration instance

**Settings** > **Devices & services** > integration card > three dots next to the entry (listed under **Devices**, **Hubs**, **Services** or **Integration entries**) > **Delete** > confirm. Its devices and entities are deleted too. Restart if asked. If offered to delete application credentials, keeping them makes re-adding automatic. Some integrations also need steps on the device or service: check their documentation.

## Sources

Adapted from the Home Assistant documentation (CC BY-NC-SA 4.0), summarised and reworded.

- https://www.home-assistant.io/common-tasks/general/
- https://www.home-assistant.io/common-tasks/general/integrations/
