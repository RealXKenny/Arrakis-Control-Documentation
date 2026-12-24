# Tickets, reports and moderation

## Weekly AutoMod summary

With `AUTOMOD_SUMMARY_CHANNEL_ID` set to a private staff channel, the bot posts what AutoMod blocked, flagged and timed out in the last seven days, every Monday at or after 9:00 Eastern. It lists the most triggered rules and channels and members caught more than once, never the message text. It needs `DATABASE_URL` and View Audit Log.

## Support tickets

The ticket system is enabled when `DATABASE_URL` is configured. On startup, the bot creates and upgrades its ticket table and indexes automatically. Set `TICKET_PANEL_CHANNEL_ID` to the channel where members open tickets and `TICKET_CATEGORY_ID` to the category that should contain private ticket channels. Set `TICKET_TRANSCRIPT_CHANNEL_ID` to receive one persistent archive container per ticket with both `.txt` and structured `.json` records; the transcript is always retained in PostgreSQL. `DATABASE_SSL=true` enables TLS with certificate verification for hosted PostgreSQL services (`DATABASE_SSL_VERIFY=false` opts out for a trusted self-signed server). Ticket access is granted to the creator and any configured staff roles; members may have one active ticket per server. Configured staff can claim and release tickets, and the claimant is recorded as the handler. Other staff cannot close a claimed ticket until its handler releases it; closing an unclaimed ticket as staff automatically assigns the closer. The panel routes members through Account & Linking, Technical Support, Player Report, Guild & Community, Gameplay & Server, or General & Other. The selected category is stored with the full details, troubleshooting already attempted, and impact/urgency. When the Discord Adapter is available, linked Dune character identity and online status are recorded with the private ticket. Closing a ticket saves its conversation and attachment references, sends the creator a complete DM receipt with the transcript and review button, then deletes its Discord channel. Submitted ratings, resolution status, comments, and review timestamps are retained in PostgreSQL and update the original archive container and JSON record instead of creating a second message. Members who disable DMs cannot receive the receipt, but closure and database archival still complete.

### Transcripts on the dashboard

With `DASHBOARD_URL` and `DASHBOARD_API_TOKEN` set (dashboard 2.1.1 or later, with Redis), a closed ticket's transcript is sent to the dashboard and the archive post in `TICKET_TRANSCRIPT_CHANNEL_ID` gets a **View transcript** button instead of the attached `.txt` file. The page (`/tickets/<id>/transcript`) needs a dashboard sign-in and opens only for the member who opened the ticket and dashboard moderators, administrators and owners; staff opening someone else's ticket is recorded in the dashboard audit log. The dashboard removes it after its `TICKET_TRANSCRIPT_RETENTION_DAYS` (default 365). The archive post still carries the `.json` record, and the transcript stays in the bot's PostgreSQL ticket table as before.

When the dashboard can't take it (not configured, older than 2.1.1, no Redis, unreachable, or a transcript over 7 MB), the text file is attached as before, and closing the ticket never waits on or fails because of the dashboard. The member's closing DM still carries their own copy of the transcript.

### Player reports

Members report cheaters, griefers and rule breakers in two ways: **Report a Player** in the ticket panel, or right-click a member → **Apps** → **Report player** (German *Spieler melden*, French *Signaler le joueur*), which fills in that member. The report form asks who (in-game character or Discord name), what happened, when and where, and optional evidence links; members can upload clips and screenshots in the private ticket afterwards. A report is a normal private ticket (one active ticket per member, same claim, close, transcript and review), stored with a row in `bot_player_reports` that the bot creates on start-up (no numbered migration, so rolling back still works).

The report card has two staff-only buttons, checked against the staff roles when pressed:

