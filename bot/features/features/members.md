# Members, roles and languages

## Languages

The bot answers each member in their own Discord language: English, German or French. Replies, buttons, menus, forms and autocomplete suggestions follow the language set in the member's Discord settings (User Settings → Language). Members using another language get the server's community language when that is German or French, and English otherwise. Slash command and option descriptions also show in German and French in Discord's command picker; command and option names stay English so `/help`, the guides and the chatbot keep matching them.

Posts the bot makes on its own (persistent panels such as rules, FAQ, roles, tickets, music and voice, storm alerts, and welcome and leave messages) are posted once in English with a **Translate · Übersetzen · Traduire** button. Pressing it shows that member a private copy of the post in their Discord language; text without a translation stays English. The bot control panel has no button, and a post that is already at Discord's component or text limit is left without one. Release posts, direct messages, picture cards other than the ones below (resource graphs, level-up and achievement cards) and the chatbot's own answers stay English. Set `BOT_TRANSLATIONS=false` to keep every reply in English.

### Images in your language

The pictures the bot draws use the same translations (#63). The `/level` rank card and leaderboard are drawn in the
language of the member who ran the command, the same language as the reply. Spice alert maps are public posts, so
their footer is drawn in the server's community language (Server Settings → Community → Server primary language),
and members use the post's Translate button for the text. Sector names, numbers and role names stay as they are;
numbers use the language's digit grouping (1.234 in German).

The bot carries its own fonts in `data/fonts/` (Noto Sans, SIL Open Font License), so translated headings and member
names in Japanese, Korean, Chinese, Cyrillic or accented Latin draw correctly even on hosts with no fonts of their own.
The Japanese, Korean and Chinese fonts are cut down to the translations plus each language's common characters (about
3,000 to 6,000 per language), which keeps them near 10 MB together; a rare character in a name falls back to the
host's own fonts. Every other image (banners, the player chart, server usage, level-up and achievement cards) uses
the bundled fonts too, but its text is still English.

### Pick your language (/language)

`/language language:<Automatic (follow Discord)|English|Deutsch|…>` sets the language Arrakis Control answers you in (#115), whatever your Discord is set to; without an option it shows your current choice. The choice is shared with the dashboard: it is stored as your dashboard account language (keyed by your Discord id, so you need not have signed in there), a signed-in dashboard page shows in it, and changing the **Language** menu at the bottom of any dashboard page changes what the bot answers in. **Automatic** removes it, so the bot follows your Discord language again and the dashboard your browser. The answer is private and already in the new language.

A picked language comes before your Discord language for replies, buttons and forms, for Translate, and for DMs. The bot reads every member's choice from the dashboard when it starts and every five minutes after (`GET /api/v1/bot/languages`), so a change on the dashboard reaches Discord within five minutes; a change with `/language` applies at once on the shard that answered and within five minutes on the others. If the dashboard cannot be reached the last list is kept. Members can change it ten times a minute. It needs `DASHBOARD_URL`, `DASHBOARD_API_TOKEN` and dashboard 2.1.1 (`POST /api/v1/bot/language`); `BOT_TRANSLATIONS=false` still keeps everything in English.

### Translate any message

Every message has a **Translate** entry in Discord's Apps menu (right-click or long-press the message → **Apps** → **Translate**; the entry shows as Übersetzen, Traduire and so on in the member's Discord language). It shows that member a private copy of the message in their Discord language, and nobody else sees it. Posts the bot wrote come from the translation catalog straight away. Other members' messages are translated by the chatbot's AI model (`CHATBOT_AI`), which can take a few seconds and may get some wording off; the same message in the same language is kept in memory, so the next member gets it at once. When the AI model is off, busy or still starting, the member gets a short note and an **Open in Google Translate** link instead (left out when the message is too long for a link). The bot never pings anyone in a translation. It works on messages, embeds and panels, but not on pictures or attachments.

