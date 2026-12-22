# Owner and staff controls

## Module switches from the dashboard

Administrators pause or resume modules on the dashboard's **Discord bot** page (`/admin/bot`). Every shard asks the
dashboard (`POST /api/v1/bot/control`, `DASHBOARD_URL` + `DASHBOARD_API_TOKEN`) every 15 seconds, sending which modules
are set up and running, and gets back the paused ones. The dashboard never calls the bot, and the bot still opens no
port. The last switches are kept in PostgreSQL (`bot_module_switches`, one row), so a restart while the dashboard is down
runs on them; a failed check changes nothing.

| Module             | What pausing stops                                         |
| ------------------ | ---------------------------------------------------------- |
| `chatbot`          | Answers to pings and automatic replies                     |
| `ticket-assistant` | The ticket helper's answers in tickets                     |
| `leveling`         | XP and level roles for chat messages                       |
| `suggestions`      | Suggestion post summaries and tagging                      |
| `music-requests`   | Songs typed into the music request channel                 |
| `honeypot`         | Softbans in the trap channel (spam bots get through)       |

A module turned off in the environment stays off; resuming it on the dashboard does not start it. Settings, data and
slash commands are not affected.

### Panels, announcements and restart

The same page queues jobs for the bot. Only the first shard asks for them (once the bot is ready), runs each one once and
reports how it went on its next check, which it sends straight away. Nothing is retried, so an announcement is never
posted twice; a job the bot took but never answered shows "No answer" on the page.

An announcement's link buttons (dashboard 2.0.43) arrive as `params.buttons`, a JSON array of `{ label, url }`. The bot
posts only `https://` links with labels of up to 80 characters, five at most, and the labels come out of the text's
3,500 characters; a job whose buttons it cannot read fails instead of posting without them.

Announcements also carry a **Translate · Übersetzen · Traduire** button after the link buttons (in a row of its own when
five links fill the first). A member who presses it gets a private copy of the announcement's title and text in their
Discord language, written by the chatbot's AI model (`CHATBOT_AI`); each translation is kept in memory per text and
language, so the model works once per language, not once per press. Members whose Discord language is English are told
how to change it, and with the model off or busy they get a Google Translate link instead. Staff can untick the button on
the dashboard, which sends `params.translate` = `off`; jobs without that param (older dashboards) get the button. Its
label comes out of the text's 3,500 characters like the link buttons.

| Job                 | What the bot does                                                                                                |
| ------------------- | ---------------------------------------------------------------------------------------------------------------- |
| Refresh panel       | Updates (or posts again) one of the panels it keeps, like the control center's refresh menu                      |
| Refresh every panel | The same for every panel, one after another                                                                      |
| Announcement        | Posts a Components V2 card (with any link buttons) in a text or announcement channel; pings only the role picked |
| Restart (owner)     | Reports the job, then restarts every shard like the control center's Restart Bot button                          |

### Channels and roles

The page also changes the bot's `*_CHANNEL_ID`, `*_CATEGORY_ID` and `*_ROLE_ID` settings with pickers. The first shard
sends the server's channels and roles (names and ids, and which roles carry moderation or admin permissions), the panels
it keeps and the settings with their current values to `POST /api/v1/bot/guild` a minute after it starts and every five
minutes. A change is saved in PostgreSQL (`bot_setting_overrides`, one row) on the next check and applied when the bot
next starts: each shard lays the saved values over the environment before it checks it. The environment stays the
default, and **Default** on the page removes a pick. Only keys in `modules/system/botSettingsCatalog.ts` with a Discord id
are ever applied. Staff tier roles, the staff application reviewer and accepted roles, `BOT_CONTROL_CHANNEL_ID`,
`AUDIT_CHANNEL_ID` and the moderation, bot, AutoMod and system log channels stay environment-only, and the dashboard refuses a role setting that points at a role with moderation
or admin permissions. If the database cannot be read at start, the bot runs on the environment values and logs a warning.

## Bot metrics for monitoring

With `DASHBOARD_URL` and `DASHBOARD_API_TOKEN` set, the bot checks in with the dashboard once a minute for its Service status page. From 2.1.1 the check-in also carries how many slash and context menu commands ran and how many command, autocomplete or button errors happened since the bot started (totals only, no command names, members or servers; an expired interaction is not counted as an error).

