---
tags: [behaviour, ha-templating, en]
max_turns: 15
timeout_seconds: 400
allowed_tools: [Read, Glob, Grep, Skill]
---

In my blueprint I have `trigger_variables:` with `cutoff: "{{ now().hour }}"` and now none of the triggers ever fire, although the automation still shows as enabled. What is going on?
