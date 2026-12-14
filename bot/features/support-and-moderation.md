# Tickets, reports and moderation

## Support tickets

The ticket system is enabled when `DATABASE_URL` is configured. On startup, the bot creates and upgrades its ticket table and indexes automatically. Set `TICKET_PANEL_CHANNEL_ID` to the channel where members open tickets and `TICKET_CATEGORY_ID` to the category that should contain private ticket channels. Set `TICKET_TRANSCRIPT_CHANNEL_ID` to receive one persistent archive container per ticket with both `.txt` and structured `.json` records; the transcript is always retained in PostgreSQL. `DATABASE_SSL=true` enables TLS with certificate verification for hosted PostgreSQL services (`DATABASE_SSL_VERIFY=false` opts out for a trusted self-signed server). Ticket access is granted to the creator and any configured staff roles; members may have one active ticket per server. Configured staff can claim and release tickets, and the claimant is recorded as the handler. Other staff cannot close a claimed ticket until its handler releases it; closing an unclaimed ticket as staff automatically assigns the closer. The panel routes members through Account & Linking, Technical Support, Player Report, Guild & Community, Gameplay & Server, or General & Other. The selected category is stored with the full details, troubleshooting already attempted, and impact/urgency. When the Discord Adapter is available, linked Dune character identity and online status are recorded with the private ticket. Closing a ticket saves its conversation and attachment references, sends the creator a complete DM receipt with the transcript and review button, then deletes its Discord channel. Submitted ratings, resolution status, comments, and review timestamps are retained in PostgreSQL and update the original archive container and JSON record instead of creating a second message. Members who disable DMs cannot receive the receipt, but closure and database archival still complete.

### Player reports

Members report cheaters, griefers and rule breakers in two ways: **Report a Player** in the ticket panel, or right-click a member → **Apps** → **Report player** (German *Spieler melden*, French *Signaler le joueur*), which fills in that member. The report form asks who (in-game character or Discord name), what happened, when and where, and optional evidence links; members can upload clips and screenshots in the private ticket afterwards. A report is a normal private ticket (one active ticket per member, same claim, close, transcript and review), stored with a row in `bot_player_reports` that the bot creates on start-up (no numbered migration, so rolling back still works).

The report card has two staff-only buttons, checked against the staff roles when pressed:

- **Combat log** privately shows the reported character's recorded PvP kills and deaths and the recent server-wide PvP kills they were part of, from the Console's combat history (`GET /api/players/combat`). The character is matched by exact name (case-insensitive), so check the spelling with the reporter if nothing shows. Controller ids are never shown.
- **Record verdict** asks for the outcome (Action taken, Warning given, No rule broken, Not enough evidence, Duplicate report) and an optional staff note. Each report gets one verdict. The bot posts a short line in the ticket that tells the reporter the outcome (never the note), sends the full verdict to the audit log channel (`DUNE_DISCORD_AUDIT_CHANNEL_ID`), and, with `DASHBOARD_URL` and `DASHBOARD_API_TOKEN`, to the dashboard's audit log, where it also shows on the reported member's history when the report named a Discord member (dashboard 2.0.36 or later). A failed send is retried every 10 minutes.

Recording a verdict never punishes anyone. Apply timeouts, kicks or bans with `/moderation` or Discord as before; those reach the dashboard on their own.

### AI ticket helper

Set `TICKET_ASSISTANT=true` and the bot answers a new ticket first, before staff. It reads the ticket form and replies in the ticket channel with an answer from the FAQ, staff-taught chatbot answers, the command list and web lookups, using the chatbot's own AI model when `CHATBOT_AI` is on (without the model it only answers from a strong FAQ or taught match, never guesses). Every answer has **Talk to staff** and **Solved, close ticket** buttons. It hands the ticket to staff when it isn't sure, when the member asks for a person in words ("talk to a human", "this didn't help", German and French too) or with the button, after `TICKET_ASSISTANT_MAX_REPLIES` answers (default 4), or when staff reply in the ticket or claim it. A hand-off pings `TICKET_ASSISTANT_STAFF_ROLE_IDS` (or every configured staff role) once, except when staff already joined, and marks the ticket card **Waiting for staff** with the reason. After that the helper never answers in that ticket again; the state is kept in the ticket table, so a restart doesn't wake it. Ticket types listed in `TICKET_ASSISTANT_SKIP_CATEGORIES` (player reports by default) go straight to staff. While the helper is on, the chatbot leaves ticket channels alone. The helper needs the chatbot (`CHATBOT_ENABLED`, on by default) for its knowledge; with the chatbot off it hands every ticket to staff.

