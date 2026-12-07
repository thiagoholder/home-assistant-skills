# Configuring Home Assistant with its own AI tools

Home Assistant ships a **Home Assistant** set of AI tools, usable only by administrators. Two ways reach it:

| Way | Where the user asks | Connection |
|---|---|---|
| Assist with AI | Assist dialog in Home Assistant or the Companion app | A conversation agent from an AI integration (for example OpenAI) on an assistant set to use the set. Admin sign-in required, so not on a voice satellite. Always gets the whole set; cannot be limited to reading |
| AI app | Claude, ChatGPT, Claude Code, Codex, OpenCode and similar | The Model Context Protocol integration. A cloud-hosted app needs the instance reachable from the internet (Home Assistant Link or other remote access) |

These are separate from ha-mcp, a community server with its own tool set.

## What it can do

- Create, rename and delete areas, floors and labels; rename devices and entities, move them between areas, disable them.
- Read automations and scripts to explain them. It cannot create or edit them.
- Read and change Energy dashboard settings, and find matching statistics.
- List repair issues and apply fixes Home Assistant offers; fixes that need a browser sign-in stay with the user.
- Add integrations and helpers, change integration options, set up discovered devices.
- Change home name, location, time zone and unit system.
- Explain, suggest and fix templates and actions; test them in **Settings** > **Tools** > **Template** before use.

## Setting up an AI app

1. **Settings** > **System** > **AI**; on the **Model Context Protocol** card select **Enable** if shown.
2. Next to **Main URL**, **Configure**: check the app gets the **Home Assistant** set (**Expose all AI tools** on, or **Home Assistant** under **AI tools**). Optionally turn on **Read-only**: the app can read but not change anything or perform actions.
3. **Copy URL** next to **Main URL**, add it to the app, sign in as an administrator. Use the main URL: individual URLs ignore the options, including **Read-only**.

## Risks

- **Privacy:** the agent sends what it reads to its AI provider: home location, room and device names, who is home, automation timing, logs and energy use. Credential-like values in logs are masked, not every secret. A local model (for example Ollama) keeps it on the network.
- **Unintended changes:** the tools act without asking and can control every entity, not only those exposed to voice assistants. Deleting an area, floor or label, or changing an entity ID, does not update automations and scripts that use them.

Before changes: offer a backup, check **Related** on the entity first, use a separate assistant for configuration and keep the everyday one on **Device control** only, or use an AI app with **Read-only** to try it. After each change, check the result; **Show details** under an Assist answer lists the tools used, and **Settings** > **Tools** > **Action history** lists actions performed.

## Sources

Adapted from the Home Assistant documentation (CC BY-NC-SA 4.0), summarised and reworded.

- https://www.home-assistant.io/common-tasks/general/configuring-with-ai/
