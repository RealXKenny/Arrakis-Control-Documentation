# For staff

Staff tools live in two places: slash commands in Discord and the staff workspaces on the dashboard. Access follows
your Discord roles, and both check it again every time you act.

## Staff tiers

The dashboard has three tiers, each including the ones below it. The bot's six staff roles map onto them.

| Tier | Dashboard | In Discord |
| --- | --- | --- |
| **Owner** | `/owner`: security score, staff grants, security switches and the database viewer | Owner commands (`OWNER_ROLE_ID`): `/server`, `/backup`, `/update`, `/player`, `/bot` |
| **Administrator** | `/admin`: server overview, site announcements, the audit log and the Discord bot page | `/moderation` and the staff buttons on tickets and reports |
| **Moderator** | `/mod`: cases, member search by Discord or character name, notes and timeouts | `/moderation` and the staff buttons on tickets and reports |

Read [Staff backends](https://docs.crimson-skies.org/dashboard/administration/staff) and [Staff roles](https://docs.crimson-skies.org/dashboard/administration/staff-roles)
to set them up.

## Tools

| Tool | What it does | Read |
| --- | --- | --- |
| **Discord bot page** | Pause or resume bot modules, refresh panels, post announcements, change the bot's channels and roles, restart the bot. | [Discord bot page](https://docs.crimson-skies.org/dashboard/features/bot-control) |
| **Owner database viewer** | Browse the dashboard's Redis and the bot's PostgreSQL tables, read-only. | [Database viewer](https://docs.crimson-skies.org/dashboard/administration/database-viewer) |
| **Player reports** | Members report players from Discord; staff see the combat log and act on the report. | [Tickets, reports and moderation](https://docs.crimson-skies.org/bot/features/support-and-moderation) |
| **Moderation** | `/moderation` ban, kick, timeout and purge. A ban also bans the member's linked game character. | [Command reference](https://docs.crimson-skies.org/bot/command-reference#moderation) |
| **Moderator cases** | Cases, notes and evidence on the dashboard. | [Moderator case workspace](https://docs.crimson-skies.org/dashboard/features/moderator-cases) |
| **Player administration** | Items, XP, skills, currency, kicks, bans and teleports through the Console. | [Owner and staff controls](https://docs.crimson-skies.org/bot/features/owner-controls) |
| **Server, backups and updates** | Start, stop and restart the game server, back up and restore, apply game updates. | [Owner and staff controls](https://docs.crimson-skies.org/bot/features/owner-controls) |
| **Honeypot** | A trap channel that removes spam bots and hacked accounts. | [Honeypot](https://docs.crimson-skies.org/bot/honeypot) |
| **Audit logs** | Who did what on the dashboard, and when. | [Audit logs](https://docs.crimson-skies.org/dashboard/features/audit-logs) |

{% hint style="info" %}
Changes that affect someone's access or the site ask for a step-up: your authenticator code, or a fresh sign-in
within the last 15 minutes.
{% endhint %}
