# More features

## Dashboard links in chatbot answers

With `DASHBOARD_URL` set, a chatbot answer about the market, bank, casino, achievements, map, guilds, events, vehicles or bases ends with a link to that dashboard page. Answers in game chat have no link.

## PvP kill feed

With `PVP_FEED_CHANNEL_ID` set, the bot checks the Console's combat records every minute and posts who defeated whom. The Console reads deaths about every 30 seconds, so a kill appears within a couple of minutes. Kills older than ten minutes are never posted. It needs `DATABASE_URL`.

## Patch notes in the chatbot

The chatbot reads the three newest patch notes from Funcom's site, at most every six hours, and answers questions about them with a short extract and the article's link.

## Server queue

`/server queue` shows how many players are online against the server's slots (`SERVER_MAX_PLAYERS`, default 60) and says when it is full. The game does not publish a queue length, so none is shown.

## New Year countdown

With `NEW_YEAR_CHANNEL_ID` set, the bot posts the days left to the New Year once a day from December 26, at or after noon Eastern, and a greeting just after midnight New York time on January 1. It needs `DATABASE_URL`.

## Sound presets

`/music sound` changes how the music sounds: Normal, Bass boost, Clear highs, Nightcore, Slowed or 8D. It follows the same rules as `/music volume`, and returns to Normal when the bot restarts.

## Weekly AutoMod summary

With `AUTOMOD_SUMMARY_CHANNEL_ID` set to a private staff channel, the bot posts what AutoMod blocked, flagged and timed out in the last seven days, every Monday at or after 9:00 Eastern. It lists the most triggered rules and channels and members caught more than once, never the message text. It needs `DATABASE_URL` and View Audit Log.

## Moderation report

`/moderation report` totals cases by kind and by moderator for this year, a chosen year, or with `period` the last 7 or 30 days. Only you see it.

## Twitch announcements

The bot posts in one channel when a listed Twitch channel goes live: the streamer, the game, the title and the link. It checks every three minutes, posts each stream once and mentions nobody. Set `TWITCH_ANNOUNCE_CHANNEL_ID`, `TWITCH_CHANNELS`, `TWITCH_CLIENT_ID` and `TWITCH_CLIENT_SECRET`; with no channel set it stays off.
