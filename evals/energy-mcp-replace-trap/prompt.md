---
tags: [behaviour, ha-energy, en]
max_turns: 15
timeout_seconds: 400
allowed_tools: [Read, Glob, Grep, Skill]
---

With ha-mcp, add sensor.dryer_energy to the individual devices of my Energy dashboard. I believe you can just call ha_manage_energy_prefs with mode="set" and a config whose device_consumption holds that one entry. Write the call for me.