Translations live in `src/shared/i18n/phrases/botPhraseRows.ts`, one row per English text with its German and French. Text that has no row is shown in English, so a missing row never breaks a reply.

## Community leveling

Community leveling is enabled automatically when `DATABASE_URL` is configured; set `LEVELING_ENABLED=false` to turn it off. Meaningful guild messages earn a variable 8–25 base XP based on their length, vocabulary, attachments, and reply context. An atomic short anti-spam window and recent-message fingerprint check prevent rapid or repeated farming without imposing a one-minute reward lock. Members also earn 15 XP per minute in a non-AFK voice channel when at least two eligible human members are participating; bots and members who are muted, deafened (by themselves or the server) or suppressed earn nothing and do not count as company (#125). Listeners who are server-muted in the Music Lounge therefore earn no voice XP there. Message and voice protections are stored independently in PostgreSQL.

`/achievements` also shows a board of secret achievements (#127). They stay `???` until you find one, with how many members have found each; they are announced like other achievements and pay no reward.

`/level card color` changes the color of your own rank card (#126): Arrakis blue (the default), Spice orange, Sietch sand, Oasis teal or Harkonnen red. Everyone who views your card sees that color.

Level thresholds use a demanding `250 × level²` cumulative XP curve, so every promotion requires more activity than the last. The highest earned tier role is assigned automatically at milestone levels 1, 10, 20, 30, 40, 50, 60, and 70: **Arrakis Wanderer**, **Sietch Dweller**, **Desert Survivor**, **Sand Warrior**, **Spice Hunter**, **Fremen Initiate**, **Desert Master**, and **Chosen of Arrakis**. Create those roles in Discord, place their IDs in the eight `LEVEL_ROLE_*_ID` entries in `.env`, then restart the bot. An administrator with Manage Server can run `/level roles status` to inspect configuration, existence, and hierarchy. Keep all level roles below the bot's highest role and grant the bot Manage Roles.

Server boosters always earn 2× message and voice XP. Manage Server administrators can schedule a persistent server-wide 2× window with `/level event schedule duration-minutes:<15–10080> [starts-at:<ISO date/time>]`, inspect it with `/level event status`, and cancel it with `/level event stop`. Booster and event bonuses stack multiplicatively for 4× XP. The optional start time may be up to 30 days ahead; omitting it starts the event immediately.

Set `LEVEL_ANNOUNCEMENT_CHANNEL_ID` to the one server channel that should receive every progression celebration. Level-ups use a modern gradient banner and a plain “Level up” message whether the final XP came from chat or voice. Achievements use their own custom artwork: copper spice trails for **King of Spam** at 100/500/2,000 rewarded messages, moonlit cyan resonance for **Voice of the Sietch** at 60/300/1,200 rewarded voice minutes, and a violet celestial path for **Path of the Kwisatz** at levels 5/25/50. Each track awards Bronze, Silver, and Gold once; unlocks are stored atomically so restarts and multiple shards cannot announce the same achievement twice. With `DASHBOARD_URL` and `DASHBOARD_API_TOKEN` set, each unlock is also reported to the dashboard (dashboard 2.0.36 or later, `POST /api/v1/bot/achievements`), which pays the achievement's Solaris reward into the member's player bank once (Bronze, Silver and Gold are the dashboard's reward tiers 1 to 3, `ACHIEVEMENT_TIER_REWARDS`); the announcement then says it was paid, or that it waits on the dashboard's Achievements page while the bank is closed. Amounts are set on the dashboard only.

Use `/level rank` to view the avatar-backed profile card with a member's tier, server rank, message/voice activity, current multiplier, progress, and XP. `/level leaderboard` uses its own night-desert artwork to render the server's top ten as a separate themed image with member avatars, tiers, levels, and XP. `/achievements` shows recorded Bronze, Silver, and Gold unlocks and progress for yourself or another member. Leveling uses the existing Message Content and Voice States intents and creates or upgrades its tables automatically; no manual SQL is required.

## Self-assignable roles

Set `ROLE_PANEL_CHANNEL_ID` to publish the self-assignable role panel. The panel builds itself from the roles it is given and is edited in place whenever that list changes:

- **Built-in roles.** The `ROLE_*_ID` values from `.env.example` fill the Playstyle, Factions and Notifications groups, as before. They are all optional.
- **Roles staff add.** `/roles add role:<role> group:<name>` puts any role on the panel (needs `DATABASE_URL`). `group` picks an existing group or starts a new one, and the optional `emoji` and `description` show beside the role in its menu. Running it again for the same role changes its group, emoji or description, which also works for built-in roles. With `min-level`, only members at that community level or higher can pick the role; a member who already has it keeps it. `/roles remove` takes a role off the panel (a built-in role stays off until it is added again; members keep the role until they change their choice), `/roles list` shows every group with its roles and any role that can't be shown and why, and `/roles refresh` rebuilds the post now. All four are private, need Manage Roles (checked again when the command runs) and are hidden from members without it by default.

The panel has one menu per group. A member's choice in a group replaces their roles from that group only, and each menu has a "No … roles" option that clears the group. **My roles** privately lists the member's panel roles by group and **Clear all roles** removes every panel role. The allowed roles are read again on every click, so an old menu can never grant a role that was taken off.

The menus show each role's current Discord name, so renaming a role in Server Settings updates the panel a few seconds later; deleting a role or moving the bot's own role does too. A role is left off the panel (and named under "Not shown" in `/roles list`) when it no longer exists, belongs to an integration or bot, is a configured staff role, has moderation or management permissions (such as Administrator, Manage Roles, Kick or Ban Members), or sits above the bot's highest role. `/roles add` refuses those roles, and roles above the highest role of the person adding them unless they own the server. The panel holds up to 8 groups, 24 roles per group and 70 roles in total; role descriptions are left out of the menus when the post would pass Discord's text limit.

The bot must have Manage Roles and a role above the roles it assigns. Panel roles added with `/roles` are stored in the `bot_self_roles` table, which the bot creates on its own.

## Guild roles

With `GUILD_ROLES=on`, members whose linked character is in an in-game guild get a Discord role named after that guild, and lose it when they leave the guild, unlink or switch to another guild. The bot creates a role the first time a guild with at least `GUILD_ROLES_MIN_MEMBERS` (default 3) members on its roster has a linked member in Discord, renames it when the guild is renamed, and deletes it when the guild shrinks below the minimum, disbands or has nobody left in Discord. New roles have no permissions and are not mentionable.

### How the guild roles look

The guild roles follow the server's role style:

- **Names:** `🛡️・Sand Walkers`, the guild's name after `GUILD_ROLES_EMOJI` (default 🛡️) and the `・` separator the server's other roles use. `GUILD_ROLES_EMOJI=none` names them after the guild alone. Roles made before this are renamed on the next updates.
- **Colours:** each guild gets its own two-colour gradient, picked from its name, so the same guild keeps the same colours across restarts and a renamed guild gets new ones. Discord shows gradients only on servers with Boost Level 2 or higher; elsewhere the role gets the first colour as a solid colour. A colour staff pick by hand is kept until the guild is renamed.
- **Icons:** on servers with role icons, each guild role gets a medallion in its colour with the guild's initials. A role that already has an icon keeps it.
- **Divider and order:** the bot makes one divider role, `───・🛡️ GUILDS・───` (`GUILD_ROLES_DIVIDER`), like the server's `───・🚩 FACTIONS・───` dividers, and keeps the guild roles A–Z directly below it (case and accents ignored). A new divider starts at the bottom of the role list: drag it to where the section belongs and the guild roles follow on the next update. The bot never renames or moves the divider or any role that is not a guild role, so staff can restyle the divider freely. If the divider is deleted, the next update makes it again; `GUILD_ROLES_DIVIDER=none` makes no divider and sorts the guild roles A–Z in the places they already hold.

Sorting needs the bot's own role above the divider and the guild roles; when it is not, the log says so and the order is left as it is. The divider is recorded in the `bot_guild_layout` table (created on startup) and deleted with the guild roles when they are turned off or removed.

It runs on the first shard every `GUILD_ROLES_REFRESH_MINUTES` (default 5, 2 to 10), so a guild change reaches Discord within 10 minutes. Each update reads every guild and roster fresh from the game server; when any of that cannot be read the update changes nothing, so a server outage never strips roles. Player links come from the Discord Adapter one member at a time and are kept for 30 minutes; each update checks at most 150 members (members never checked first), so a new link can take a little longer to show on a large server. A member whose link could not be read keeps their roles until it can. Each update makes at most 10 role changes and 100 member changes; the rest follow on the next one.

Only roles the bot made are touched: they are recorded in the `bot_guild_roles` table (created on startup), never matched by name, so a staff role called the same as a guild is safe. A guild role put on the self-assignable panel is taken back from members who are not in the guild on the next update.

Staff with Manage Roles use `/roles guilds`:

- `action:Show status` shows whether guild roles are on for the server, the smallest guild that gets a role and the last update.
- `action:Turn on` turns them back on and updates right away.
- `action:Turn off and delete the roles` turns them off for the server and deletes every role the bot made.
- `action:Update now` runs an update now.
- `min-members:` (1 to 200) changes the smallest guild that gets a role, with any action.

With `GUILD_CHAT_CHANNELS=on` each guild role also gets a private channel for that guild's game chat, see [Guild chat channels](../../setup-and-operations/rabbitmq-discord.md#guild-chat-channels).

Staff choices are stored in `bot_guild_role_settings` and win over the `GUILD_ROLES_MIN_MEMBERS` default. `GUILD_ROLES=remove` deletes every role the bot made at the next start and then stops; `off` (the default) never runs. Needs `DATABASE_URL`, the Discord Adapter (`ADAPTER_TOKEN`), the Manage Roles permission with the bot's role above the guild roles, and the server members intent. **Rollback:** an older release ignores these tables; delete the guild roles and the divider in Discord (or run `GUILD_ROLES=remove` once first), then `DROP TABLE bot_guild_roles, bot_guild_role_settings, bot_guild_layout;`.

## Faction roles

With `FACTION_ROLES=on`, linked members get an **Atreides** or **Harkonnen** role for the House they have more reputation with (#71). It is the same rule as the faction bar in `/factions` and on the dashboard: the reputation each character has with each House, read from the game server's `GET /api/players/{id}/factions`; no reputation or an even split is neutral and gets no role. When a member's reputation tips the other way, their role changes on a later update. Members who unlink lose the role.

The bot creates the two roles itself, in the faction bar's colours, and only ever gives, takes or deletes those two (recorded in `bot_faction_roles`, never found by name). Staff can rename them, recolour them or move them in the role list; the bot keeps using them. If one is deleted in Discord, the bot creates it again on the next update.

Members choose whether to show theirs: `/factions role:Hide my faction role` takes it away at once and keeps it away, and `/factions role:Show my faction role` reads their faction fresh and gives it back. The choice is kept per server (`bot_faction_role_hidden`).

Updates run on the first shard every `FACTION_ROLES_REFRESH_MINUTES` (default 10, 5 to 60). Each update reads at most 150 player links from the Discord Adapter (kept 30 minutes) and at most 150 faction standings from the game server (kept 15 minutes), oldest first, four at a time, so a large server is covered over a few updates. A link or standing that cannot be read leaves that member's role as it is, so an outage never strips roles. At most 100 member changes are made per update; the rest follow on the next one. It needs `DATABASE_URL`, the Discord Adapter, the game server API, the **Manage Roles** permission (with the bot's own role above the two faction roles) and the server members intent.

Staff with Manage Roles use `/roles factions action:<status|on|off|sync>`: **Turn off and delete the roles** deletes both roles for this server and stores the choice in `bot_faction_role_settings`, **Turn on** creates them again, and **Update now** runs an update straight away. `FACTION_ROLES=remove` deletes both roles at the next start and then stops; `off` never runs and leaves existing roles alone. To roll back, set `FACTION_ROLES=remove`, restart once, then set `off`.

## Automatic member verification

With `VERIFIED_MEMBER_ROLE_ID` set, every member gets that role as soon as they join; there is no captcha or button to press. If the server uses Discord's own rules screen (membership screening), the role follows as soon as the member accepts it. On every start the bot also gives the role to members who don't have it yet (bots are skipped), one at a time, and stops with one warning if Discord refuses, so a missing **Manage Roles** permission or a bot role below the verified role is logged once instead of per member. The old "Verify Your Membership" captcha panel in `VERIFY_CHANNEL_ID` is deleted on the next start; only the bot's own panel message is removed.

## Welcome DM

When someone joins, the bot sends them a short DM with quick-start buttons: **Link your character** (opens the link panel channel, `LINK_PANEL_CHANNEL_ID`), **Pick your roles** (`ROLE_PANEL_CHANNEL_ID`) and **Start here** (the pinned Start here post in the how-to forum, else `HOW_TO_CHANNEL_ID`, else `FAQ_PANEL_CHANNEL_ID`). A button whose channel isn't set is left out, and with none set no DM is sent.

- **Language:** the DM is written in the member's language: the one they picked on the dashboard, else the language their Discord was in the last time they used the bot (an account that was here before), else the server's language.
- **Turning it off:** the DM has a **Don't send welcome DMs to this account again** button. It's kept for that Discord account, so an alt account that turns it off once never gets the DM on later joins. **Turn welcome DMs back on** undoes it.
- **Not sent** to bots, to members raid mode is holding, to an account that already got one in the last 24 hours (a quick leave and rejoin), or when the member's DMs are closed (logged at info, not retried).
- Needs `DATABASE_URL` (table `bot_welcome_dms`, created on start). `WELCOME_DM=off` turns it off. The welcome post in `WELCOME_CHANNEL_ID` is unchanged.

## Sticky notes

A sticky note is a short bot card that stays at the bottom of a text channel. After members write there, the bot posts the note again at the bottom and deletes its previous copy, so the channel always ends with it. Staff with **Manage Messages** manage them with `/sticky` (checked again when the command runs; every reply is private):

- `/sticky set channel:<channel> [preset] [text] [after] [ends]` adds or changes a channel's note and posts it right away. `preset` offers ready-made texts for common channels (general, introductions, in-game chat, off-topic, bot commands, Deep Desert, PvP, PvE, faction talk, guild politics, alliances, war room, community events); `text` is your own, up to 1,500 characters, with `\n` for a new line. In either, `{#channel-name}` becomes a link to the channel with that name (an emoji prefix such as `💬・general` still matches) or plain `#channel-name` when there is none, so no channel IDs are written into the text. `after` is how many member messages it takes before the note moves (1 to 50, default 4). `ends` is optional: a delay such as `3d` or `2w`, or a date such as `12-31 6pm` (Eastern time, noon when no time is given), up to a year ahead. At that time the bot removes the note and deletes its last copy, checking once a minute and on start, so a note that ended while the bot was off goes as soon as it is back. `ends:never` takes an end date off; leaving `ends` out keeps the one the note has. `/sticky list` shows each note's end.
- `/sticky setup` gives every text channel named like a preset (for example `💬・general`, `🏜️・deep-desert`, `🏛️・faction-talk`) its ready-made note in one go, at the default `after` of 4. Channels that already have a note keep it, and a preset whose name fits more than one channel is skipped.
- `/sticky remove channel:<channel>` removes the note and deletes its message. `/sticky list` shows every note, `/sticky refresh channel:<channel>` moves one to the bottom now.

To avoid spam and rate limits the note moves only after `after` member messages, once the channel has been quiet for 15 seconds (or after 2 minutes in a channel that never goes quiet), and never more than once a minute per channel: at most one send and one delete a minute. Bots, webhooks (relayed game chat), system messages and the honeypot channel never count. The new copy is posted before the old one is deleted. Notes and the ID of each current copy are kept in PostgreSQL (`bot_sticky_messages`), so `DATABASE_URL` is required and a restart deletes the right old copy. Notes never ping anyone. Don't put a note in a channel whose bot panel should stay the last message (link account, base import, role or ticket panels), in log or announcement channels, or in forums.

## Interactive command help

Run `/help` to open the public Arrakis Command Center. It lists every command the bot registers (every subcommand and both right-click Apps commands) exactly once, across 21 categories: General, Your Character, Leaderboards, Market, Bank & Trading, Friends, Groups & Alerts, Voice & Music, Chatbot & Suggestions, Community Tools, Apps (right-click), Moderation, six player administration categories, Backups, Server Operations, Server Monitoring, Updates and Bot Administration. Each command shows who can run it (Everyone, Staff or Owner), its description and a short example, such as `/remind me in:2h what:Check the spice field`; commands without a hand-written example show their required options filled with sample values.

Search finds commands by name and by what they do: run `/help search:<words>`, or press **Search** in the browser and type. Every word must appear in a command's name, description or category; name matches come first. Results show the category each command is in, **Clear search** goes back to the category, and picking a category ends the search. The optional `category` argument opens a section straight away. The controls only work for the member who opened the browser, and it expires after 15 minutes.

Descriptions and examples come from `data/commands.json`, the list of registered commands that ships with each release (see [the command reference](../../setup-and-operations/commands.md)).

## Link previews

When a member posts a link to a thread in this server, the bot replies with a card describing it: the thread's name, channel, who started it, its tags, its opening post (a forum post's own text, or the message the thread was started from) with its first picture, message and member counts, and an **Open thread** button. When staff post a link to a message in this server, the bot reposts that message as a panel: author, channel, time, text (or a bot panel's text), up to four pictures, file names and a **Jump to message** button.

A preview is only posted when the member and the bot can both read the linked thread or message, it is not in a private thread, and everyone who can see the channel the link was posted in can already read it, so a staff-only thread linked in a public channel gets no preview. Links in ticket channels (opened to single members) get no preview. Links wrapped in `<…>`, in code or behind a spoiler are skipped, at most two links per message are answered, the same link in the same channel is answered once a minute, and replies never ping. `LINK_PREVIEW_THREADS` (default `everyone`) and `LINK_PREVIEW_MESSAGES` (default `staff`) set who may trigger each: `everyone`, `staff` (configured staff roles and the server owner), `owner` (server owner and `OWNER_ROLE_ID`) or `off`.

## Dashboard reminders

When `DASHBOARD_URL`, `DASHBOARD_API_TOKEN` (the dashboard's `BOT_API_TOKEN`) and `DATABASE_URL` are set, the bot sends the Discord reminders a guild leader turns on in the dashboard (**Guild → Operations → Discord reminders**): reminders before a guild operation (by DM to everyone signed up, or in a chosen channel mentioning them), notices when an operation's time or meeting point changes or it is cancelled, guild poll openings and closings (channel only), DM reminders for members registered for a community event, and a DM to each member whose community event attendance reward was paid into their bank.

The bot reads the dashboard's `GET /api/v1/bot/reminders` feed once a minute from the first shard. The dashboard decides what is due and who gets it; the bot records each item in `bot_dashboard_notices` before sending it, so it goes out once even after a restart, and keeps those records for three days. Reminders more than 15 minutes late are no longer in the feed, so a bot that was offline does not send stale ones. Channel posts go only to channels in servers the bot serves and mention only the listed members; closed DMs are skipped. A feed outage is logged once and then every 30 minutes.

On December 24, from noon Eastern until the last door opens at midnight, the feed also carries one `advent-last-door` DM for each member who opened at least one advent door that year (dashboard 2.0.43). The bot writes it in the member's language with the opening time in their own clock and a link to the calendar; members turn it off under the calendar on the dashboard.

Members can also choose one **daily digest** instead of a DM per alert, on the dashboard's notification settings (Discord DMs card, dashboard 2.1.1, #114). The dashboard then holds their optional DMs and, at the hour they picked in their own time zone, puts one `inbox-digest` item in the feed. The bot writes it in the member's language: a heading, how many alerts came in, one line per held DM (the headline its own DM would have opened with, and when it came in), a count of any that did not fit or could not be read, and a link to the inbox. Critical upkeep alerts are never held. Bots before 2.1.1 skip the `inbox-digest` kind, so update the bot together with the dashboard. `/notify` does not change the digest choice.

Members who set **quiet hours** on the dashboard (dashboard 2.1.1, #131) get their optional DMs the same way when quiet hours end: one `inbox-digest` item with `digest.source: "quiet"`, which the bot writes under the heading **Alerts from your quiet hours** in the member's language. DM kinds the member marked urgent, and critical upkeep alerts, are still sent at once.

## Choose your DMs (/notify)

`/notify` shows a member a private panel with one switch per kind of bot DM: **Base upkeep**, **Market and bounties**, **Reminders**, **Storms**, **Events and guild operations**, **Friends** and **Weekly summaries**. A green switch means that kind is on; pressing it turns it off, and the panel is redrawn from what the dashboard saved. **Open on the dashboard** links to the same switches in the dashboard's notification settings (**Inbox → Discord DMs**), so the setting is shared: a change in either place shows in the other. Every DM from the dashboard reminders feed carries a **Notification settings** button that opens the panel, in DMs too.

The dashboard owns the setting (`POST /api/v1/bot/dm-settings`, dashboard 2.1.1). It leaves members who turned a kind off out of the reminders feed, so every bot version respects the switches, and it holds optional DMs back rather than sending them while it cannot read the settings. The switches only mute: turning a kind on never starts alerts a member has not set up (upkeep DMs still need `/base alerts on`, market DMs a price alert on the watchlist). Storms, friends and weekly summaries are kept for DMs that are not sent by the feed yet. Staff messages such as moderation notices, ticket updates and personal `/remind` reminders are not covered.

Each press reads the current settings first and sends the whole new list, so a change made on the dashboard in the meantime is kept and pressing the same switch twice ends in the same state. When the dashboard cannot be reached, the panel shows the reason and no switches. Needs `DASHBOARD_URL` and `DASHBOARD_API_TOKEN`; an older dashboard without the route answers as unavailable.

## Notice when DMs are closed

Reminders, base upkeep alerts, other dashboard notices and the transcript sent when a ticket is closed all arrive as DMs. When a member has closed their DMs, Discord refuses the DM and the member never learns something was waiting. Set `DM_FALLBACK_CHANNEL_ID` (also on the dashboard's Bot page as **Closed DM notice channel**) and the bot instead posts a quiet mention in that channel: "@member I couldn't DM you a reminder because your direct messages are closed", with how to open DMs from the server's Privacy Settings.

- **Quiet.** The post is sent as `@silent`: the mention shows, but no push notification is sent. It mentions only that member.
- **Private by design.** It names only the kind of DM (a reminder, a base upkeep alert, your closed ticket's transcript or a notification), never what the DM said, because reminders can be private and the channel is not.
- **One per hour.** A member gets at most one notice per hour, however many DMs fail. The hour is claimed in PostgreSQL (`bot_dm_fallbacks`, created on start), so restarts and shards cannot post twice. If the channel cannot take the post, the hour still counts and the bot logs a warning, so a broken channel is not retried for every DM.
- **Members can turn it off.** **Stop these notices** under a notice works only for the member it mentions. `/notify` shows a **Channel notices** switch to turn them off or back on; it is the bot's own setting, so it works even when the dashboard's DM settings cannot be read.
- **Only closed DMs.** Only Discord's "cannot send messages to this user" error (50007, DMs closed or the bot blocked) starts a notice. Other failures, such as a Discord outage, do not.
- The member must still be in the channel's server, and the channel must be one the bot can post in, in a server it serves. Pick a channel every member can see.

Needs `DATABASE_URL`. Empty `DM_FALLBACK_CHANNEL_ID` turns notices off.

## Daily game tip

Set `DAILY_TIP_CHANNEL_ID` (also on the dashboard's Bot page as **Daily game tip channel**) and the bot posts one game tip a day there, such as "**Storms give about two minutes of warning.** Get indoors, or into a Stilltent." with a link to the full guide.

- **Where tips come from.** Tips are taken from the bot's own written game guides in `data/forum-guides`, the **game-tips** and **resources** topics. A tip is a list item that opens with a bold lead and reads as a full sentence (70 to 450 characters). Labels and step-by-step items are skipped. That gives about 80 tips today. Edited or new guides are picked up the next day without a restart, and editing a tip's text makes it a new tip.
- **No repeats within 60 days.** Each post is recorded in PostgreSQL (`bot_daily_tips`, created on start). Tips posted in the last 60 days are skipped and one of the rest is picked at random. If the guides ever hold fewer than 60 tips, the tip posted longest ago is used, so the post never stops.
- **When.** `DAILY_TIP_TIME` is a 24-hour local time (default `12:00`) in `DAILY_TIP_TIME_ZONE` (default `America/New_York`). A bot that was offline at that time posts when it comes back the same day. Each server and local day is claimed in the database before posting, so restarts and a second process never post twice. A failed post is retried after 15 minutes.
- **The link.** When the guide forums are set up and the guide has been posted, the tip links its forum post. Otherwise it names the guide.
- **Language.** The heading and footer follow the server's language. The tip itself is written in English, like the guides.

Needs `DATABASE_URL`. Runs on the primary shard. Empty `DAILY_TIP_CHANNEL_ID` turns it off.

## Switch your linked character

Members who start a new character move their link to it with **Switch Character** (#65), on the link panel and on
the "Account already linked" card. They type the new character's exact name, the Console sends a verification code to
that character in game, and they enter it with **Verify Code** as for a first link. The old link stays in place until
the code is accepted, so a mistyped name or a code that never arrives changes nothing. Accepting the code moves the
link in one step. Discord roles are never removed (the linked role stays, the nickname follows the new character) and
the player bank stays with the member, because the dashboard keeps it for the Discord account, not the character.

If the Console will not send a code while the account is linked, the card shows its reason and an **Unlink and Send
Code** button. That removes the old link and asks for the new character's code in the same press; the card warns that
the member has no linked character until they enter the code. It only works for a switch the member started in the
last 15 minutes, and does nothing if the unlink is refused.

Staff see the newest five link changes in `/userinfo` under **Link history (staff only)**: when each character was
linked, switched from one character to another, or unlinked. The history is kept in `bot_player_link_history`
(created on start, no numbered migration; needs `DATABASE_URL`), at most 25 entries per member, and stores the
character names, because naming the characters is the point of the history. Only staff can read it, privately. Only
changes made through the bot are recorded; links made on the dashboard or before 2.1.1 have no entry until the member
links, switches or unlinks through the bot. To roll back, an older bot ignores the table, or drop it with
`DROP TABLE bot_player_link_history;`.

## Dashboard XP boosts and level roles

On the dashboard's **Discord bot** page administrators schedule double XP boosts (15 minutes to 7 days) and give roles at chosen community levels. The bot reads them every minute, keeps them in PostgreSQL, announces each boost's start and end in `LEVEL_ANNOUNCEMENT_CHANNEL_ID`, and gives or removes the roles. A boost does not stack with `/level event`, only with the booster bonus. Level roles add to the tier roles from `.env`; roles the bot cannot edit, or that carry moderation or admin permissions, are skipped.