Ticket transcripts require the Discord **Message Content Intent**. Enable it for the bot application in the Discord Developer Portal; the runtime now requests both `GuildMessages` and `MessageContent` gateway intents.

## Message archive and edit/delete logs

When `DATABASE_URL` is configured, every new guild message is archived in PostgreSQL with its author, channel, text, attachments, embeds, components, stickers, reply reference, flags, webhook identity, and Discord timestamps. Edits preserve before-and-after revisions, while deletions mark the stored message instead of removing its content. Individual edits, deletes, and bulk deletes are reported to `ACTIVITY_LOG_CHANNEL_ID`; generated log cards disable mentions and recover content from the database when Discord emits only a partial uncached message. Discord's message-delete event does not reliably include the person who performed the deletion, so the bot records the deleted message and its author without guessing the deletion actor.

## Staff applications

Configure `STAFF_APPLICATION_PANEL_CHANNEL_ID` and the private `STAFF_APPLICATION_REVIEW_CHANNEL_ID` together to enable the application system. Members complete a five-question Discord form; leadership receives a private review card with accept and deny controls. `STAFF_APPLICATION_REVIEWER_ROLE_ID` can grant review access in addition to the existing staff roles and server administrators. Optional pending and accepted roles are managed automatically, decisions are sent to the applicant by DM when possible, and `STAFF_APPLICATION_COOLDOWN_DAYS` controls reapplication timing. Applications and decisions are stored in PostgreSQL, so `DATABASE_URL` is required. See the [staff application setup guide](../staff-applications.md).

## Discord AutoMod rules

Set `AUTOMOD_RULES=on` and the bot writes Discord AutoMod rules in your server at every start (Server Settings → AutoMod shows them, named `Arrakis Control: …`). Discord itself checks every message against them before it is posted, so they work even while the bot is offline. The rules are:

- **Slurs and sexual content**: Discord's own word lists for slurs and sexual content.
- **Suspected spam**: Discord's spam detection.
- **Mention spam**: blocks a message with more than `AUTOMOD_MENTION_LIMIT` (default 6) unique mentions and turns on Discord's mention raid protection.
- **Invites to other servers** (`AUTOMOD_BLOCK_INVITES`, on by default): blocks `discord.gg` and `discord.com/invite` links. Your server's vanity link and the invites the bot can see at startup stay allowed, plus any codes in `AUTOMOD_INVITE_ALLOW`.
- **Blocked words**: only when `AUTOMOD_BLOCKED_WORDS` lists words (comma-separated, `*` as a wildcard).

Blocked members see "Blocked by this server's AutoMod. If this was a mistake, open a ticket or ask a staff member." Set `AUTOMOD_ALERT_CHANNEL_ID` to get Discord's alert for each blocked message in a staff channel. The staff roles (or `AUTOMOD_EXEMPT_ROLE_IDS`) are exempt. The bot needs the **Manage Server** permission.

The bot only manages rules it made itself. A rule staff created by hand is never edited or deleted, and because a server can have only one spam, one word-list and one mention spam rule, the bot leaves out its own when you already have one (it logs which). Changing a setting updates the rules at the next start; clearing `AUTOMOD_BLOCKED_WORDS` or turning `AUTOMOD_BLOCK_INVITES` off deletes that rule. `AUTOMOD_RULES=off` leaves the rules as they are, and `AUTOMOD_RULES=remove` deletes every rule the bot made.

About the "Uses AutoMod" badge: Discord gives it to apps that have at least 100 active AutoMod rules across all the servers they are in. One server holds at most about 10 rules (up to 6 word rules and one of each other kind), and this bot stays in its own server only, so the badge is out of reach. The rules are still worth having for the protection they give.

## Honeypot moderation

Optional automatic spam traps are available through `HONEYPOT_CHANNEL_ID`, `HONEYPOT_LOG_CHANNEL_ID`, and `HONEYPOT_ACTION` (default `softban`, a kick that also deletes their last hour of messages). Leave the channel IDs empty to disable. The trap DMs the member, applies the configured action, deletes their recent messages, and logs outcomes with an Unban button for bans. See [the setup guide](../honeypot.md) for channel permissions, exemptions, and testing.

The bot publishes a warning panel in the trap channel on startup. It explains the channel's purpose and the configured consequence, and updates through the owner's Refresh Panels control.

Its Status button privately shows members caught and moderation totals. Counts persist with `DATABASE_URL`; otherwise they cover the current bot session.
