# Reload, restart, reboot, shut down

UI path for all: **Settings** > **System** > power icon (top right). Administrator rights required.

| Operation | UI | Action | Command line |
|---|---|---|---|
| Quick reload (no confirmation step) | **Quick reload** | `homeassistant.reload_all` | - |
| Reload one part | **Settings** > **Tools** > **YAML** | per-domain reload | - |
| Restart | **Restart Home Assistant** > **Restart** | `homeassistant.restart` | OS: `ha core restart`; Container: restart it, e.g. `docker restart homeassistant` |
| Safe mode | **More options** > **Restart Home Assistant in safe mode** | `homeassistant.restart` with safe mode on | OS: `ha core restart --safe-mode` |
| Reboot (OS) | **More options** > **Reboot system** | `hassio.host_reboot` | `ha host reboot` |
| Shut down (OS) | **More options** > **Shut down system** | `hassio.host_shutdown` | `ha host shutdown` |
| Stop Core only | - | `homeassistant.stop` (does not start again by itself) | - |

Notes:

- Quick reload covers every integration that supports reloading, core configuration, themes and custom templates. An integration added in YAML for the first time still needs a restart.
- These actions work for administrators only. A non-admin pressing a dashboard button gets a failure; an automation started by a trigger can use them.
- The restart dialog lists running automations and scripts that will be interrupted. During a backup the button becomes **Wait and restart** (or reboot, shut down).
- No restart or safe mode during a database upgrade (shown in **Notifications**).
- Safe mode loads no custom integrations or community frontend modules. If the problem disappears there, one of them is the likely cause. A normal restart leaves safe mode.
- Before shutting down, make sure someone can physically power the device on again.

## Sources

Adapted from the Home Assistant documentation (CC BY-NC-SA 4.0), summarised and reworded.

- https://www.home-assistant.io/common-tasks/general/restarting/
