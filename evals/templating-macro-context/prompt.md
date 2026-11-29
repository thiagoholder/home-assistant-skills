---
tags: [behaviour, ha-templating, en]
max_turns: 15
timeout_seconds: 400
allowed_tools: [Read, Glob, Grep, Skill]
---

I moved a macro to config/custom_templates/notify.jinja. It uses trigger.entity_id, and when I import it in an automation the template fails. How do I fix it?
