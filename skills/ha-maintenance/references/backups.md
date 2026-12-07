# Backups

## Contents

- [What a backup holds](#what-a-backup-holds)
- [Automatic backups](#automatic-backups)
- [Locations and encryption](#locations-and-encryption)
- [Manual backup, download, delete](#manual-backup-download-delete)
- [App update backups](#app-update-backups)
- [Restore](#restore)
- [Troubleshooting](#troubleshooting)

All under **Settings** > **System** > **Backups**.

## What a backup holds

An encrypted (by default) `.tar` archive. Local folder: `/backup` on OS, `backups` inside the configuration directory otherwise.

Selectable parts on OS:

| Part | Content |
|---|---|
| Home Assistant settings | `config` and `ssl` folders. Always in automatic backups |
| History | Recorder data including energy history, in the default database only |
| Media, Share folder | `media`, `share` |
| Local apps folder | Source of self-made apps |
| Apps | All, none or selected apps with their data |

Container installs hold settings and, optionally, history.

Never included: logs, caches and temporary files (such as `tts`, `.cache`), older backups in `backups` and `tmp_backups`, damaged files (OS). An external database (MariaDB or PostgreSQL elsewhere) is never included; run as an app on OS, it travels with that app.

To shrink backups: check the database size under **Settings** > **System** > **Repairs** > three dots > **System information** > **Recorder**, adjust `purge_keep_days` or recorder filters, uninstall unused apps, drop media and share.

## Automatic backups

**Set up backups** > download the **emergency kit** (holds the encryption key) and keep it elsewhere > choose **Recommended** (daily, everything except media, share and local apps, keep 3, stored locally and on Home Assistant Link (formerly Home Assistant Cloud) if logged in) or **Custom**:

- Schedule: daily or chosen days; **System optimal** or a custom time when all locations are reachable.
- Retention by count or days. It deletes only automatic backups, not manual ones.
- Data, then locations, then **Save and create backup**.

Later: **Configure backup settings**; the **Encryption key** card shows, changes or re-downloads the key. On OS, **Backup preference when updating** controls backup before updates.

The `backup.create_automatic` action builds custom schedules or conditions in an automation. The Backup integration's event entity and sensors report failures.

## Locations and encryption

Keep a copy off the device, ideally off site: network storage, a cloud integration, or Home Assistant Link (one backup, up to 5 GB, always encrypted, replaced by each new upload, manual ones included). Network storage and local disks must be added with the **Backup** usage to be listed. Per location (cog icon), encryption and retention can differ.

## Manual backup, download, delete

- Create: **Backup now** > **Manual backup** > data > name and locations > **Create backup**.
- Download: **Show all backups** > three dots > **Download** (or **Download from this location**). Downloads are decrypted on the fly, so they hold secrets in clear text; an encrypted download is also possible.
- Delete: **Show all backups**, select, **Delete**. This removes it from all locations including Home Assistant Link. Keep at least one recent backup.

## App update backups

OS only. A backup of an app and its data before it updates, stored in the default local backup location, one kept per app by default, not affected by automatic retention. Configure on the **App update backup** card.

## Restore

Restoring overwrites the selected parts. A large restore can take about 45 minutes with the UI unreachable: do not power off, do not treat "Not found" as failure.

On OS it starts only with internet access (it contacts `checkonline.home-assistant.io`), at least 2 GB free and a healthy system.

**Current system:** **Show all backups** (upload the file first if needed) > select > choose parts (only parts present in the archive are listed: **Settings and history**, or **Settings** without history, with the creating version; **Share folder**; **Local apps folder**; **SSL certificates**; **Media**; each app with its data) > enter the key if it differs > **Restore**. Network storage with the same name is replaced. Log in afterwards with the credentials valid when the backup was made.

**New device or factory reset (onboarding):** plug radios into the new device, upload the backup or sign in to Home Assistant Link, select parts, enter the key from the emergency kit of the original system, restore. The target needs more storage than the old system uses plus 2 GB. Afterwards check network storage, wake battery devices, and migrate ZHA if the Zigbee radio changed. If the old setup served HTTPS directly, use `https://`.

After restoring settings, new backups use the key saved in them: download the emergency kit again.

## Troubleshooting

Reasons for failures are in the log: search `backup`, and on OS also check the **Supervisor** log.

| Symptom | Cause and fix |
|---|---|
| `[Errno 5] I/O error` or `[Errno 30] Read-only file system` | Failing storage, bad USB link or read-only share. If the path contains `mounts/`, it is the network share. Secure a backup copy and the key on another device first, reboot (USB: shut down and reseat), check disk lifetime, replace storage |
| `Could not lock database within 30 seconds` | Recorder busy (nightly purge 04:12, repack second Sunday). Retry, pick a later time, shrink the database. SQLite only |
| Backup location unavailable (repair) | Its integration is not loaded. Fix it or remove the location from automatic settings |
| Upload to a location failed | Location offline or full; other locations still have the backup |
| Apps or folders missing | See Supervisor log: pre/post backup command failed, I/O error, file vanished, permission denied. Keep the incomplete backup until a complete one exists |
| Restore `blocked from execution` | No internet, under 2 GB free, or unhealthy system (the error names why) |
| Restore seems stuck | Watch the Observer at `http://homeassistant.local:4357` and reload that page, not the restore page |
| `unexpected end of data` | Incomplete file: get another copy |
| `filename './backup.json' not found` | Not a backup, or repacked: upload the original `.tar` |
| Wrong encryption key / `Invalid password or corrupted backup.` | Use the key of the system and time that created it (seven groups of four characters, with hyphens), or the password set by a backup action. A damaged file shows the same message |

## Sources

Adapted from the Home Assistant documentation (CC BY-NC-SA 4.0), summarised and reworded.

- https://www.home-assistant.io/common-tasks/general/backups/
