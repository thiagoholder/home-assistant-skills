# Logs

Administrator rights required.

## View and download

**Settings** > **System** > **Logs** shows Core errors and warnings, repeated messages merged with a count, reset at each restart. **Menu** > **Show raw logs** shows everything, including older messages. Search by word, filter by integration (each shows its message count per level) and, in condensed logs only, by level (**Critical**, **Error**, **Warning**). For Core logs the page keeps the last search, filters and raw or condensed view until the browser tab closes; the view is also in the page URL, so it can be bookmarked.

**Download logs** saves the selected log; in raw view you choose how many of the newest lines. OS also offers Supervisor, host, app and earlier-startup logs. For one integration, debug logging and diagnostics are described in https://www.home-assistant.io/docs/configuration/troubleshooting/.

## Sensitive information

Logs can contain user names, device names, Wi-Fi name, IP and MAC addresses, host names, entity IDs, coordinates and URLs with keys. Integrations are asked to keep credentials out, which is not guaranteed: debug logging often records raw payloads, and custom integrations are not reviewed.

Prefer the integration's **diagnostics** download, which hides known sensitive values.

## Redacting before sharing

1. Download soon after the problem, with enough lines to include it.
2. Delete unrelated lines.
3. Search for `Login attempt`, `login for`, `wireless network`, `http`, `mac=`, `lat`, `gps`, `coordinate`, `key`, `token`, `password`, plus known values (network name, user names, device names, the start of the local IP range). Also read the rest: searches miss things.
4. Replace each value with a placeholder, the same one for the same value (`DEVICE_1`, `DEVICE_2`, `REDACTED`). Keep timestamps, integration names and error text.
5. Share only the edited copy. If a credential was ever shared, revoke it and create a new one.

## Where logs live

| Installation | Location |
|---|---|
| OS | System journal, kept across startups until space runs out. No `home-assistant.log` unless enabled |
| Container | `home-assistant.log` in the configuration folder, previous run in `home-assistant.log.1`, plus the runtime log (`docker logs homeassistant`). With `HA_DISABLE_LOG_FILE` set, no file, and the Logs page cannot show or download raw logs |

Crash details are written to `home-assistant.log.fault` on both.

## Sources

Adapted from the Home Assistant documentation (CC BY-NC-SA 4.0), summarised and reworded.

- https://www.home-assistant.io/common-tasks/general/logs/