- **Combat log** privately shows the reported character's recorded PvP kills and deaths and the recent server-wide PvP kills they were part of, from the Console's combat history (`GET /api/players/combat`). The character is matched by exact name (case-insensitive), so check the spelling with the reporter if nothing shows. Controller ids are never shown.
- **Record verdict** asks for the outcome (Action taken, Warning given, No rule broken, Not enough evidence, Duplicate report) and an optional staff note. Each report gets one verdict. The bot posts a short line in the ticket that tells the reporter the outcome (never the note), sends the full verdict to the audit log channel (`DUNE_DISCORD_AUDIT_CHANNEL_ID`), and, with `DASHBOARD_URL` and `DASHBOARD_API_TOKEN`, to the dashboard's audit log, where it also shows on the reported member's history when the report named a Discord member (dashboard 2.0.36 or later). A failed send is retried every 10 minutes.

Recording a verdict never punishes anyone. Apply timeouts, kicks or bans with `/moderation` or Discord as before; those reach the dashboard on their own.

### Ticket category staff roles and answer timers

Each ticket type can have its own staff team. Set a role for a type and that role can see that type's tickets and is pinged once when one opens:

| Ticket type | Setting |
|---|---|
| Account & Linking | `TICKET_ACCOUNT_LINKING_ROLE_ID` |
| Technical Support | `TICKET_TECHNICAL_SUPPORT_ROLE_ID` |
| Report a Player | `TICKET_PLAYER_REPORT_ROLE_ID` |
| Guild & Community | `TICKET_GUILD_COMMUNITY_ROLE_ID` |
| Gameplay & Server | `TICKET_GAMEPLAY_SERVER_ROLE_ID` |
| General & Other | `TICKET_GENERAL_OTHER_ROLE_ID` |

A type without its own role uses `TICKET_STAFF_ROLE_ID`; with neither, nobody is pinged, as before. The staff tiers (`MODERATOR_ROLE_ID` and the others) still see every ticket. While the AI ticket helper answers a ticket first, the type's role is pinged only when the helper hands it over, instead of `TICKET_ASSISTANT_STAFF_ROLE_IDS`.

Set `TICKET_WAIT_ALERT_MINUTES` (5 to 10080) and `TICKET_WAIT_ALERT_CHANNEL_ID` and the bot flags every ticket that has waited that long without a staff reply or claim, once, in that channel: "Ticket #12 (Technical Support) has waited 1 hour 30 minutes without a staff reply", with a link to the ticket and a ping for the type's role. The timer stops at the first message from a member with a staff role or the type's role (not the member who opened it) or when staff claim the ticket. Timers are kept in the `bot_ticket_waits` table, created on start, so a restart neither loses nor repeats an alert. Every setting here can also be picked on the dashboard's Discord bot page.

### AI ticket helper

Set `TICKET_ASSISTANT=true` and the bot answers a new ticket first, before staff. It reads the ticket form and replies in the ticket channel with an answer from the FAQ, staff-taught chatbot answers, the command list and web lookups, using the chatbot's own AI model when `CHATBOT_AI` is on (without the model it only answers from a strong FAQ or taught match, never guesses). Every answer has **Talk to staff** and **Solved, close ticket** buttons. It hands the ticket to staff when it isn't sure, when the member asks for a person in words ("talk to a human", "this didn't help", German and French too) or with the button, after `TICKET_ASSISTANT_MAX_REPLIES` answers (default 4), or when staff reply in the ticket or claim it. A hand-off pings `TICKET_ASSISTANT_STAFF_ROLE_IDS` (or every configured staff role) once, except when staff already joined, and marks the ticket card **Waiting for staff** with the reason. After that the helper never answers in that ticket again; the state is kept in the ticket table, so a restart doesn't wake it. Ticket types listed in `TICKET_ASSISTANT_SKIP_CATEGORIES` (player reports by default) go straight to staff. While the helper is on, the chatbot leaves ticket channels alone. The helper needs the chatbot (`CHATBOT_ENABLED`, on by default) for its knowledge; with the chatbot off it hands every ticket to staff.

