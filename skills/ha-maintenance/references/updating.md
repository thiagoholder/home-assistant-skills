# Updating Home Assistant, apps and devices

Installing or skipping needs an administrator account. Updates are listed in **Settings** > **System** > **Updates**, grouped in cards: Home Assistant (OS only), one per integration with updates, and Apps (OS only). **Check for updates** refreshes now.

| Task | How |
|---|---|
| Update Home Assistant itself | Prepare a backup and read the release notes. OS: see https://www.home-assistant.io/common-tasks/os/. Container: replace the container (it does not appear on the Updates page), see https://www.home-assistant.io/common-tasks/container/ |
| Update one app, integration or device | Select it, review versions and release notes and any message above them (information, warning or error, for example a battery device that takes hours or must be woken, or must not be interrupted), for apps choose **Keep backup of the last version**, **Update** |
| Update a whole card | **Update all**. Creates **no** backups, not even for apps. Not offered for the Home Assistant card |
| Skip a version | Select it > **Skip**; hidden until a newer one. An auto-updating app needs **Auto update** off first |
| Restore a skipped one | Three dots > **Show skipped updates** > select > **Clear skipped** |
| From automations | Actions `update.skip` and `update.clear_skipped` |
| Auto update an app | **Settings** > **Apps** > app > **Info** > **Auto update** |

Automatic app updates wait at least a day after release, back the app up first, and hold back versions marked breaking. Home Assistant Core and the operating system never update by themselves.

Some updates only appear for information and must be installed with the manufacturer's app or website.

## Sources

Adapted from the Home Assistant documentation (CC BY-NC-SA 4.0), summarised and reworded.

- https://www.home-assistant.io/common-tasks/general/updating/
