# Privacy and LGPD

A smart home produces personal data: names, presence, location, routines, camera images, network identifiers and credentials. Under Brazil's LGPD (Lei 13.709/2018), and similar laws, publishing it is processing it. This repository is public, so the rule is simple: **no data from any real home, ever.**

## Rules

1. No real names, entity IDs, device names, room layouts, addresses, coordinates, IP or MAC addresses, tokens, URLs of an instance, logs, traces, backups or screenshots.
2. Examples are invented and generic (`light.living_room`), or use documentation ranges (`192.0.2.0/24`, `example.com`).
3. Binary files are refused: images cannot be inspected automatically.
4. Commits use a GitHub `noreply` address.
5. Output from ha-mcp is never pasted into files, issues or pull requests without redaction.
6. Eval cases are fictional and cannot reach an instance: only read-only local tools are allowed.

Maintainers also enable the e-mail privacy settings of their account, see [maintaining.md](maintaining.md).

## Automatic gate

`tools/scan_privacy.py` reports file, line and rule, never the matched value.

| Run by | Command |
|---|---|
| pre-commit hook | `--staged`, plus a check of the commit address |
| CI | `--history` (files and commit metadata) |
| tests | repository scan and one test per rule |

Rules: e-mail, IP address, MAC address, Zigbee IEEE address, JWT, GitHub token, other API keys, private key, assigned secret, coordinates, 32-character registry ID, remote access URL, user home path, CPF/CNPJ, phone number, binary file, and your own denylist.

Enable the hook once per clone:

```bash
git config core.hooksPath .githooks
```

## Your own words

Pattern rules cannot know that a word is your child's name. Put such words in `.privacy-denylist` at the repository root, one per line. The file is ignored by git, so it protects without publishing the list. It exists only on your machine: CI cannot check it.

## Limits

The scanner catches known shapes. It does not understand context, so a personal detail written in ordinary prose can pass. Read the diff before every push. `git commit --no-verify` skips the hook; CI still runs, but by then a pushed commit is already public.

## If something leaks

1. Revoke exposed credentials first. Removing text from git does not make a secret safe again.
2. Remove it from history (`git filter-repo`), force-push, and ask GitHub Support to purge cached views.
3. Assume forks and caches may keep a copy. Assess whether the people affected, and the authority (ANPD), must be informed.

Report a leak privately as described in [SECURITY.md](../SECURITY.md).