Ticket transcripts require the Discord **Message Content Intent**. Enable it for the bot application in the Discord Developer Portal; the runtime now requests both `GuildMessages` and `MessageContent` gateway intents.

## Message archive and edit/delete logs

When `DATABASE_URL` is configured, every new guild message is archived in PostgreSQL with its author, channel, text, attachments, embeds, components, stickers, reply reference, flags, webhook identity, and Discord timestamps. Edits preserve before-and-after revisions, while deletions mark the stored message instead of removing its content. Individual edits, deletes, and bulk deletes are reported to `ACTIVITY_LOG_CHANNEL_ID`; generated log cards disable mentions and recover content from the database when Discord emits only a partial uncached message. Discord's message-delete event does not reliably include the person who performed the deletion, so the bot records the deleted message and its author without guessing the deletion actor. Staff can search these deletions and edits with `/moderation message-log` (see [Deleted and edited message log](support-and-moderation.md#deleted-and-edited-message-log)).

## Staff applications

Configure `STAFF_APPLICATION_PANEL_CHANNEL_ID` and the private `STAFF_APPLICATION_REVIEW_CHANNEL_ID` together to enable the application system. Members complete a five-question Discord form; leadership receives a private review card with accept and deny controls. `STAFF_APPLICATION_REVIEWER_ROLE_ID` can grant review access in addition to the existing staff roles and server administrators. Optional pending and accepted roles are managed automatically, decisions are sent to the applicant by DM when possible, and `STAFF_APPLICATION_COOLDOWN_DAYS` controls reapplication timing. Applications and decisions are stored in PostgreSQL, so `DATABASE_URL` is required. See the [staff application setup guide](../staff-applications.md).

## Discord AutoMod rules

Set `AUTOMOD_RULES=on` and the bot writes Discord AutoMod rules in your server at every start (Server Settings → AutoMod shows them, named `Arrakis Control: …`). Discord itself checks every message against them before it is posted, so they work even while the bot is offline. The rules are:

- **Slurs and sexual content**: Discord's own word lists for slurs and sexual content.
- **Suspected spam**: Discord's spam detection.
- **Mention spam**: blocks a message with more than `AUTOMOD_MENTION_LIMIT` (default 6) unique mentions and turns on Discord's mention raid protection.
- **Invites to other servers** (`AUTOMOD_BLOCK_INVITES`, on by default): blocks `discord.gg` and `discord.com/invite` links. Your server's vanity link and the invites the bot can see at startup stay allowed, plus any codes in `AUTOMOD_INVITE_ALLOW`.
- **Known scam links** (`AUTOMOD_SCAM_LINKS`, on by default): blocks links that pretend to be Discord or Steam, such as fake Nitro gifts (`discord-nitro.click`), look-alike login pages (`dlscord-app.com`, `steamcommunlty.ru`) and "free Nitro, claim here" bait with a link. The list matches the patterns scammers use rather than a fixed list of domains, and never matches the real addresses (`discord.com`, `discord.gg`, `discord.gift`, `steamcommunity.com`, `steampowered.com`). Add your own with `AUTOMOD_SCAM_LINK_WORDS` (comma-separated, `*` as a wildcard, such as `*fake-domain*`).
- **Blocked words**: only when `AUTOMOD_BLOCKED_WORDS` lists words (comma-separated, `*` as a wildcard).

### Set up the rules with one command

