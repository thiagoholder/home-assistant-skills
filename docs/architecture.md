# Architecture

## Layout

```text
.claude-plugin/      plugin and marketplace manifests
skills/<name>/       SKILL.md and references/ (the product, CC BY-NC-SA 4.0)
sources/map.json     which documentation pages feed which reference
sources/lock.json    pinned documentation commit and a hash per page
tools/               sync_docs.py, scan_privacy.py
tests/               static tests
evals/               behaviour evals (with and without the plugin)
trigger-evals/       does the right skill load?
.githooks/           pre-commit privacy gate
.github/workflows/   tests on push and pull request, weekly drift check
.github/rulesets/    branch and tag protection (see maintaining.md)
.github/             also code owners, issue and pull request templates, Dependabot
```

Local only, never committed: `.cache/` (documentation checkout), `.agents/` and `.claude/` (the companion best-practices skill installed locally), `.privacy-denylist`, eval results.

## Content flow

```text
home-assistant.io (GitHub)
   │  sync_docs.py fetch       sparse checkout of the locked commit
   ├─ sync_docs.py render      markup stripped, for the author to read
   ├─ sync_docs.py index       card-index.md, function-index.md (generated)
   └─ authored by hand/agent   the other references (summarised, reworded)
sync_docs.py lock              records what the references were written against
sync_docs.py drift             lists changed pages and the references they feed
```

Tests prove that every page in scope feeds at least one reference, that each reference links the pages it adapts, and that generated indexes match the locked commit. They cannot prove a summary is correct: that is review work, helped by evals.

## Updating to newer documentation

1. `python tools/sync_docs.py drift` names the changed pages and affected references.
2. `python tools/sync_docs.py fetch --ref current`, then `render`.
3. Revise the affected references from `.cache/rendered/`.
4. `python tools/sync_docs.py lock`, then `index`.
5. `python -m pytest`, then the evals for the touched skills.

A new upstream page inside an existing folder fails the coverage test until a reference claims it. A new template function or card page is picked up by `index`.

## Three layers of knowledge

| Layer | Owner | Answers |
|---|---|---|
| Design judgement | `home-assistant-best-practices` (external) | Which approach should be used? |
| Documented behaviour | these six skills | How does it work, how do I do it, why did it break? |
| Live state and actions | ha-mcp tools | What is in this instance? Change it. |

Where the first two disagree, the best-practices skill wins. The live tool schema wins over any parameter written in a reference.

## Building agents, hooks and harnesses on top

The plugin layout leaves room for `agents/`, `commands/`, `hooks/` and an `.mcp.json` next to `skills/`, with no reorganisation.

- **Subagent:** list the skills it needs in its definition, and restrict its tools. A diagnosis agent needs only ha-mcp read tools; give write tools to a separate agent.
- **Hook:** the `destructive` list in [tests/data/ha_mcp_tools.json](../tests/data/ha_mcp_tools.json) is a ready input for a pre-tool-use hook that forces confirmation, turning the written rule into an enforced one.
- **Agent SDK or other harness:** load a skill directory as is. `SKILL.md` front matter is the routing key; references are read on demand. Nothing depends on Claude Code except the plugin manifests and `claude plugin eval`.
- **Retrieval:** `sources/map.json` and the `## Sources` sections give provenance per file.

Anything that ships the contents of `skills/` inherits the non-commercial share-alike licence.

No plugin `.mcp.json` is included on purpose: ha-mcp is configured per user, with that user's address and token, which must never live in this repository.
