---
description: >-
  The Arrakis Control dashboard is a website for a self-hosted Dune: Awakening community: characters, bases, the live
  map, the market, leaderboards, the player bank and staff tools, all read live from the game server.
---

# Dashboard documentation

<figure><img src="assets/screenshots/2.0.44/portal.webp" alt="The dashboard Portal with quick actions, field conditions and the Coriolis storm countdown"><figcaption><p>The Portal, the first page members see after signing in</p></figcaption></figure>

Members sign in with Discord and see their own character, holdings, bases and vehicles, the live map of every region,
the CHOAM market, leaderboards and weekly races, the player bank, bounties and their guild. Staff get moderator,
administrator and owner workspaces, including a page that runs the Discord bot. Everything is read live from the
[RedBlink Dune Docker](https://github.com/Red-Blink/dune-awakening-selfhost-docker) Console; the dashboard keeps its
own data in Redis.

## Start here

<table data-view="cards"><thead><tr><th></th><th></th><th data-hidden data-card-target data-type="content-ref"></th></tr></thead><tbody>
<tr><td><strong>Introduction</strong></td><td>What the dashboard is, what it needs and what it does not do.</td><td><a href="getting-started/introduction.md">introduction.md</a></td></tr>
<tr><td><strong>Install on Pterodactyl</strong></td><td>Import the egg, fill in the settings and start it. Updates install themselves.</td><td><a href="installation/pterodactyl.md">pterodactyl.md</a></td></tr>
<tr><td><strong>End-to-end setup</strong></td><td>From an empty Linux host to the game server, the Console and a working dashboard.</td><td><a href="getting-started/end-to-end-redblink-setup.md">end-to-end-redblink-setup.md</a></td></tr>
<tr><td><strong>Every setting</strong></td><td>All environment variables, with defaults and what each one changes.</td><td><a href="configuration/environment-variables.md">environment-variables.md</a></td></tr>
<tr><td><strong>All features</strong></td><td>Every page of the dashboard, grouped by what you want to do.</td><td><a href="features/README.md">README.md</a></td></tr>
<tr><td><strong>Staff tools</strong></td><td>Moderator, administrator and owner workspaces, the Discord bot page and the database viewer.</td><td><a href="administration/staff.md">staff.md</a></td></tr>
</tbody></table>

## Newest features

* [**Discord bot page**](features/bot-control.md): pause bot modules, refresh panels, post announcements and change the
  bot's channels from **Admin**.
* [**Owner database viewer**](administration/database-viewer.md): owners browse the dashboard's Redis and the bot's
  PostgreSQL, read-only.
* [**Ko-fi donations**](features/kofi-donations.md): the **Support me** button and Ko-fi thank-you posts in Discord.
* [**Terms of Service and Privacy Policy**](features/legal-pages.md) at `/terms` and `/privacy-policy`.
* [**Player bank, trades and guild bank**](features/bank.md) and the [**bounty board**](features/bounties.md).
* [**Weekly PvP and playtime races**](features/weekly-races.md) and the [**guild wars scoreboard**](features/guild-wars.md).

The full list is in the [release notes](changelog/dashboard.md).

## Find your way

| I want to… | Read |
| --- | --- |
| Understand what the dashboard needs | [Requirements](getting-started/requirements.md) |
| Install it | [Pterodactyl](installation/pterodactyl.md) · [Linux or Windows](installation/production.md) · [Reverse proxy](installation/reverse-proxy.md) |
| Connect Discord, Redis and the Console | [Configuration](configuration/README.md) · [Integrations](integrations/README.md) |
| Give staff access | [Staff backends](administration/staff.md) · [Staff roles](administration/staff-roles.md) |
| Keep it running | [Administration](administration/README.md) · [Deployment](deployment/README.md) · [Security](security/README.md) |
| Fix a problem | [Troubleshooting](troubleshooting/README.md) · [FAQ](reference/faq.md) |
| Call the HTTP API | [API reference](api/README.md) |
| Work on the code | [Development](development/README.md) |

## Source and support

The dashboard is open source at
[RealXKenny/Arrakis-Control-Dashboard](https://github.com/RealXKenny/Arrakis-Control-Dashboard). Report security issues
privately as its [security policy](https://github.com/RealXKenny/Arrakis-Control-Dashboard/blob/main/SECURITY.md)
explains. Its companion is the [Discord bot](https://docs.crimson-skies.org/bot).

{% hint style="info" %}
Linux commands use `bash` and Windows commands use PowerShell; each block is labelled. `<ANGLE_BRACKETS>` mark values
you replace. Never commit real secrets.
{% endhint %}