Staff with **Manage Server** can run `/moderation automod` to create or update all the rules right away, without a restart and whatever `AUTOMOD_RULES` says. Pick a staff channel in `alert-channel` and Discord posts each blocked message there with the member, the message and the rule that blocked it. The bot keeps that channel on the rules: a later start keeps it as long as `AUTOMOD_ALERT_CHANNEL_ID` is empty. `/moderation automod action:Show the rules` lists the bot's rules (any staff member can use it), and `action:Delete the bot's rules` removes them. Every block also goes to the member's history on the dashboard's Members page.

Blocked members see "Blocked by this server's AutoMod. If this was a mistake, open a ticket or ask a staff member." Set `AUTOMOD_ALERT_CHANNEL_ID` to get Discord's alert for each blocked message in a staff channel. The staff roles (or `AUTOMOD_EXEMPT_ROLE_IDS`) are exempt. The bot needs the **Manage Server** permission.

The bot only manages rules it made itself. A rule staff created by hand is never edited or deleted, and because a server can have only one spam, one word-list and one mention spam rule, the bot leaves out its own when you already have one (it logs which). Changing a setting updates the rules at the next start; clearing `AUTOMOD_BLOCKED_WORDS` or turning `AUTOMOD_BLOCK_INVITES` off deletes that rule. `AUTOMOD_RULES=off` leaves the rules as they are, and `AUTOMOD_RULES=remove` deletes every rule the bot made.

About the "Uses AutoMod" badge: Discord gives it to apps that have at least 100 active AutoMod rules across all the servers they are in. One server holds at most about 10 rules (up to 6 word rules and one of each other kind), and this bot stays in its own server only, so the badge is out of reach. The rules are still worth having for the protection they give.

## Warning points

Staff warn a member with `/moderation warn user reason [points]` (1 to 10 points, default 1). Points count for `WARN_WINDOW_DAYS` (default 30). When a warning takes the member's total to a step in `WARN_TIMEOUT_STEPS`, the bot times them out for that step's length. The default is `3:60,5:1440,8:10080`: 3 points in 30 days means a one-hour timeout, 5 a day, 8 a week. A big warning that jumps two steps applies the longer one; a step already reached is not applied again until the points drop below it. The bot never shortens a longer timeout the member already has, and says so when it can't time someone out (a role above the bot's).

The member gets a DM with the reason, their points and any timeout. The staff reply shows the points, the timeout and the next step. Each warning, and each removal, goes to the member's history on the dashboard's Members page (dashboard 2.1.1 or newer; an older dashboard skips warnings and keeps receiving bans, kicks and timeouts).

- `/moderation warnings user` shows the points that count now and the 15 newest warnings, with expired and removed ones marked. Only you see it.
- `/moderation unwarn warning` takes a warning back by its number so its points stop counting. The record stays, and a timeout it caused stays too; lift that in Discord.

Every `/moderation` warn, unwarn, timeout, kick, ban and unban also gets a case number, shown under the reply and counted from 1 in each server. `/moderation case number` shows one case, and `/moderation cases user` lists a member's 15 newest. Only you see either. Actions the bot takes by itself (AutoMod, the automatic timeout from warning points) and actions taken in Discord's own menus get no case number.

Warnings and cases need PostgreSQL (`DATABASE_URL`); the bot creates the `bot_moderation_cases` table itself, and the `bot_member_warnings` one. Staff can only warn members below their own top role, like the other moderation commands. `WARN_TIMEOUT_STEPS=off` keeps the points without timeouts.

## Raid mode

When a raid hits, `/moderation raid action:on` does three things at once and `/moderation raid action:off` puts all of them back:

- **Slowmode** in every text channel and forum that had less, 30 seconds by default (`slowmode`: 5 seconds to 5 minutes). Channels that were already as slow or slower are left alone.
- **Invites paused** (`pause-invites`, default yes) with Discord's own "Pause invites" switch. If invites were already paused, raid mode leaves them paused when it ends.
- **New members held for review** (`hold-joins`, default yes). With `VERIFIED_MEMBER_ROLE_ID` set, held members simply don't get the verified role. Without it they are timed out for up to 7 days. Staff let one member in with `/moderation raid action:admit member:@name`.

`review-channel` posts a raid mode card in a staff channel with who started it, the settings and the newest held members. It is updated at most every 10 seconds while members join, and shows a summary when raid mode ends.

Ending raid mode with `held` set to `Let them in` (the default) gives held members the verified role, or lifts the timeout raid mode gave them. `Kick them` kicks them instead. Staff changes during the raid are kept. A slowmode staff set by hand stays, invites staff reopened stay open, and a timeout staff gave a held member is never lifted. The reply lists anything Discord refused to put back, with the old value, so staff can set it by hand.

Raid mode is saved in PostgreSQL (`bot_raid_mode`, `bot_raid_mode_channels`, `bot_raid_held_members`, created by the bot) before each change is made, so it survives a restart and can always be ended. Staff need Manage Channels to turn it on or off and Moderate Members to let someone in. The bot needs Manage Channels, Manage Server (for invites), Manage Roles and Moderate Members or Kick Members. Replies are private.

## New account review

Brand-new Discord accounts are a common source of spam and raids. Set `NEW_ACCOUNT_MIN_AGE_DAYS` (1 to 365 days) and every member whose Discord account is younger than that when they join is held until staff look at them:

- They get the limited role `NEW_ACCOUNT_HOLD_ROLE_ID` instead of the verified role (`VERIFIED_MEMBER_ROLE_ID`). Give that role access to only the channels you want waiting members to see, such as the rules and a help channel. Without a hold role, held members simply don't get the verified role.
- They get a DM in their language saying their account is waiting for review and that there is nothing they need to do (`NEW_ACCOUNT_DM=false` turns it off). The welcome DM is not sent to them.
- A card goes to the staff channel `NEW_ACCOUNT_REVIEW_CHANNEL_ID` with the member, when their account was made and how old it was when they joined, and two buttons:
  - **Approve** removes the hold role and gives the verified role. A member still on Discord's rules screen gets the verified role once they accept it. Needs Moderate Members.
  - **Kick** removes them from the server; they can join again later and are checked again. Needs Kick Members.

The permissions are checked when the button is pressed, so who can see the channel doesn't matter. The card then shows who approved or kicked the member, and it also says so when a held member leaves before anyone reviews them. If two staff press at the same moment, the second is told the member was already reviewed. When the bot can't change the member's roles or kick them, the member stays held and the button can be pressed again.

Holds are saved in PostgreSQL (`bot_new_account_holds`, created by the bot), so held members stay held across restarts and are skipped when the bot gives the verified role to members missing it on start. Members held by raid mode are not also held here. The review channel and the hold role can be set from the dashboard's Discord bot page. The bot needs Manage Roles (its role above the hold role and the verified role) and Kick Members. Without `DATABASE_URL` new account review stays off and the bot logs why.

## Ban appeals

Set `BAN_APPEAL_CHANNEL_ID` to a staff channel and members banned with `/moderation ban` can ask staff to look at their ban again:

- Just before the ban, the member gets a DM in their language with the reason and an **Appeal** button. It is sent first because Discord usually refuses DMs once the member no longer shares a server with the bot. The staff reply says whether the DM went through.
- **Appeal** opens a short form: why the ban should be lifted (20 to 1,000 characters) and, optionally, what they will do differently.
- The appeal goes to the staff channel as a card with the member, when and why they were banned and by whom, their warning points and three newest warnings, and how many appeals they made before. A thread opens on the card for staff to discuss it.
- **Accept and unban** lifts the ban; **Decline** keeps it. Both need Ban Members, checked when the button is pressed. The card then shows who decided and when, and the member gets a DM with the decision.

One appeal waits at a time. After a declined appeal the member can appeal the same ban again after `BAN_APPEAL_COOLDOWN_DAYS` (default 30, up to 365); with `0` the first decision is final. A new ban starts with a clean slate. If two staff press at once, the second is told the appeal was already decided. If Discord refuses the unban, the appeal stays open so staff can fix the bot's permissions and press again.

Only bans made with `/moderation ban` can be appealed; bans made in Discord's own menu or by AutoMod can't, because the bot doesn't know their reason or who made them. Banned members can't see the server's channels, so appeals are not tickets: staff talk to the member through the decision DM. Appeals are saved in PostgreSQL (`bot_appealable_bans`, `bot_ban_appeals`, created by the bot). The appeal channel can be set from the dashboard's Discord bot page. The bot needs Ban Members, and View Channel, Send Messages and Create Public Threads in the appeal channel (without the last one the card is posted without a thread). Without `DATABASE_URL` appeals stay off and the bot logs why.

## Link status for staff (/userinfo)

When a staff member (any role in `TRIAL_STAFF_ROLE_ID`, `MODERATOR_ROLE_ID`, `SENIOR_MODERATOR_ROLE_ID`,
`ADMINISTRATOR_ROLE_ID`, `HEAD_ADMINISTRATOR_ROLE_ID` or `OWNER_ROLE_ID`) runs `/userinfo`, the card is private to them
and adds a **Link status (staff only)** section:

- **Linked character**: the member's linked Dune character and whether it is online, read live from the Console through
  the Discord adapter, or "Not linked". Members who are not staff get the usual public card without this section, and
  the bot does not read the link for them.
- **Linked since**: when the member's verification code was accepted by the bot. The Console keeps its own link time
  but does not share it, so links made before 2.1.1 or on the dashboard show "Not recorded" until the member links
  through the bot again.
- **Link last checked**: when the Console last confirmed the link. If the Console can't be read within 5 seconds, the
  card says so and shows the last successful check instead.

Only the Discord user id and those two times are stored (`bot_player_link_records`, created on start; needs
`DATABASE_URL`). That table never stores the character name. Unlinking, or a check that finds no link, removes the
record. The link history, described under Switch your linked character, is kept separately.

## Allowed links per channel

Staff choose which websites may be linked in a channel with `/moderation allowed-links` (needs **Manage Channels**; replies are private):

- **Set a channel's allowed sites:** `channel` plus `sites`, such as `youtube.com, twitch.tv` (up to 25). A site also allows its subdomains (`youtube.com` allows `www.youtube.com` and `m.youtube.com`, but not `notyoutube.com`). An empty `sites` allows Discord links only. Setting a channel again replaces its list.
- **List channels with a rule** and **Remove a channel's rule**.

In a channel with a rule, and in its threads, a message (or an edit) that links to any other site is removed. The member gets a short notice that mentions them, names the blocked site and the allowed ones, and deletes itself after 15 seconds; a member gets at most one notice per channel every 30 seconds, though every bad link is still removed. Each removal goes to the audit channel (`AUDIT_CHANNEL_ID`) with the member, channel, blocked sites and the original text (Markdown and mentions neutralised).

- Only `http://` and `https://` links count; text such as "example.com" is not clickable in Discord and is left alone.
- Discord's own links (`discord.com`, `discordapp.com`, `discordapp.net`: message links and attachments) are always allowed. Invite links are handled by the AutoMod invite rule, not here.
- Staff (the configured staff roles), members with Manage Messages in the channel and the roles in `ALLOWED_LINKS_EXEMPT_ROLE_IDS` are never checked. Bots, webhooks and system messages are skipped.
- The bot needs **Manage Messages** in the channel to remove messages; without it the message stays and a warning is logged.

