# Hand-distilled references, pinned to a documentation commit

The six areas hold about 1.6 MB of markdown, too much to load usefully. References are condensed by hand (or agent) from the markdown source at one recorded commit, with a hash per page; only the card and template function indexes are generated. Reading the source repository instead of the website gives exact versions and change detection.

## Considered Options

- Fetch documentation at run time: always current, but slower, needs network, and gives no curated traps or safety rules.
- Generate every reference automatically: cheap to refresh, but verbose and a verbatim copy.

## Consequences

Refreshing needs human review. The weekly drift check says which references to revisit; nothing updates them automatically.
