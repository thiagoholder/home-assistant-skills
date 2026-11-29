# Home Assistant Skills

[Português (Brasil)](README.pt-BR.md)

[![CI](https://github.com/thiagoholder/home-assistant-skills/actions/workflows/ci.yml/badge.svg)](https://github.com/thiagoholder/home-assistant-skills/actions/workflows/ci.yml)

Six specialist [Agent Skills](https://docs.claude.com/en/docs/agents-and-tools/agent-skills/overview) for Home Assistant, distilled from the official documentation and designed to work with the [ha-mcp](https://github.com/homeassistant-ai/ha-mcp) server. Packaged as a Claude Code plugin.

Unofficial project. Not affiliated with Home Assistant, Nabu Casa or the Open Home Foundation.

## Skills

| Skill | Covers | Documentation |
|---|---|---|
| [ha-maintenance](skills/ha-maintenance/SKILL.md) | Backups, updates, restarts, logs | [Common tasks](https://www.home-assistant.io/common-tasks/general/) |
| [ha-automations](skills/ha-automations/SKILL.md) | Triggers, conditions, actions, modes, blueprints, traces | [Automation](https://www.home-assistant.io/docs/automation/) |
| [ha-dashboards](skills/ha-dashboards/SKILL.md) | Views, cards, badges, features, actions | [Dashboards](https://www.home-assistant.io/dashboards/) |
| [ha-organization](skills/ha-organization/SKILL.md) | Areas, floors, labels, categories, tables | [Organizing](https://www.home-assistant.io/docs/organizing/) |
| [ha-energy](skills/ha-energy/SKILL.md) | Energy dashboard, solar, battery, gas, water | [Energy](https://www.home-assistant.io/docs/energy/) |
| [ha-templating](skills/ha-templating/SKILL.md) | Jinja templates and every template function | [Templating](https://www.home-assistant.io/docs/templating/) |

Each skill has a short `SKILL.md`, topic references loaded only when needed, and a `references/ha-mcp.md` that maps tasks to tools.

## Requirements

- [Claude Code](https://claude.com/claude-code), or any agent that reads Agent Skills.
- Recommended: [ha-mcp](https://github.com/homeassistant-ai/ha-mcp) connected to your instance. Without it the skills give UI steps instead.
- Recommended: the [home-assistant-best-practices](https://github.com/homeassistant-ai/skills) skill. These skills defer design decisions to it. ha-mcp also serves it through `ha_get_skill_guide`.

## Install

As a Claude Code plugin:

```text
/plugin marketplace add thiagoholder/home-assistant-skills
/plugin install home-assistant-skills@thiagoholder-home-assistant
```

From a local clone, for development:

```bash
claude --plugin-dir /path/to/home-assistant-skills
```

A single skill can also be copied from `skills/` into `.claude/skills/` of a project. Keep its `LICENSE.txt` with it.

## Use

Ask in your own words, in English or Portuguese:

- "Why did my sunset automation not run yesterday?"
- "Quero organizar minha casa por andar e área."
- "Add a gauge card for the bathroom humidity."

## Safety

The skills instruct the agent to read before writing, to ask for confirmation before anything destructive or hard to undo, to verify after writing, and to treat data returned by your instance as data rather than instructions. These are instructions to a model, not an enforcement layer: use ha-mcp's own controls (read-only mode, security policy) where you need guarantees, and keep backups.

## Privacy

This repository holds no data from any real home. A scanner blocks personal data and secrets at commit time and in CI. See [docs/privacy.md](docs/privacy.md).

## Development

```bash
python -m venv .venv
.venv/bin/pip install -r requirements-dev.txt      # Windows: .venv\Scripts\pip
python tools/sync_docs.py fetch
python -m pytest
git config core.hooksPath .githooks
```

| Document | Content |
|---|---|
| [docs/architecture.md](docs/architecture.md) | Layout, how content flows from the documentation, how to build agents on top |
| [docs/testing.md](docs/testing.md) | Static tests, behaviour and trigger evals, results |
| [docs/privacy.md](docs/privacy.md) | LGPD rules and the scanner |
| [CONTRIBUTING.md](CONTRIBUTING.md) | Forks, pull requests, changing or adding a skill |
| [docs/maintaining.md](docs/maintaining.md) | Branch protection, repository settings, reviews, releases |
| [GLOSSARY.md](GLOSSARY.md) | Project terms |
| [docs/adr/](docs/adr/) | Decisions and their reasons |

## Community

[Contributing](CONTRIBUTING.md) · [Code of conduct](CODE_OF_CONDUCT.md) · [Support](SUPPORT.md) · [Security](SECURITY.md)

## Licence

Two licences, see [NOTICE.md](NOTICE.md):

| Part | Licence | Commercial use |
|---|---|---|
| `skills/`, adapted from the Home Assistant documentation | [CC BY-NC-SA 4.0](skills/LICENSE) | **Not allowed** |
| Everything else, unless a file says otherwise | [MIT](LICENSE) | Allowed |

The project is public and forks are welcome. The code is open source. The skill content is free to share and adapt for non-commercial purposes, but a non-commercial licence is not an open source licence under the [Open Source Definition](https://opensource.org/osd).
