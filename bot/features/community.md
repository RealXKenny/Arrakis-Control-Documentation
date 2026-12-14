# Voice, music, events and fun

## Join-to-create voice rooms

Configure `DATABASE_URL`, restart the bot, then run `/voice setup join:<voice channel> category:<category> panel:<text channel>` with **Manage Server** permission. Members joining the trigger receive a personal voice room; controls work only for the creator while inside their own room. Ownership and setup survive restarts, and empty rooms are automatically removed.

See the [voice-room setup and control guide](../voice-rooms.md) for permissions, commands, panel controls, and recovery behavior.

## Lavalink music lounge

Set `DATABASE_URL` and the optional `LAVALINK_URL`, `LAVALINK_PASSWORD`, and music channel values from `.env.example` to enable a permanent music voice channel. `MUSIC_IDLE_PLAYLIST_URL` plays a separate waiting-music album whenever the request queue is empty; member requests take priority immediately and the idle rotation is never persisted as a user's song. When a member leaves the music voice channel, their playing and queued requests are removed while other members' songs remain. The bot accepts Spotify, Apple Music, Deezer and traditional song links, and ranks searches for clean title/artist matches. The supplied LavaSrc profile searches Spotify metadata, mirrors playback through SoundCloud, and uses quality-focused encoding and buffering settings. The public panel and grouped `/music` commands provide queue controls, player-style progress and lyrics; queue checkpoints persist in PostgreSQL for restart recovery. See the [music setup guide](../music.md).

## Poker Activity

`/poker` opens Arrakis Hold'em, a play-money Texas Hold'em table for up to four players that runs as a Discord Activity inside the channel. A player without a second person can add AI opponents from the table. Chips have no value and are never Solari. The game is served by the Arrakis Control Dashboard; the bot only asks Discord to launch it, so the bot needs no new configuration or open ports. Setup is in [guides/poker.md](../poker.md).

## Giveaways

Staff (Manage Server, or any configured staff role) run giveaways with `/giveaway start prize: duration: [winners:] [channel:]`. The bot posts the prize, the end time, the host and an entry count with an **Enter** button; pressing it again leaves the giveaway. When time is up (checked every 30 seconds, by the shard that holds the server) the bot draws the winners at random, marks the post as ended and replies to it pinging the winners and the host. `/giveaway end id:` ends one early, `/giveaway reroll id:` draws one more winner who hasn't won it yet, and `/giveaway list` shows the running ones. A server can run up to 25 at once, from 1 minute to 60 days long, with 1 to 20 winners. Giveaways need `DATABASE_URL`; the `bot_giveaways` and `bot_giveaway_entries` tables are created on startup (no numbered migration, so a rollback still starts). Entry counts on the post update within 30 seconds.

## Community event attendance

Community events on the dashboard (2.0.36 or later) can pay each attendee a Solaris reward into their player bank. Staff confirm who attended; signing up alone is never paid.

- **Roll call from voice.** While everyone is in the event voice channel, a staff member (any configured staff role) runs `/server event-attendance`. It uses the voice channel they are in, or the one picked with `channel`, and the event that started most recently (within the last day, or starting within 30 minutes), or the one named with `event` (its id from the dashboard link). The bot sends who is in the channel (people only, at most 200) to the dashboard's `POST /api/v1/bot/events/attendance`, which re-checks the staff member's dashboard tier (moderator or higher) with Discord and marks every signed-up member in the channel present. The private answer has counts only: marked now, already marked, not signed up, attended and paid so far, the reward per attendee and a link to the event's attendance list. Running it again later in the event only adds newcomers.
- **Paying is on the dashboard.** An administrator reviews the list on **Admin → Events** and presses **Pay attendees**. Nothing is paid from Discord.
- **Reward DMs.** Each paid attendee gets a DM through the dashboard reminders feed (`event-payout` items, below) in their language, saying how many Solaris reached their bank.

