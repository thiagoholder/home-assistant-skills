# Security policy

## Reporting

Report vulnerabilities, unsafe instructions in a skill, or personal data found in this repository through GitHub's private vulnerability reporting (**Security** > **Report a vulnerability**). Do not open a public issue, and do not copy the sensitive value into the report: give the file and line.

Only the latest `main` is supported. Reports are handled on a best-effort basis.

## In scope

- A skill that leads an agent to act destructively without confirmation, to leak data, or to follow instructions found in instance data.
- Personal data or credentials in files or history.
- Problems in `tools/` or the workflows.

## Out of scope

Vulnerabilities in Home Assistant or ha-mcp belong to those projects.

## What this project cannot guarantee

Skills are instructions for a model. For enforced limits use ha-mcp's read-only mode and security policy, limit the token's permissions, and keep backups.
