# Getting started

This page takes you from nothing to a running bot in your Discord server. For a Pterodactyl panel, follow the [Pterodactyl egg](setup-and-operations/pterodactyl.md) guide for the server itself and use this page for the Discord and Console side.

## What you need

| Need                                                                           | Why                                                                                                                                                      |
| ------------------------------------------------------------------------------ | -------------------------------------------------------------------------------------------------------------------------------------------------------- |
| **Node.js 24** or newer                                                        | The bot is a native ES module built on Sapphire Framework 6. The Pterodactyl egg brings the right image.                                                 |
| A **Discord application** with a bot user                                      | The bot logs in with its token.                                                                                                                          |
| The **Server Members** and **Message Content** intents                         | Member counters, auto-verify, ticket transcripts and the message archive need them. Turn on **Presence** only if you set `DISCORD_PRESENCE_INTENT=true`. |
| A **RedBlink Dune Docker Console** reachable over HTTPS, with a scoped API key | Every game feature reads the server through the Console.                                                                                                 |
| **PostgreSQL**                                                                 | Panels, tickets, reminders, levels, giveaways, the chatbot and most other lasting features store their data there.                                       |
| The **Arrakis Control dashboard** (recommended)                                | Release announcements, `/bank`, `/bounty`, `/leaderboard`, `/market-history`, module switches and the server settings panels read it.                    |

## 1. Create the Discord application

1. Open the [Discord Developer Portal](https://discord.com/developers/applications) and create an application.
2. Under **Bot**, reset and copy the token, and switch on **Server Members Intent** and **Message Content Intent**.
3. Under **OAuth2 → URL Generator**, pick the `bot` and `applications.commands` scopes and the bot's permissions, then open the link to add the bot to your server. **Administrator** is simplest for a bot that serves one community; otherwise give it Manage Roles, Manage Channels, Manage Messages, Manage Threads, Kick, Ban and Moderate Members, and View Audit Log, and keep its role above the roles it hands out.
4. Copy the application id (**General Information**) and your server id (right-click the server with Developer Mode on).

## 2. Fill in the required settings

| Setting                                   | Value                                                                                     |
| ----------------------------------------- | ----------------------------------------------------------------------------------------- |
| `TOKEN`                                   | The bot token.                                                                            |
| `CLIENT_ID`                               | The application id. Lets the bot register its slash commands.                             |
| `GUILD_ID`                                | Your server id. The bot leaves any server not in `ALLOWED_GUILD_IDS` (default: this one). |
| `CONSOLE_URL`                             | The Console's HTTPS address.                                                              |
| `CONSOLE_API_KEY`                         | A scoped Console API key. Grant only the namespaces the features you use need.            |
| `ADAPTER_TOKEN`                           | The Console's `DUNE_DISCORD_ADAPTER_TOKEN`, for player linking.                           |
| `DATABASE_URL`                            | `postgresql://user:password@host:5432/database`.                                          |
| `OWNER_ROLE_ID`                           | The role whose members may use owner commands (server, backups, updates, player actions). |
| `DASHBOARD_URL` and `DASHBOARD_API_TOKEN` | The dashboard's HTTPS address and its `BOT_API_TOKEN`.                                    |

`.env.example` lists every other setting in numbered sections, with a comment on each. On Pterodactyl every one of them is a variable in the server's **Startup** tab.

{% hint style="warning" %}
Never share the bot token, the Console key or the database password. In Pterodactyl, anyone with Startup access can see them, so limit who has it.
{% endhint %}

## 3. Start it

{% tabs %}
{% tab title="Pterodactyl" %}
Import `egg-arrakis-control-bot.json` from the [latest release](https://github.com/RealXKenny/Arrakis-Control-Bot/releases/latest), create a server from it, fill in the Startup variables and start it. The installer verifies the release and builds it; the [updater](setup-and-operations/automatic-updates.md) installs new releases after that. Full steps: [Pterodactyl egg](setup-and-operations/pterodactyl.md).
{% endtab %}

{% tab title="Windows (PowerShell)" %}
```powershell
npm ci
Copy-Item .env.example .env   # then fill in the settings above
npm run build
npm start
```
{% endtab %}

{% tab title="Linux (bash)" %}
```bash
npm ci
cp .env.example .env   # then fill in the settings above
npm run build
npm start
```
{% endtab %}
{% endtabs %}

When the console shows the bot logged in, type `/` in your server: the bot's commands appear under its name.

## 4. Turn features on

Most features switch on when you give them a channel or a role. A few to start with:

| Feature                         | Settings                                                                                  |
| ------------------------------- | ----------------------------------------------------------------------------------------- |
| Player linking panel            | `LINK_PANEL_CHANNEL_ID`                                                                   |
| Support tickets                 | `TICKET_PANEL_CHANNEL_ID`, `TICKET_CATEGORY_ID`, `TICKET_TRANSCRIPT_CHANNEL_ID`           |
| Role panel                      | `ROLE_PANEL_CHANNEL_ID`, then add roles with `/roles add`                                 |
| Coriolis storm panel and alerts | `STORM_CHANNEL_ID`, `STORM_ALERT_ROLE_ID`                                                 |
| Release announcements           | `ANNOUNCEMENT_CHANNEL_ID` (best as a forum channel) and `DASHBOARD_URL`                   |
| Live leaderboards               | `LEADERBOARD_*_CHANNEL_ID`                                                                |
| Game chat bridge                | The RabbitMQ settings, see [RabbitMQ ↔ Discord](setup-and-operations/rabbitmq-discord.md) |

The [feature reference](features/features/) lists the settings of every feature, and once the dashboard is connected its **Admin → Discord bot → Settings** tab changes channels and roles without editing the environment.

## Next steps

* Learn the commands: [command reference](command-reference.md).
* Keep it healthy: [operations runbook](setup-and-operations/operations.md) and [automatic updates](setup-and-operations/automatic-updates.md).
* Share the member guide: the [game guides](https://docs.crimson-skies.org/game-guides) start with how to link a character and sign in to the dashboard.
