# Voice, music, events and fun

## Join-to-create voice rooms

Configure `DATABASE_URL`, restart the bot, then run `/voice setup join:<voice channel> category:<category> panel:<text channel>` with **Manage Server** permission. Members joining the trigger receive a personal voice room; controls work only for the creator while inside their own room. Ownership and setup survive restarts, and empty rooms are automatically removed. Staff can add squad templates with `/voice templates` (such as Duo, Squad of 4 or Raid of 10): joining a template's channel makes a room named after it with the player limit already set.

See the [voice-room setup and control guide](../voice-rooms.md) for permissions, commands, panel controls, and recovery behavior.

## Lavalink music lounge

Set `DATABASE_URL` and the optional `LAVALINK_URL`, `LAVALINK_PASSWORD`, and music channel values from `.env.example` to enable a permanent music voice channel. `MUSIC_IDLE_PLAYLIST_URL` plays a separate waiting-music album whenever the request queue is empty; member requests take priority immediately and the idle rotation is never persisted as a user's song. When a member leaves the music voice channel, their playing and queued requests are removed while other members' songs remain. The bot accepts Spotify, Apple Music, Deezer and traditional song links, and ranks searches for clean title/artist matches. The supplied LavaSrc profile searches Spotify metadata, mirrors playback through SoundCloud, and uses quality-focused encoding and buffering settings. The public panel and grouped `/music` commands provide queue controls, player-style progress and lyrics; queue checkpoints persist in PostgreSQL for restart recovery. See the [music setup guide](../music.md).

## Poker Activity

`/poker` opens Arrakis Hold'em, a play-money Texas Hold'em table for up to four players that runs as a Discord Activity inside the channel. A player without a second person can add AI opponents from the table. Chips have no value and are never Solari. The game is served by the Arrakis Control Dashboard; the bot only asks Discord to launch it, so the bot needs no new configuration or open ports. Setup is in [guides/poker.md](../poker.md).

## Giveaways

Staff (Manage Server, or any configured staff role) run giveaways with `/giveaway start prize: duration: [winners:] [channel:]`. The bot posts the prize, the end time, the host and an entry count with an **Enter** button; pressing it again leaves the giveaway. When time is up (checked every 30 seconds, by the shard that holds the server) the bot draws the winners at random, marks the post as ended and replies to it pinging the winners and the host. `/giveaway end id:` ends one early, `/giveaway reroll id: [winner:]` replaces one winner or draws one more (see entry rules and rerolls below), and `/giveaway list` shows the running ones. A server can run up to 25 at once, from 1 minute to 60 days long, with 1 to 20 winners. Giveaways need `DATABASE_URL`; the `bot_giveaways` and `bot_giveaway_entries` tables are created on startup (no numbered migration, so a rollback still starts). Entry counts on the post update within 30 seconds.

Giveaways can be scheduled in advance with `starts:`: a delay such as `2d`, or a date such as `12-18 6pm` or `2026-12-18 18:00` in Eastern time (noon when no time is given, up to 60 days ahead). A scheduled giveaway is posted within 30 seconds of its start time and runs for `duration:` from then. `/giveaway list` shows scheduled ones with their start time, and `/giveaway end` cancels one that hasn't been posted yet without drawing anyone. Scheduled giveaways count toward the 25. The `starts_at` and `posted` columns are added on startup; older rows count as posted.

For a Christmas giveaway week (one giveaway a day from December 18 to 24), schedule all seven in one sitting, for example `/giveaway start prize:"Day 1: 50,000 Solari" duration:24h starts:12-18 6pm channel:#giveaways`, then the same with `12-19 6pm` and so on up to `12-24 6pm`. Each is posted and drawn on its own day, and the winners are announced in the giveaway channel.

### Giveaway entry rules and rerolls

Staff can limit who may enter with three `/giveaway start` options: `require_linked:True` (only members who linked their game character with the player link panel), `min_level:` (1 to 500, the server leveling level from chat and voice) and `required_role:` (any role except @everyone). The post shows them on a **Who can enter** line. The rules are checked when a member presses **Enter**, using their current roles, leveling profile and Console link, and a member who doesn't qualify gets a private reply listing every rule they miss. If the leveling profile or the Console link can't be read at that moment (5 second limit, or that feature is off), the member is asked to try again rather than let in. Leaving a giveaway is always allowed, and members who entered before a role was taken away keep their entry. Giveaways without rules work as before.

