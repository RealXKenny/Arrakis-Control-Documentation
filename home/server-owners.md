# For server owners

Arrakis Control runs next to your Dune: Awakening server. You need the game server with its Console first, then the
dashboard, then the bot. Both apps install from a Pterodactyl egg and update themselves.

## How the pieces fit

```mermaid
flowchart LR
    Members((Members)) -->|Discord| Bot[Arrakis Control Bot]
    Members -->|Browser| Dash[Arrakis Control Dashboard]
    Bot -->|bot API| Dash
    Bot -->|API key| Console[RedBlink Console]
    Dash -->|API key| Console
    Console --> Game[Dune: Awakening server]
    Bot --> PG[(PostgreSQL)]
    Dash --> Redis[(Redis)]
```

| Part | Runs on | Stores data in |
| --- | --- | --- |
| [RedBlink Dune Docker](https://github.com/Red-Blink/dune-awakening-selfhost-docker) | Docker on Linux | Its own databases |
| Arrakis Control Dashboard | Node.js 22 (Pterodactyl egg, Linux or Windows) | Redis |
| Arrakis Control Bot | Node.js 24 (Pterodactyl egg, Linux or Windows) | PostgreSQL |

## Install in this order

{% stepper %}
{% step %}
### The game server and Console

Set up RedBlink Dune Docker and create a scoped Console API key for each app.
[End-to-end setup](https://docs.crimson-skies.org/dashboard/getting-started/end-to-end-redblink-setup)
{% endstep %}

{% step %}
### The dashboard

Import the dashboard egg, set up Discord sign-in, Redis and the Console, and choose your administrators.
[Install on Pterodactyl](https://docs.crimson-skies.org/dashboard/installation/pterodactyl) ·
[Environment variables](https://docs.crimson-skies.org/dashboard/configuration/environment-variables)
{% endstep %}

{% step %}
### The bot

Create the Discord application, import the bot egg and connect it to the Console, PostgreSQL and the dashboard
(`DASHBOARD_URL` plus the dashboard's `BOT_API_TOKEN`).
[Getting started](https://docs.crimson-skies.org/bot/getting-started) · [Pterodactyl egg](https://docs.crimson-skies.org/bot/pterodactyl)
{% endstep %}

{% step %}
### Turn features on

Give each feature its channel or role, then manage the rest from the dashboard's **Admin → Discord bot** page.
[Bot feature reference](https://docs.crimson-skies.org/bot/features) · [Dashboard features](https://docs.crimson-skies.org/dashboard/features)
{% endstep %}
{% endstepper %}

## Keep it running

| Task | Read |
| --- | --- |
| Updates install themselves; pin or pause them | [Bot updates](https://docs.crimson-skies.org/bot/automatic-updates) · [Dashboard updates](https://docs.crimson-skies.org/dashboard/deployment/automatic-updates) |
| Back up and restore | [Bot operations](https://docs.crimson-skies.org/bot/operations) · [Dashboard backups](https://docs.crimson-skies.org/dashboard/administration/backups) |
| Watch health and uptime | [Service status board](https://docs.crimson-skies.org/dashboard/features/service-monitoring) · [Monitoring](https://docs.crimson-skies.org/dashboard/administration/monitoring) |
| Lock it down | [Production hardening](https://docs.crimson-skies.org/dashboard/security/production-hardening) · [Bot security audit](https://docs.crimson-skies.org/bot/security-audit) |
| Fix a problem | [Dashboard troubleshooting](https://docs.crimson-skies.org/dashboard/troubleshooting) |

## Optional features worth turning on

* **Player bank and trades**: off until you set `BANK_ENABLED=true`. Try it on a test server first.
  [Player bank](https://docs.crimson-skies.org/dashboard/features/bank)
* **Ko-fi donations**: set `KOFI_VERIFICATION_TOKEN` and point Ko-fi's webhook at the dashboard; the bot thanks
  supporters in Discord. [Ko-fi donations](https://docs.crimson-skies.org/dashboard/features/kofi-donations)
* **Weekly prizes**: set the prize amounts for the Solaris, dungeon, PvP and playtime races.
  [Weekly races](https://docs.crimson-skies.org/dashboard/features/weekly-races)
* **Game chat bridge**: Discord and game chat in both directions over RabbitMQ.
  [RabbitMQ ↔ Discord](https://docs.crimson-skies.org/bot/rabbitmq-discord)
