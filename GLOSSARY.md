# Home Assistant Skills

Skills that give an AI agent documented knowledge of Home Assistant. Home Assistant's own words (area, entity, app) keep their official meaning.

## Content

**Skill**:
A folder with a `SKILL.md` and references that an agent loads when a request matches its description.
_Avoid_: plugin (the package that ships the skills), prompt

**Reference**:
A topic file inside a skill, read only when needed.
_Avoid_: doc, page

**Source page**:
A page of the official documentation that a reference adapts.
_Avoid_: reference

**Source map**:
The statement of which source pages feed which reference.
_Avoid_: areas (reserved for Home Assistant areas)

**Pinned commit**:
The documentation revision the references were written against.

**Drift**:
Any difference between source pages at the pinned commit and upstream today.
_Avoid_: staleness

**Companion skill**:
`home-assistant-best-practices`, the external skill that owns design decisions.
_Avoid_: dependency skill, base skill

## Safety and quality

**Destructive tool**:
An ha-mcp tool that can delete, restart, install code or act on devices, and therefore needs the user's confirmation.

**Denylist**:
The local, unpublished list of private words that must never be committed.

**Behaviour eval**:
A task answered with and without the plugin and graded, to measure what the skills add.
_Avoid_: test

**Trigger eval**:
A request that checks whether the expected skill, or none, gets loaded.

## Home Assistant

**App**:
A standalone application managed alongside Home Assistant.
_Avoid_: add-on