`/giveaway reroll id: winner:@member` replaces only that winner with a new one and every other winner keeps their win; without `winner:` it draws one more winner as before. A reroll never draws someone who already won that giveaway or a winner an earlier reroll replaced. Every reroll, including one that found nobody left to draw, is written to the `bot_giveaway_rerolls` table with the staff member, the replaced winner and the new winner. The `require_linked`, `min_level` and `required_role_id` columns and that table are created on startup (no numbered migration); to roll back, the older bot ignores them, or drop them with `ALTER TABLE bot_giveaways DROP COLUMN require_linked, DROP COLUMN min_level, DROP COLUMN required_role_id; DROP TABLE bot_giveaway_rerolls;`.

## Community polls

Staff (Manage Server, or any configured staff role) run polls with `/poll create question: answers: duration: [role:] [channel:]` (#104). `answers:` takes 2 to 10 different answers separated by `;` (or new lines), each up to 80 characters; `duration:` is `30m`, `2h`, `1d`, `1 week` and so on, up to 30 days; `role:` limits voting to members with that role. The bot posts the question with one button per answer. Each member has one vote: pressing an answer votes, pressing another moves the vote, and the private reply says which answer counts. The post shows every answer's votes and share as they come in (refreshed at most every 30 seconds), who can vote, who asked and when it closes.

When the time is up (or staff run `/poll end id:`), the buttons are disabled, the winning answer is marked, and the bot replies under the post with the result: the winner with its votes and share, a tie, or that nobody voted. `/poll results id:` shows staff a poll's votes privately at any time, and `/poll list` the running polls (up to 25 at once). Votes are stored in PostgreSQL (`bot_polls`, `bot_poll_votes`, created on start), so polls survive restarts and close on time with several shards.

With `DASHBOARD_URL`, `DASHBOARD_API_TOKEN` and dashboard 2.1.1, the dashboard's Community events page shows the polls too: the bot sends a snapshot (question, answers with vote counts, the role's name, times and the post's link, never who voted) when a poll starts, when votes change and when it closes (`POST /api/v1/bot/polls`). A snapshot that fails is sent again on the next check; an older dashboard without the route is skipped until the bot restarts, and polls still run in Discord.

## Community event attendance

Community events on the dashboard (2.0.36 or later) can pay each attendee a Solaris reward into their player bank. Staff confirm who attended; signing up alone is never paid.

- **Roll call from voice.** While everyone is in the event voice channel, a staff member (any configured staff role) runs `/server event-attendance`. It uses the voice channel they are in, or the one picked with `channel`, and the event that started most recently (within the last day, or starting within 30 minutes), or the one named with `event` (its id from the dashboard link). The bot sends who is in the channel (people only, at most 200) to the dashboard's `POST /api/v1/bot/events/attendance`, which re-checks the staff member's dashboard tier (moderator or higher) with Discord and marks every signed-up member in the channel present. The private answer has counts only: marked now, already marked, not signed up, attended and paid so far, the reward per attendee and a link to the event's attendance list. Running it again later in the event only adds newcomers.
- **Check-in (2.1.1).** Set `EVENT_CHECK_IN_CHANNEL_ID` and, when an event starts, the bot posts a **Check in** button there (with the event's page when the dashboard has a public URL). Members who signed up press it within 30 minutes to be marked present; the dashboard's attendance list shows them as **Checked in**, and they are paid with the other attendees. A member who did not sign up is told so and not counted. The answer is private and in the member's language. After 30 minutes the button is disabled. See [Event check-in](community.md#event-check-in).
- **Paying is on the dashboard.** An administrator reviews the list on **Admin → Events** and presses **Pay attendees**. Nothing is paid from Discord.
- **Reward DMs.** Each paid attendee gets a DM through the dashboard reminders feed (`event-payout` items, below) in their language, saying how many Solaris reached their bank.

### Event check-in

`EVENT_CHECK_IN_CHANNEL_ID` (empty or `off` turns it off) needs `DATABASE_URL`, `DASHBOARD_URL`, `DASHBOARD_API_TOKEN` and dashboard 2.1.1.

- Every minute the primary shard asks the dashboard which events have check-in open (`GET /api/v1/bot/events/check-ins`: published, not cancelled, started less than 30 minutes ago) and posts one **Check in** post per event in the channel. Nobody is pinged. The post is in the server's language.
- Each event is claimed in PostgreSQL before posting (`bot_event_check_ins`, created on start), so a restart or a second process never posts it twice. A bot that was offline at the start time posts when it comes back, if check-in is still open. If Discord refuses the post (for example, missing permissions), the claim is given back and the next minute tries again.
- A press sends the presser's own Discord user id to `POST /api/v1/bot/events/check-in`. The dashboard decides: only members who signed up (seat or waiting list) are marked, only while check-in is open. The bot never marks anyone itself.
- When the 30 minutes are over, the post is edited to say check-in has ended and the button is disabled. Closed rows are deleted after a week.
- Check-in never pays. An administrator pays attendees on **Admin → Events** as before.

### Event results posts

When staff publish a finished event's results on the dashboard (dashboard #204, **Admin → Events → Results**), the bot posts them in Discord (#135). On by default once `DATABASE_URL`, `DASHBOARD_URL` and `DASHBOARD_API_TOKEN` are set (dashboard 2.1.1). `EVENT_RESULTS_CHANNEL_ID` empty posts in the channel the dashboard announces events in (its `COMMUNITY_EVENTS_CHANNEL_ID`), a channel ID posts there instead, and `off` turns results posts off. It can also be set on the dashboard's **Discord bot** page.

- Every minute the primary shard reads `GET /api/v1/bot/events/results`: published results of published, finished events that changed in the last 14 days. Names and prizes only; the dashboard never sends Discord accounts, and nobody is pinged.
- The post has the places with medals, each Solaris prize marked paid or not paid yet, other prizes in words, the total paid into player banks, attendance, the number of photos and the staff note as written, in the server's language. A podium picture shows the top three with their Solaris prizes, and a **See the results** button opens the dashboard results page with the photos.
- The post always stays under Discord's 2,000 characters: the note is cut at 600 characters, long names and prize items are shortened, and places after the podium move to the results page if still needed.
- Each event is claimed in PostgreSQL before posting (`bot_event_results_posts`, created on start), so a restart or a second process never posts it twice. If Discord refuses the post, the claim is given back and the next minute tries again.
- When what the post shows changes (staff edit the results, or a prize is paid), the post is edited once, with a new picture. If the post was deleted, it is posted again; any other failed edit is retried the next minute. Unpublished results leave the post as it is.
- Rows are deleted 30 days after their last change.

### Event voice channels

Set `EVENT_VOICE_CHANNELS=on` and each community event gets its own voice channel:

- It opens 10 minutes before the event starts, named after the event, in the category `EVENT_VOICE_CATEGORY_ID` (it takes that category's permissions; empty puts it at the top of the channel list). Its text chat says what it is for. Staff can run the `/server event-attendance` roll call there.
- It follows the event: a renamed event renames the channel.
- Once the event is over (ended, cancelled or deleted, or past its end time), the channel is removed 15 minutes after the last person leaves. Anyone joining restarts the count, and bots in the channel don't count. While the event runs, the channel stays even when empty.
- An event moved to a later start counts as over for its current channel, and a new channel opens 10 minutes before the new start.

The events are the ones in the server's Discord **Events** tab: the dashboard puts its published community events there, and staff can add their own "somewhere else" events. Voice and stage events already have a channel and are skipped. If staff delete an event channel by hand, it is not opened again for that event.

Channels are tracked in PostgreSQL (`bot_event_voice_channels`, created by the bot), and an event is claimed there before its channel is created, so a restart never opens a second channel. The bot checks once a minute and needs Manage Channels (and View Channel in the category). If Discord refuses to create a channel, the bot logs why and tries again 10 minutes later. Use a different category from the join-to-create voice rooms. Without `DATABASE_URL` event voice channels stay off and the bot logs why.

## Find a group (/lfg)

Any member can post a looking-for-group message with `/lfg [template] [activity] [spots] [title] [ping] [open-for] [note]` (a `template`, or `activity` and `spots`): a dungeon run, PvP, a Deep Desert trip, a spice harvest or something else, for 2 to 20 people counting the host. The post shows the host, who is in, the free spots and when it closes, with **Join**, **Leave** and **Close** buttons. It closes by itself when the last spot fills (and then pings everyone in the group once) or when its time runs out (30 minutes to a day, default 2 hours). The host or staff can close it early; the host can't leave their own group.

`ping` mentions one role on the first post only. Members can only ping a role that allows mentions in Discord (unless they may mention every role anyway); @everyone and bot roles are refused. A member can host 2 open groups at once and a server can have 40. Posts are kept in PostgreSQL (`bot_lfg_posts`, created by the bot), and expired posts are closed within 30 seconds by the shard that holds the server.

### Group templates

`/lfg template:` offers ready-made groups as you type, so a common run is one pick: **Dungeon run**, **Deep Desert trip**, **PvP squad** and **Spice run** (4 spots each; the Deep Desert trip stays open 4 hours, the others 2). A template fills in the activity, spots, title, note and how long the post stays open. Anything the member fills in as well replaces the template's value, so `/lfg template:Dungeon run spots:3` posts a dungeon run for three. Without a template, `activity` and `spots` are needed as before.

Staff (the configured staff roles) manage a server's templates with `/server lfg-templates` (replies are private):

- **Add or change a template:** `name` plus `activity` and `spots` for a new one, and optionally `title`, `note` and `open-for`. Saving a name that exists changes only the fields given; type `-` as `title` or `note` to clear it. Saving a ready-made template's name changes it for this server.
- **List templates** shows every template with its activity, size and time.
- **Remove a template** deletes one of the server's own. A ready-made template is hidden instead, and comes back when a template with its name is saved again.

Names are matched without regard to case or extra spaces. A server offers at most 25 templates, the ready-made ones it still shows included, because Discord lists at most 25 choices. Templates are kept in PostgreSQL (`bot_lfg_templates`, created by the bot; dropping the table brings back the ready-made templates and removes the server's own). Changes show in `/lfg` at once on the shard that made them, and within a minute elsewhere. Needs `DATABASE_URL`.

## New Year countdown

With `NEW_YEAR_CHANNEL_ID` set, the bot posts the days left to the New Year once a day from December 26, at or after noon Eastern, and a greeting just after midnight New York time on January 1. It needs `DATABASE_URL`.

## Twitch announcements

The bot posts in one channel when a listed Twitch channel goes live: the streamer, the game, the title and the link. It checks every three minutes, posts each stream once and mentions nobody. Set `TWITCH_ANNOUNCE_CHANNEL_ID`, `TWITCH_CHANNELS`, `TWITCH_CLIENT_ID` and `TWITCH_CLIENT_SECRET`; with no channel set it stays off.

## Game news

With `GAME_NEWS_CHANNEL_ID` set, the bot checks the official Dune: Awakening announcements on Steam every 30 minutes and posts each new one once. Announcements older than three days are never posted. It needs `DATABASE_URL`.

## Holiday giveaway series

`/giveaway series prizes:… starts:…` schedules one day-long giveaway per prize, a day apart. Separate 2 to 12 prizes with semicolons. Each has one winner and no entry rules. Staff can end or cancel any of them with `/giveaway end`.

## Community awards

`/award list` shows the awards, your vote and, once voting has closed, the winners. `/award vote` casts or changes your vote. The awards are the same ones as on the dashboard, where administrators open and close them. It needs the dashboard connection.

## Mentor threads

`/mentor question:…` opens a thread in the current text channel for the question. Set `MENTOR_ROLE_ID` to ping your experienced players.

## Jobs board

`/job list|post|take|done|release|cancel` uses the same board as the dashboard's Jobs page.

## Anniversaries

With `ANNIVERSARY_DATE` and the hall of fame channel set, the bot posts a yearly celebration.

## Builds, loans, tournaments and clips

`/build list` and `/build show` read shared builds. `/loan` records Solari lent between members (nothing is moved). `/tournament` handles signups and brackets, with staff actions for configured staff roles. `/clip` shares video links and votes. All four need the dashboard connection.

`/achievements` also lists your dungeon runs and specialization levels from the game when the dashboard has the game database connected and your character is linked. Only you see your in-game figures.

`/unwrapped` shows your own year privately: dungeon records, Solari rank and level change from the dashboard. It needs a linked character.

## Guild roster posts

Set `GUILD_ROSTER_CHANNEL_ID` and the bot keeps one message per in-game guild in that channel, listing character names with officers (⭐) first. It checks every 30 minutes and edits only its own roster messages. Use a channel only the bot posts in, because it looks for its messages among the last 100.