- **Service status page:** the dashboard's **Discord bot, last 24 hours** card shows commands and errors per hour, the average gateway ping and the peak memory per hour.
- **Prometheus:** the bot never opens a port of its own. Scrape the dashboard's `/api/metrics` with its `METRICS_TOKEN`; it adds `arrakis_bot_up`, `arrakis_bot_gateway_ping_seconds`, `arrakis_bot_resident_memory_bytes`, `arrakis_bot_event_loop_delay_p99_seconds`, `arrakis_bot_commands_total` and `arrakis_bot_command_errors_total` from the last check-in.
- **Reply times (#146):** the check-in also carries how long commands took over the last hour, measured by the bot from when a command starts running (its checks passed) until it finishes, including every dashboard or game server call it waits for. It sends the overall count, median, 95th percentile and how many finished within one second, plus the same for the 15 most used commands by full name (`bank balance`, `Report message`). Command names and numbers only: never members, servers, options or messages. The dashboard's **Discord bot** page shows them in a **Reply times** card against the goal of 95% within one second. Discord's own delivery time is not included.
- **Command usage (#142):** with `DATABASE_URL` set, the bot also counts how often each command is used, per day and by full name (`bank balance`, `Report message`), in the `bot_command_usage` table. Every shard adds its counts once a minute, so a restart loses at most the last minute; the primary shard removes days older than 40 once a day. The five-minute staff numbers feed (`POST /api/v1/bot/stats`) carries the last 30 days: every used command with its count, and the commands nobody used (from `data/commands.json`). The dashboard's **Discord bot** page lists them in a **Command usage** card. Counts only: never who ran a command, where, or with what options. A dashboard older than this ignores the new section.
- **Older dashboard:** a dashboard before 2.1.1 refuses the new fields; the bot logs it once, drops the reply times first and then the totals, and keeps checking in without them until it restarts. Update the dashboard first, then the bot.

## Owner server controls

Members with the configured `OWNER_ROLE_ID` can run `/server start`, `/server stop`, `/server restart`, `/server fix-network`, `/server cleanup-images`, `/server cleanup-build-cache`, `/server services`, and `/server restart-service service:<name>`. Each owner-only subcommand calls the matching Dune Console endpoint and responds ephemerally. `/server services` lists current service status and provides the names accepted by `/server restart-service`. Storage cleanup requests include the Console's exact required confirmation phrase. The Console API key must have permission to execute server operations.

Set `BOT_CONTROL_CHANNEL_ID` to a private staff channel to publish the persistent **Arrakis Control Center**. The Discord server owner and members with `OWNER_ROLE_ID` can use it; authorization is rechecked for every button press, so keep the channel hidden from regular members anyway.

The panel shows live stats: bot version, uptime, gateway ping, shard count, members, process memory, event-loop delay, database state and open upstream circuits, plus the game server's state, population, CPU, memory and disk and the result of the staff health checks. Shard 0 re-reads them every 5 minutes and edits only the panel's buttons and text (the banner is not uploaded again); **Refresh Stats** updates them at once. A Console that does not answer within 8 seconds shows as "did not answer" instead of holding up the panel.

Bot buttons: **System Status** (enabled features), **Diagnostics** (versions, uptime, memory, event loop, database pools, loaded pieces, Discord rate limits, open circuits), **Community Stats** (tickets, staff applications, suggestions, giveaways, leveling, archived messages, voice rooms, reminders and honeypot counts, needs `DATABASE_URL`), **Refresh All Panels**, **Reload Modules**, **Resync Services** (game chat, voice, leveling and music controls), **Duplicate Threads** and **Restart Bot**.

**Duplicate Threads** looks through every public thread the bot made (open and archived, in every channel it can read) for threads with the same name in the same channel, such as a patch notes thread or guide post that was posted twice. In each group the oldest thread stays, or, when a feature saved one as its own (patch notes, guide posts, release announcements, which needs `DATABASE_URL`), every saved one stays. The first press only lists the copies privately and changes nothing. Copies where only the bot wrote and nobody reacted get a **Remove N duplicates** button; pressing it looks again, re-checks each copy just before deleting it, deletes at most 100 per press, and in a text channel also deletes the bot's message the copy hung from. Copies members wrote in or reacted to are only listed, for staff to merge or delete by hand. The bot needs Manage Threads (and Manage Messages in text channels) to delete. About 10 minutes after each start the bot also runs this check by itself and, only when it finds copies, posts one summary in the bot control channel (`BOT_CONTROL_CHANNEL_ID`) with a **Review duplicates** button that opens the same private list; nothing is deleted until staff press **Remove N duplicates**. Without a control channel, or on shards other than 0, the automatic check is skipped. The **Refresh one panel** menu re-renders a single persistent panel. A panel refresh covers every configured guild voice panel plus both the music control and now-playing messages.

Game server buttons (only when the Console is configured): **Server Status** (state, region, population, load, maps that are not ready, newest backup and health issues), **Services**, **Health Check** (the same checks as the staff health alerts with the `HEALTH_ALERT_*` limits, shown at once without their waiting periods; works without `HEALTH_ALERT_CHANNEL_ID`), **Backups** (how many and the newest), **Create Backup**, **Start Server**, **Restart Server** and **Stop Server**. Restart Bot and the three server power buttons ask for a second confirmation, and server writes are never retried. Every answer is private and every operation except Refresh Stats is recorded in the configured activity log. The Console API key needs the same permissions as the matching `/server` and `/backup` commands.

`/server restart` and `/server restart-service` accept an optional `immediate` flag. Normal requests respect the Console Restart Queue and report queued `202` responses; `immediate:true` sends `restartQueue=immediate` to bypass its countdown. Concurrency-conflict `409` responses are shown in the ephemeral error panel.

## Owner update controls

Owners can use `/update game check`, `/update game apply`, `/update runtime fix-steamcmd`, `/update stack check`, `/update stack apply`, `/update game auto-status`, `/update game configure-auto`, and `/update runtime repair`. `/update game check` accepts the optional `fresh` flag. `/update game configure-auto` requires all documented automatic-update fields and forwards its `confirmation` value to the Console. All update responses are ephemeral.

## Backup controls

`/backup list` remains the read-only overview for the backup list and automatic-backup status. Owners can use `/backup create`, `/backup restore`, `/backup download`, `/backup delete`, `/backup delete-all`, `/backup import`, and `/backup configure-auto` for the remaining Console backup operations. Restore and deletion commands require an explicit `confirm:true`; responses are ephemeral.

`/backup restore-system backup:<archive>` restores an encrypted system backup (database, `.env`, `runtime/generated` and `runtime/secrets`) with the Console's preview-then-apply flow. It is Owner only, checked again on every button and form. The command opens a private form for the archive's passphrase and runs a preview, which changes nothing and shows the Console's report. **Apply restore** then asks you to type the archive name before the Console applies it; **Cancel** discards the preview. Only the member who ran the preview can apply it, and only for 14 minutes (the Console forgets a preview after 15). If the archive's Battlegroup identity differs from this server's, or both have an admin audit log, choose with the optional `identity` and `audit-log` options (adopt the backup's or keep this server's). The passphrase is kept in the bot's memory only while the preview is open; it is never logged, stored or shown, and the bot restarting ends every open preview. A failed apply can be retried from the same preview; a 409 from the Console (preview expired or archive changed) needs a fresh preview. After a restore the game services stay stopped: start them with `/server start`. The Console restarts itself to read the restored `.env`; if the restore changed the Console API key, give the bot the new `CONSOLE_API_KEY`. The bot's Console API key needs the `backups:restore-system` permission. Previews, applies, failures and cancels are written to the audit log channel without the passphrase.

External imports require both the backup archive and its metadata as Discord attachments and are limited to 25 MB combined. Downloads are returned as ephemeral Discord attachments and are limited to 10 MB; larger archives must be retrieved directly through the Console.

## Owner player administration

Owners have 38 player administration subcommands covering every item/XP/skill, kick/ban/teleport, cleanup, progression, equipment, inventory-editing, and kick-all route. Examples include `/player items give-item`, `/player items add-xp`, `/player actions kick`, `/player actions ban`, `/player actions teleport`, `/player progression add-currency`, and `/player equipment repair-gear`. Player-scoped operations require the numeric Console `player-id`; disruptive operations also require `confirm:true`.

Options ending in `-json` accept the documented structured value as JSON: `items-json` and `augments-json` require arrays, while `values-json` requires an object. Routes with a fixed Console confirmation phrase supply it automatically; routes whose confirmation phrase is operation-specific expose a required `confirmation` option. All responses are ephemeral.

