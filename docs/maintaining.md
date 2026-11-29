# Maintaining the repository

## Maintainer account

Set this once under the GitHub account's **Settings** > **Emails**, before merging anything:

- **Keep my email addresses private**
- **Block command line pushes that expose my email**

Without the first one, a merge made on github.com can record a personal address in `main`.

## Protection of `main`

The rulesets are kept in [.github/rulesets/](../.github/rulesets/). GitHub does not read these files by itself.

| Ruleset | Rules | Who can bypass |
|---|---|---|
| `main-integrity` | No deletion, no force push, linear history, the `test` check must pass on an up-to-date branch | nobody |
| `main-review` | Pull request, one code owner approval, resolved conversations | repository admin, only when merging a pull request |
| `release-tags` | `v*` tags cannot be moved or deleted | nobody |

The admin bypass exists because a sole maintainer cannot approve their own pull request. Remove it once there is a second maintainer.

Apply a ruleset to a new repository or fork:

```bash
gh api -X POST repos/OWNER/REPO/rulesets --input .github/rulesets/main-integrity.json
```

To change an existing one, use `PUT repos/OWNER/REPO/rulesets/ID` with the edited file.

## Repository settings

| Area | Setting |
|---|---|
| Merging | Squash only, branch deleted after merge, no auto-merge |
| Actions | Only actions made by GitHub, pinned to a full commit SHA |
| Workflow token | Read only, cannot approve pull requests |
| Pull requests from forks | Workflows from any external contributor wait for approval |
| Security | Secret scanning with push protection, Dependabot alerts and updates, code scanning, private vulnerability reporting |

## Reviewing a pull request

1. Read the whole diff before approving the workflow run of an external contributor, especially changes to `.github/`, `tools/` and `tests/`: they execute code.
2. Read skill changes as instructions an agent will obey. Reject anything that weakens the safety section, sends data elsewhere or acts without confirmation.
3. Check new facts against the linked source.
4. Look for personal data the scanner cannot recognise.

Never run `claude plugin eval` on an unreviewed pull request: it loads the plugin with your credential.

## Releases

1. Update `CHANGELOG.md` and the version in `.claude-plugin/plugin.json` through a pull request.
2. Tag `main` as `vX.Y.Z` and publish a GitHub release.

## Documentation drift

A weekly workflow fails when upstream pages change. Follow [architecture.md](architecture.md#updating-to-newer-documentation).
