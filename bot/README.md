---
description: >-
  The Arrakis Control Discord bot links members to their Dune: Awakening
  characters and runs a community's Discord: tickets, moderation, alerts,
  leaderboards, game chat, music and server control.
---

# Bot documentation

<figure><img src=".gitbook/assets/panel-bot-info.png" alt="Arrakis Control bot banner"><figcaption></figcaption></figure>

Arrakis Control Bot is the Discord side of Arrakis Control. It serves one Dune: Awakening community: it links members to their in-game characters through the Console, keeps the community's panels up to date, warns about storms, spice and reboots, posts live leaderboards, bridges game chat, plays music and gives owners full server, backup, update and player control from Discord. It is the companion of the [dashboard](https://docs.crimson-skies.org/dashboard) and the service that posts both projects' release notes.

## Start here

<table data-view="cards"><thead><tr><th></th><th></th><th data-hidden data-card-target data-type="content-ref"></th></tr></thead><tbody><tr><td><strong>Getting started</strong></td><td>What you need, the Discord application, first start and the settings that matter most.</td><td><a href="getting-started.md">getting-started.md</a></td></tr><tr><td><strong>Install on Pterodactyl</strong></td><td>Import the egg, enter the credentials and let the updater keep it current.</td><td><a href="setup-and-operations/pterodactyl.md">pterodactyl.md</a></td></tr><tr><td><strong>Command reference</strong></td><td>Every slash command, its options and who can use it.</td><td><a href="command-reference.md">command-reference.md</a></td></tr><tr><td><strong>Feature reference</strong></td><td>How each feature works and the settings that turn it on.</td><td><a href="features/features/">features</a></td></tr></tbody></table>

## Newest features

* [**Player bank**](features/features/economy.md#player-bank) and [**bounty board**](features/features/economy.md#bounty-board) in Discord with `/bank` and `/bounty`.
* [**Module switches from the dashboard**](features/features/owner-controls.md#module-switches-from-the-dashboard): pause the chatbot, ticket helper, XP, suggestions, music requests or the honeypot from the dashboard's **Discord bot** page, and refresh panels, post announcements and change channels there.
* [**Owner database viewer**](features/database-viewer.md): owners browse the bot's PostgreSQL from the dashboard.
* [**Ko-fi thank-you posts**](features/features/panels.md#ko-fi-thank-you-posts) and a [**donation panel**](features/features/panels.md#donation-panel).
* [**Sticky notes**](features/features/members.md#sticky-notes) with `/sticky`, a role panel that builds itself with [`/roles`](features/features/members.md#self-assignable-roles) and [**automatic member verification**](features/features/members.md#automatic-member-verification).
* [**Spice, reboot and server health alerts**](features/features/game-world.md#deep-desert-spice-alerts), a [**live player list**](features/features/game-world.md#live-player-list) and [**stat counter channels**](features/features/game-world.md#stat-counter-channels).
* [**Player reports**](features/features/support-and-moderation.md#player-reports) from the ticket panel or a member's **Apps** menu, and `/moderation ban` now bans the linked game character too.

Every change is in the [release notes](https://docs.crimson-skies.org/dashboard/changelog/bot).

## Set up and run

| I want to…                                      | Read                                                                                                                       |
| ----------------------------------------------- | -------------------------------------------------------------------------------------------------------------------------- |
| Install the bot                                 | [Getting started](getting-started.md) · [Pterodactyl egg](setup-and-operations/pterodactyl.md)                             |
| Keep it updated safely                          | [Automatic updates](setup-and-operations/automatic-updates.md)                                                             |
| Run, monitor, back up and roll back             | [Operations runbook](setup-and-operations/operations.md)                                                                   |
| Bridge Discord and game chat                    | [RabbitMQ ↔ Discord](setup-and-operations/rabbitmq-discord.md)                                                             |
| Set up music, voice rooms or staff applications | [Music](features/music.md) · [Voice rooms](features/voice-rooms.md) · [Staff applications](features/staff-applications.md) |
| Map staff roles to the dashboard                | [Staff roles](features/staff-roles.md)                                                                                     |
| Set up the honeypot, poker or Convoy graphs     | [Honeypot](features/honeypot.md) · [Poker](features/poker.md) · [Convoy](setup-and-operations/convoy.md)                   |
| Manage the suggestions forum or the chatbot     | [Suggestion assistant](features/suggestions.md) · [Chatbot](features/chatbot.md)                                           |
| Publish Terms of Service and a Privacy Policy   | [Terms and privacy](features/legal.md)                                                                                     |

## Source and support

The bot is open source at [RealXKenny/Arrakis-Control-Bot](https://github.com/RealXKenny/Arrakis-Control-Bot). Ask for help on [Discord](https://discord.gg/crimsonskies) or open an [issue](https://github.com/RealXKenny/Arrakis-Control-Bot/issues).
