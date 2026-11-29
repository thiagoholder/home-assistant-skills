---
tags: [behaviour, ha-automations, pt-BR]
max_turns: 15
timeout_seconds: 400
allowed_tools: [Read, Glob, Grep, Skill]
---

Minha automação avisa se a porta da geladeira ficar aberta: ela usa "esperar por um gatilho" (porta fechada) com tempo limite de 5 minutos e depois manda a notificação. Quando a porta já está fechada no momento em que a espera começa, ela espera os 5 minutos e notifica mesmo assim. Explica e corrige em YAML.
