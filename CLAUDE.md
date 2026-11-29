# Agent guide

Public repository of Home Assistant skills. Layout and content flow: [docs/architecture.md](docs/architecture.md). Terms: [GLOSSARY.md](GLOSSARY.md).

## Hard rules

- No personal data from any real home in any file, commit or eval ([docs/privacy.md](docs/privacy.md)). Output from ha-mcp stays out of the repository.
- Never write to a live Home Assistant instance while working on this repository. Read-only calls such as `ha_eval_template` are acceptable; do not store their output.
- Before work on skill content, load `home-assistant-best-practices` and read the references it names. Skills here must not contradict it.
- Facts come from `.cache/rendered/` (official documentation) or the live ha-mcp tool schema.
- Do not hand-edit `card-index.md` or `function-index.md`; run `python tools/sync_docs.py index`.
- Run `python -m pytest` before declaring work done.
- `main` is protected: work on a branch and open a pull request ([docs/maintaining.md](docs/maintaining.md)).
- `claude plugin eval` costs money and publishes a report by default: ask first, and pass `--no-publish`.
