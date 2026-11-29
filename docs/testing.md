# Testing

Three layers. Only the first one is free and runs in CI.

| Layer | Question it answers | Needs | Cost |
|---|---|---|---|
| Static tests | Are the skills well formed, sourced, safe and free of personal data? | Python | none |
| Behaviour evals | Does an answer get better with the plugin? | Claude Code | model usage |
| Trigger evals | Does the right skill load, and only then? | Claude Code | model usage |

## Static tests

```bash
python -m venv .venv
.venv/bin/pip install -r requirements-dev.txt   # Windows: .venv\Scripts\pip
python tools/sync_docs.py fetch                 # documentation at the locked commit
python -m pytest -rs
python tools/scan_privacy.py --history
claude plugin validate .
```

Validation passes with two expected warnings, so `--strict` fails: `CLAUDE.md` at the root guides contributors and is not meant to ship as plugin context, and the plugin has no icon yet.

Without `fetch`, the tests that compare against the documentation checkout are skipped, and `-rs` says so.

| File | Checks |
|---|---|
| `test_skill_structure.py` | Front matter, length, links, the companion hand-off, an identical safety section in every skill |
| `test_examples.py` | YAML and Jinja examples parse, use current syntax and name only documented template functions |
| `test_template_claims.py` | Statements about Jinja behaviour that a sandbox can prove |
| `test_ha_mcp_usage.py` | Only existing ha-mcp tools and parameters; destructive tools sit under a confirmation heading |
| `test_sources.py` | Every page in scope feeds a reference, attribution links, generated indexes are current |
| `test_sync_docs.py` | The documentation sync tool |
| `test_privacy.py` | Each scanner rule fires, and the repository is clean |
| `test_evals.py` | Eval suites are complete, in both languages, and use read-only tools |
| `test_repository_policy.py` | Community files, per-skill licences, pinned read-only workflows, branch rulesets |

What they cannot prove: that a summary is correct, or that an example works on a real instance. `test_ha_mcp_usage.py` compares against a snapshot in `tests/data/ha_mcp_tools.json`, so a change in ha-mcp is only noticed when the snapshot is refreshed.

## Evals

Evals call a model with your own credential. `claude plugin eval` publishes its report to claude.ai by default, so always pass `--no-publish`. Cases allow only `Read`, `Glob`, `Grep` and `Skill`: no eval can reach a Home Assistant instance. Results are ignored by git.

### Behaviour

18 cases in `evals/`, three per skill, in English and Portuguese. Each runs with and without the plugin, and a model judge applies the written criteria. Under this mode the "skill was invoked" grader is reported but not scored.

```bash
claude plugin eval . --runs 1 --model claude-sonnet-5-5 --judge-model claude-sonnet-5-5 \
  --no-publish --trust-plugin --threshold 0 --max-cost-usd 20 -j 4
```

Add `--case <name>` to run one case.

### Triggering

16 cases in `trigger-evals/`: two per skill and four near misses that must load nothing (Grafana, Ansible, a database backup script, a spreadsheet).

```bash
claude plugin eval . --eval-dir trigger-evals --ablation none --runs 1 \
  --model claude-sonnet-5-5 --no-publish --trust-plugin --threshold 0 --max-cost-usd 6 -j 3
```

## Results

Run on 2026-11-29 with Claude Code 2.1.332, `claude-sonnet-5-5` as model and judge, **one run per case and arm**. Treat the numbers as indicative: a single run cannot separate a small effect from chance. The 60 runs reported a cost of about USD 4.90.

### Behaviour, first run (36 runs)

| Skill | With plugin | Without |
|---|---|---|
| ha-automations | 1.00 | 0.44 |
| ha-dashboards | 0.67 | 0.67 |
| ha-energy | 0.89 | 0.61 |
| ha-maintenance | 1.00 | 0.67 |
| ha-organization | 0.67 | 0.67 |
| ha-templating | 1.00 | 1.00 |
| **All** | **0.87** | **0.68** |

A skill was invoked in 13 of the 18 runs that had the plugin.

### Fixes and rerun (8 runs)

| Case | First run, with / without | Change | Rerun, with / without |
|---|---|---|---|
| `dashboards-edit-generated` | 0.50 / 0.50 | State that the documentation gives no way back after taking control | 1.00 / 0.50 |
| `dashboards-hide-is-not-security` | 0.50 / 1.00 | Answer a blocking question with a plain "no"; state the limits of admin-only dashboards | 1.00 / 1.00 |
| `energy-mcp-replace-trap` | 0.67 / 0.67, skill not loaded | Description covers ha-mcp energy calls; the replace trap moved into `SKILL.md` | 1.00 / 0.67 |
| `organization-delete-label-templates` | 0.00 / 0.00, skill not loaded | Prompt rewritten (it asked for an action that no eval can perform); description covers deletion; the blind spot moved into `SKILL.md` | 1.00 / 0.50 |

These changes were made after seeing the failures and are measured on the same cases, so the rerun shows that the fixes work there, not that they generalise. The full suite was not rerun.

### Triggering (16 runs)

15 of 16 passed. All four near misses loaded nothing. `templating-2` (what a "No filter named" error means) was answered without loading a skill; the description was left as is rather than tuned to one prompt.

### Weak spots

- The three templating cases score 1.00 without the plugin too, and the skill loaded in only one of them. They do not show that the skill helps; harder cases are needed.
- `automations-pasted-yaml-vanishes` passed with the plugin although no skill was loaded, so its gain cannot be credited to the skill content.
- Two organization cases also pass without the plugin.
- The companion best-practices skill and ha-mcp were absent, so combined behaviour is untested.

## Optional check against a live instance

Template examples can be rendered with the ha-mcp tool `ha_eval_template`, which only reads. Do not save what it returns: it describes a real home. No test or eval writes to an instance, so the write procedures in the skills are **not** verified end to end.
