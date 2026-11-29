# Defer design decisions to an external companion skill

`home-assistant-best-practices` (MIT, maintained by homeassistant-ai) already covers which trigger, helper, mode or card to choose, and ha-mcp serves it to any client. Our skills carry documented behaviour, procedures and troubleshooting, defer design decisions to it, and let it win on conflict. It is installed locally but not copied into this repository, so we ship no stale fork and no two skills competing to answer the same question.

## Consequences

Without ha-mcp or that skill installed, design guidance is weaker. Behaviour evals run without it, so they measure only what these six skills add.