Rules are stored in PostgreSQL (`bot_link_rules`, created on start) and cached in memory, so checks do not touch the database. Channels without a rule are not checked. Needs `DATABASE_URL`.

## Deleted and edited message log

Staff search the message archive (see [Message archive and edit/delete logs](support-and-moderation.md#message-archive-and-editdelete-logs)) for deleted and edited messages with `/moderation message-log`, instead of scrolling the activity log channel. Only the configured staff roles can run it, and the reply is private.

- `kind`: **Deleted and edited** (default), **Deleted only** or **Edited only**.
- `member` and `channel` narrow the search to one member or one channel or thread.
- `from` and `to` are whole days written as `YYYY-MM-DD` in New York time; `to` is included, so `from:2027-04-01 to:2027-04-02` covers both days. A date that does not exist (such as `2027-02-30`) or a first day after the last day is refused.
- Results are newest first, five per page; the footer says when there is a `page:` after this one.

Each result shows who wrote the message, the channel, when it was deleted or edited (in the reader's own time zone) and how many attachments it had. A deletion shows the text that was removed; an edit shows the text before and after, with a link to the message. Text is shortened to 220 characters, Markdown is shown as typed and mentions never ping. Messages from bots and webhooks (such as the relayed game chat) are not listed, as in the activity log.

The search reads the archive tables `bot_discord_messages` and `bot_discord_message_edits`; it adds no table and never changes them. How long messages are kept is the archive's own `MESSAGE_ARCHIVE_RETENTION_DAYS` (empty or 0 keeps them until removed), and the footer of every search says the current setting. Messages from before the archive was set up, or sent while the bot was offline, cannot be found. Needs `DATABASE_URL`.

## Scheduled slow mode

Staff with Manage Channels can have slow mode turn on in a channel at busy times, such as during events, and off again
at the end time, with `/moderation slowmode-schedule`:

- `action:Add a schedule channel: seconds: start: end: [days] [time-zone]`: `start` and `end` are 24-hour `HH:MM`;
  an end earlier than the start runs past midnight (Friday 22:00 to 02:00 is Friday night). `days` is `daily`
  (default), `weekdays`, `weekends` or day names such as `fri,sat`; the day is the day the window starts. `time-zone`
  is a name such as `Europe/Berlin`, defaulting to `SLOWMODE_SCHEDULE_TIME_ZONE` or America/New_York. Adding a schedule during its
  window turns slow mode on right away.
- `action:List schedules` shows each schedule's number, channel, delay, days, times and zone, and which are running.
- `action:Remove a schedule id:` removes one; if it was running, the channel's earlier slow mode is put back.

Each schedule is per channel; a server can have up to 20. The bot checks them once a minute:

- When a window opens, the channel gets the schedule's delay, unless it is already as slow or slower (then nothing
  changes and nothing is put back later).
- When it closes, the channel gets back the delay it had before, unless staff changed slow mode during the window:
  their setting is kept.
- While raid mode is on, schedules wait: raid mode sets slow mode itself and puts it back when it ends.
- Whether a schedule is running and what to put back are saved (`bot_slowmode_schedules`, created on start; needs
  `DATABASE_URL`), so a restart in the middle of a window still ends it on time. A deleted channel, or one the bot can
  no longer manage, is let go.

## Honeypot moderation

Staff logs can be split over several channels, and lost welcome and goodbye cards can be re-posted: see [Log channels](../logging.md).

Optional automatic spam traps are available through `HONEYPOT_CHANNEL_ID`, `HONEYPOT_LOG_CHANNEL_ID`, and `HONEYPOT_ACTION` (default `softban`, a kick that also deletes their last hour of messages). Leave the channel IDs empty to disable. The trap DMs the member, applies the configured action, deletes their recent messages, and logs outcomes with an Unban button for bans. See [the setup guide](../honeypot.md) for channel permissions, exemptions, and testing. The trap channel is renamed to a random `🍯・word-word` name every 8 hours (`HONEYPOT_RENAME_HOURS`, 0 turns it off); its topic is never changed.

The bot publishes a warning panel in the trap channel on startup. It explains the channel's purpose and the configured consequence, and updates through the owner's Refresh Panels control.

Its Status button privately shows members caught and moderation totals. Counts persist with `DATABASE_URL`; otherwise they cover the current bot session.

## Moderation report

`/moderation report` totals cases by kind and by moderator for this year, a chosen year, or with `period` the last 7 or 30 days. Only you see it.

