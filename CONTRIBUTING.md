# Contributing

Contributions are welcome. By taking part you accept the [code of conduct](CODE_OF_CONDUCT.md).

## Forks and pull requests

1. For anything larger than a fix, open an issue first.
2. Fork the repository and create a branch. `main` accepts changes only through pull requests.
3. Make one focused change and fill in the pull request template.
4. Workflows from external contributors wait for a maintainer to approve them.
5. A maintainer reviews. The `test` check must pass on an up-to-date branch. The pull request is squashed.

Using your own fork:

- Keep both licences, the notices and the attribution. Say what you changed.
- Anything adapted from `skills/` stays under CC BY-NC-SA 4.0 and cannot be used commercially.
- Do not present your fork as this project, or as endorsed by Home Assistant, Nabu Casa or the Open Home Foundation.
- Before publishing a plugin of your own, change the names and owner in `.claude-plugin/`.
- Never add data from a real home. A fork is public too.

## Setup

```bash
python -m venv .venv
.venv/bin/pip install -r requirements-dev.txt      # Windows: .venv\Scripts\pip
python tools/sync_docs.py fetch
git config core.hooksPath .githooks
git config user.email "ID+USER@users.noreply.github.com"
python -m pytest
```

Read [docs/privacy.md](docs/privacy.md) first. The privacy check also reads commit addresses, so pull requests with a personal address fail.

## Changing a skill

1. Start from the official page (`python tools/sync_docs.py render`, then `.cache/rendered/`). Do not write facts from memory.
2. Reword and condense; do not copy passages.
3. Keep `SKILL.md` under 500 lines: workflow, traps and pointers. Detail goes to `references/`.
4. A `description` says what the skill does and when to use it. It decides whether the skill ever loads.
5. Explain why a rule exists instead of shouting it.
6. Examples use current syntax (`triggers:`, `action:`), `entity_id` or `area_id`, and invented names.
7. New facts about ha-mcp come from the live tool schema; update [tests/data/ha_mcp_tools.json](tests/data/ha_mcp_tools.json) when tools change.
8. Keep the safety section identical in all six skills.
9. Add or adjust an eval case for the behaviour you changed, and run it ([docs/testing.md](docs/testing.md)).

## Adding a skill

Add its entry to `sources/map.json`, the folder under `skills/`, its name to `tests/conftest.py`, at least three behaviour cases and two trigger cases. The tests list what is still missing. Anthropic's [skill-creator](https://github.com/anthropics/skills/tree/main/skills/skill-creator) is the recommended authoring workflow.

## Licence of contributions

Contributions to `skills/` are accepted under CC BY-NC-SA 4.0, all others under MIT. Submit only work you have the right to license that way.
