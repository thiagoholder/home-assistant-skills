# Skills para Home Assistant

[English](README.md)

[![CI](https://github.com/thiagoholder/home-assistant-skills/actions/workflows/ci.yml/badge.svg)](https://github.com/thiagoholder/home-assistant-skills/actions/workflows/ci.yml)

Seis [Agent Skills](https://docs.claude.com/en/docs/agents-and-tools/agent-skills/overview) especialistas em Home Assistant, destiladas da documentação oficial e preparadas para trabalhar com o servidor [ha-mcp](https://github.com/homeassistant-ai/ha-mcp). Empacotadas como plugin do Claude Code.

Projeto não oficial, sem vínculo com Home Assistant, Nabu Casa ou Open Home Foundation.

## Skills

| Skill | Cobre | Documentação |
|---|---|---|
| [ha-maintenance](skills/ha-maintenance/SKILL.md) | Backups, atualizações, reinício, logs | [Tarefas comuns](https://www.home-assistant.io/common-tasks/general/) |
| [ha-automations](skills/ha-automations/SKILL.md) | Gatilhos, condições, ações, modos, blueprints, rastros | [Automação](https://www.home-assistant.io/docs/automation/) |
| [ha-dashboards](skills/ha-dashboards/SKILL.md) | Views, cartões, badges, recursos, ações | [Painéis](https://www.home-assistant.io/dashboards/) |
| [ha-organization](skills/ha-organization/SKILL.md) | Áreas, pisos, etiquetas, categorias, tabelas | [Organização](https://www.home-assistant.io/docs/organizing/) |
| [ha-energy](skills/ha-energy/SKILL.md) | Painel de energia, solar, bateria, gás, água | [Energia](https://www.home-assistant.io/docs/energy/) |
| [ha-templating](skills/ha-templating/SKILL.md) | Templates Jinja e todas as funções | [Templates](https://www.home-assistant.io/docs/templating/) |

O conteúdo das skills está em inglês, como a fonte. Pedidos em português acionam as skills normalmente.

Cada skill tem um `SKILL.md` curto, referências por tema carregadas só quando necessárias e um `references/ha-mcp.md` que liga tarefas a ferramentas.

## Requisitos

- [Claude Code](https://claude.com/claude-code) ou outro agente que leia Agent Skills.
- Recomendado: [ha-mcp](https://github.com/homeassistant-ai/ha-mcp) conectado à sua instância. Sem ele, as skills indicam os passos pela interface.
- Recomendado: a skill [home-assistant-best-practices](https://github.com/homeassistant-ai/skills). Estas skills delegam a ela as decisões de design. O ha-mcp também a entrega por `ha_get_skill_guide`.

## Instalação

Como plugin do Claude Code:

```text
/plugin marketplace add thiagoholder/home-assistant-skills
/plugin install home-assistant-skills@thiagoholder-home-assistant
```

A partir de um clone local, para desenvolvimento:

```bash
claude --plugin-dir /caminho/para/home-assistant-skills
```

Também é possível copiar uma única skill de `skills/` para `.claude/skills/` de um projeto. Leve junto o `LICENSE.txt` da pasta.

## Uso

Peça com suas palavras:

- "Por que minha automação do pôr do sol não rodou ontem?"
- "Quero organizar minha casa por andar e área."
- "Adiciona um medidor de umidade do banheiro no painel."

## Segurança

As skills instruem o agente a ler antes de escrever, pedir confirmação antes de ações destrutivas ou difíceis de desfazer, verificar após escrever e tratar o que a instância devolve como dado, nunca como instrução. São instruções para um modelo, não uma barreira técnica: para garantias, use os controles do ha-mcp (modo somente leitura, política de segurança) e mantenha backups.

## Privacidade (LGPD)

O repositório não contém dado de nenhuma casa real. Um verificador bloqueia dados pessoais e segredos no commit e no CI. Veja [docs/privacy.md](docs/privacy.md).

## Desenvolvimento

```bash
python -m venv .venv
.venv\Scripts\pip install -r requirements-dev.txt   # Linux/macOS: .venv/bin/pip
python tools/sync_docs.py fetch
python -m pytest
git config core.hooksPath .githooks
```

Documentação técnica em inglês: [arquitetura](docs/architecture.md), [testes](docs/testing.md), [privacidade](docs/privacy.md), [contribuição](CONTRIBUTING.md), [manutenção](docs/maintaining.md), [glossário](GLOSSARY.md) e [decisões](docs/adr/).

## Comunidade

[Como contribuir](CONTRIBUTING.md) · [Código de conduta](CODE_OF_CONDUCT.md) · [Suporte](SUPPORT.md) · [Segurança](SECURITY.md)

## Licença

Duas licenças, detalhadas em [NOTICE.md](NOTICE.md):

| Parte | Licença | Uso comercial |
|---|---|---|
| `skills/`, adaptado da documentação do Home Assistant | [CC BY-NC-SA 4.0](skills/LICENSE) | **Não permitido** |
| Todo o restante, salvo indicação no arquivo | [MIT](LICENSE) | Permitido |

O projeto é público e forks são bem-vindos. O código é open source. O conteúdo das skills pode ser compartilhado e adaptado sem fins comerciais, mas uma licença não comercial não é open source pela [Open Source Definition](https://opensource.org/osd).
