# What's new

Highlights of the latest releases. Every change is in the full release notes:
[dashboard](https://docs.crimson-skies.org/dashboard/changelog/dashboard) · [bot](https://docs.crimson-skies.org/dashboard/changelog/bot).

## Bot and dashboard 3.0.5

### For players

* **Sell Processed Ice.** List it on the in-game exchange and the bot buys it for Solari, when your server has the buyback turned on.
* **New bot artwork.** Every panel has its own picture.
* **Christmas trees** on the dashboard are fuller and back in the bottom right corner.

### For server owners

* The ice buyback is off until `ICE_BUYBACK_PRICE` and `GAME_DATABASE_URL` are set.

## Bot and dashboard 3.0.2

### For players

* **Jobs board.** Post contracts and crafting orders, or take one on, on the dashboard's Jobs page or with `/job`.
* **Builds, loans, tournaments and clips**, shared between the dashboard and Discord.
* **Christmas on the dashboard.** A countdown from December 1 and a gift to unwrap on December 25.
* **Your year and your week.** `/unwrapped` shows your year in review, and Your week lists what is coming up.

### For staff

* **Tickets on the dashboard.** Read, answer, claim and close support tickets under Moderation.
* **Guild tools.** Checklists, dues and activity, roster posts and a JSON export of your guild's records.

## Bot and dashboard 3.0.1

* A public **roadmap** and a **game database**.
* **Ticket tools** for staff, cross-channel spam protection, `/trivia`, `/lyrics` and a weekly hall of fame.
* Bank history, bounty lists and a daily market report.

## Bot and dashboard 3.0.0

* **A new look** for the dashboard, with a public front page you can reorder.
* `/temprole`, `/report-scam`, `/friends online`, `/duty` and saved staff answers.

## Bot and dashboard 2.1.1

### For players

* **Phone notifications on iPhone and iPad.** Device notifications now explain what to do when they can't be turned
  on yet: on iPhone and iPad, add the dashboard to your Home Screen from Safari and open it from the new icon (iOS or
  iPadOS 16.4 or later), and if notifications were refused, where to allow them again.
  [Device notifications](https://docs.crimson-skies.org/dashboard/features/notification-preferences#iphone-and-ipad-133)
* **Measure distances on the map.** On the Hagga Basin, Deep Desert and Polar Sink maps, open **Measure distance**
  and click along your way to see each leg, the total distance and a rough travel time on foot, by sandbike and by
  ornithopter. Copy the route as a link to share it, or clear it and start again.
  [Live map](https://docs.crimson-skies.org/dashboard/features/maps#measure-distance-and-plan-a-route-124)
* **Resource heatmap on the live maps.** In **Layers**, switch on a heatmap for spice fields, flour sand, ores and
  metals, scrap and wrecks, or plants and fibers to see where that resource has turned up over the last four weeks.
  Darker areas held it more often. Handy for planning a gathering run.
  [Live map](https://docs.crimson-skies.org/dashboard/features/maps#resource-heatmap-122)
* **Look back at past spice.** The Deep Desert's **Spice by sector** card has a **Wipe** picker. It still opens on
  the live fields; pick **This cycle so far** or an earlier wipe to see every field that bloomed in that cycle, sector
  by sector, richest first. The last eight wipes are kept.
  [Live map](https://docs.crimson-skies.org/dashboard/features/maps#spice-history-per-wipe-123)
* **Quiet hours that wait for you.** During your quiet hours, device notifications and optional Discord DMs now wait
  and arrive together when quiet hours end, in your own time zone. Tick the alert types that matter most under
  **Urgent during quiet hours** and those still reach you at once. See
  [Notification preferences](https://docs.crimson-skies.org/dashboard/features/notification-preferences#quiet-hours-131).
* **Bounty history.** Open bounties show the date they end, and your finished bounties are in one history list:
  who collected them, or when the Solaris came back to your bank after they ran out or you took them down. See
  [Bounty board](https://docs.crimson-skies.org/dashboard/features/bounties#expiry-and-history-127).
* **Crafting cost calculator.** Pick an item, enter what one takes, and see what the materials cost at today's
  lowest market prices next to buying the item outright. Prices that can't be read show as unknown, never as zero. See
  [Market planner](https://docs.crimson-skies.org/dashboard/features/market-planner#crafting-cost-142).
* **A tour of the dashboard.** The first time you open the dashboard after this update, a short guided tour shows the
  main areas: the Portal, your character, bases and vehicles, the bank, the live map, the market, guilds, chat and
  events, leaderboards, server status, notifications, search and themes. Everyone gets it once, including members who
  signed up long ago. Skip it at any time and replay it from your account menu with **Take the tour**.
  [First-visit tour](https://docs.crimson-skies.org/dashboard/features/first-visit-tour)
* **Download your bank history.** The Bank page and your guild bank have a **Download history** button that saves
  every deposit, withdrawal and trade between two days as a spreadsheet (CSV) file for your own records.
  [Bank](https://docs.crimson-skies.org/dashboard/features/bank#downloading-your-history-103)
* **A month of market prices.** Observed prices in the Market planner now show the lowest asking price of each of the
  last 30 days with a 7-day average line, and a summary of the low, high and change.
  [Market planner](https://docs.crimson-skies.org/dashboard/features/market-planner#30-day-price-history-105)
* **Look back at past race weeks.** Every weekly race (Solaris, dungeon runs, PvP and playtime) has a Past weeks
  card with a week picker going back half a year, showing each week's final top 10 and whether every prize was paid.
  [Weekly races](https://docs.crimson-skies.org/dashboard/features/weekly-races#past-weeks-117)
* **Share a spot on the map.** Drop a pin on Hagga Basin, the Deep Desert or the Polar Sink, add a note and copy a
  link that opens the same map and zoom with the pin shown. Pins last seven days and their author can remove them.
  [Maps](https://docs.crimson-skies.org/dashboard/features/maps#share-a-pin-with-a-note-102)
* **Webhooks push back on guessers.** The Ko-fi, GitHub release and Dune Docker webhooks now block an address for 15
  minutes after five refused requests, and staff get one alert per incident instead of one per request.
  [Incoming webhook limits](https://docs.crimson-skies.org/dashboard/security/webhook-limits)
* **Release notes in your language.** The Changelog page now shows each release in the language you picked for the
  dashboard, for both the dashboard and the bot. Every new release is translated into all twelve languages before it
  ships; older releases without a translation stay in English.
  [Public changelogs](https://docs.crimson-skies.org/dashboard/features/public-changelogs#translated-release-notes)
* **One Discord DM a day instead of many.** In your inbox's Discord DMs settings you can switch to a daily digest: one
  message at the hour you pick, in your time zone and language, listing your base upkeep, market, bounty and event
  alerts since the last one. Critical upkeep alerts still arrive right away.
  [Notification preferences](https://docs.crimson-skies.org/dashboard/features/notification-preferences#daily-digest-114)
* **One case for one incident.** Moderators can merge duplicate reports about the same incident into one case, and
  everyone who reported it sees the outcome on their reports page.
  [Moderator cases](https://docs.crimson-skies.org/dashboard/features/moderator-cases#merging-duplicate-reports-106)
* **Find a player on the live map.** A search box on the live map lists online players by name and jumps to the one
  you pick; **Follow** keeps their marker centred until you turn it off or they log out. Staff can find anyone online;
  guild members find each other once they turn on **Share my position with my guild** (it stays on for 12 hours).
  [Maps](https://docs.crimson-skies.org/dashboard/features/maps#find-a-player-and-follow-them-101)
* **The live map works from the keyboard.** Arrow keys pan, + and - zoom, Tab steps through the markers in view and
  Enter and Escape open and close their details.
  [Maps](https://docs.crimson-skies.org/dashboard/features/maps#keyboard-control-108)
* **Find a group in Discord.** `/lfg` posts a group for a dungeon, PvP, a Deep Desert trip or a spice run with the
  number of spots and an optional role ping. Members press **Join** or **Leave**, the post shows who is in, and it
  closes when the group is full or the time runs out.
  [Community features](https://docs.crimson-skies.org/bot/features/community#find-a-group-lfg)
* **Your events in your own calendar app.** The community calendar can give you a private feed link with the events
  you signed up for. Add it to Google Calendar, Outlook or Apple Calendar once and it stays up to date; you can make a
  new link or turn it off at any time.
  [My events calendar](https://docs.crimson-skies.org/dashboard/features/community-calendar#my-events-calendar-162)
* **Saved map layer sets.** Save the map layers you use together (say, resources and bases) under a name and switch
  to them with one click.
  [Saved layer sets](https://docs.crimson-skies.org/dashboard/features/maps#saved-layer-sets-144)
* **Incidents on the status page.** When something is down, the status page shows what staff know, updates as they
  learn more and keeps a history of past incidents.
  [Incidents](https://docs.crimson-skies.org/dashboard/features/service-monitoring#incidents-156)
* **Giveaway entry rules.** Some giveaways now say **Who can enter**: a linked character, a minimum server level or a
  role. If you don't qualify yet, the bot tells you privately which ones you're missing.
  [Giveaways](https://docs.crimson-skies.org/bot/features/community#giveaway-entry-rules-and-rerolls)
* **Squad voice rooms.** Join a squad channel such as Duo, Squad of 4 or Raid of 10 and you get your own room already
  limited to that many players. It closes when everyone leaves.
  [Squad room templates](https://docs.crimson-skies.org/bot/voice-rooms#squad-room-templates)
* **Choose your DMs.** `/notify` in Discord, or **Discord DMs** in the dashboard's notification settings, turns
  each kind of bot DM on or off: base upkeep, market and bounties, reminders, events and guild operations, and more.
  Both show the same switches, and every DM from the bot now has a **Notification settings** button.
  [Choose your DMs](https://docs.crimson-skies.org/bot/features/members#choose-your-dms-notify) ·
  [Discord DMs](https://docs.crimson-skies.org/dashboard/features/notification-preferences#discord-dms-85)
* **Auction house for bank items.** List an item from your vault with a minimum bid and a length of 1 hour to
  7 days. Each new bid must beat the last by 5%, and an outbid member gets their Solaris back at once. When the timer
  ends the winner gets the item and the seller the Solaris.
  [Auction house](https://docs.crimson-skies.org/dashboard/features/bank#auction-house-147)
* **Trade with other players from Discord.** `/trade offer` puts Solaris or an item from your bank on the table and
  gives you a code for the other player; they answer with `/trade answer` and press **Confirm**, and you accept from
  their DM or `/trade list`. Both sides stay in the banks until you both agree, and the same trades show on the
  dashboard's Bank page.
  [Player trades](https://docs.crimson-skies.org/bot/features/economy#player-trades-trade) ·
  [Trades from Discord](https://docs.crimson-skies.org/dashboard/features/bank#trades-from-discord-68)
* **Your guild at a glance.** `/guild` shows which guildmates are online, the guild bank balance, this week's guild
  wars standing and your next guild operations, privately and in your language. It matches the dashboard's Guild page.
  [Your guild](https://docs.crimson-skies.org/bot/features/economy#your-guild-guild) ·
  [From Discord](https://docs.crimson-skies.org/dashboard/features/guilds#from-discord-guild-69)
* **Saved playlists.** Save the music queue as a named playlist with `/music playlist save` and play it again later,
  up to 10 each. Every playlist has a short share code anyone in the server can play.
  [Saved playlists](https://docs.crimson-skies.org/bot/music#saved-playlists)
* **Vote to skip a song.** In the music lounge, anyone listening can vote to skip a song they didn't request with
  `/music skip` or the **Skip** button; it skips once half of the listeners agree. Servers can also name a DJ role that
  controls every song.
  [DJ role and vote skip](https://docs.crimson-skies.org/bot/music#dj-role-and-vote-skip)
* **The chatbot knows the server rules.** Ask the bot about this server's rules, settings or rates and it answers
  from the current rule book and live settings first, quoting each rule word for word with its number. A rule changed
  on the dashboard is used within five minutes.
  [Server rules and settings first](https://docs.crimson-skies.org/bot/chatbot#server-rules-and-settings-first)
* **Descriptions for every bot image.** Every picture the bot posts now has alt text for screen readers, and charts
  and maps include their numbers: the players-online chart its peak and average, spice maps their fields and sectors,
  and `/server usage` its latest and peak values.
  [Image descriptions](https://docs.crimson-skies.org/bot/features/panels#image-descriptions)
* **Readable Discord messages in game.** Messages relayed from Discord to game chat now show custom emoji as `:name:`,
  mentions by name instead of an ID, short links and plain text without formatting marks. A picture or sticker posted
  without text shows up in game as `[image]` or `[sticker: name]`.
  [Discord ↔ game chat](https://docs.crimson-skies.org/bot/rabbitmq-discord)
* **Market price alerts from Discord.** `/market-watch add` gets you a DM when an item's lowest asking price reaches
  yours, with item names suggested as you type. The alerts are your dashboard Market planner watchlist, so ones you set
  in Discord show on the planner and the other way round; `/market-watch list` and `remove` manage them.
  [Market price alerts](https://docs.crimson-skies.org/bot/features/economy#market-price-alerts-market-watch) ·
  [Watchlist from Discord](https://docs.crimson-skies.org/dashboard/features/market-planner#watchlist-from-discord-market-watch-74)
* **Daily streak from Discord.** `/daily` shows your login streak, the same one as on the dashboard's Daily streak
  tab, and collects the Solaris you have earned into your bank in one go. Each streak day pays once, whether you
  collect it in Discord or on the website.
  [Daily streak](https://docs.crimson-skies.org/bot/features/economy#daily-streak-daily) ·
  [From Discord](https://docs.crimson-skies.org/dashboard/features/login-streaks#from-discord-daily-72)
* **Welcome DM for new members.** New members get a private message in their language with buttons to link their
  character, pick roles and open the Start here guide. One button turns it off for that account for good.
  [Welcome DM](https://docs.crimson-skies.org/bot/features/members#welcome-dm)
* **Guild leaderboards.** The Guilds page has a **Leaderboard** tab ranking guilds by their members' Solaris, PvP,
  playtime and dungeon runs this week, plus all-time dungeon runs. Every guild also has its own page with its standing.
  [Guild leaderboards](https://docs.crimson-skies.org/dashboard/features/guild-leaderboards)
* **Player chart in `/server status`.** The status card shows players online per hour over the last seven days, the
  week's peak and the three busiest times of day in your own time zone.
  [Server status player chart](https://docs.crimson-skies.org/bot/features/game-world#server-status-player-chart)
* **Storm, wipe and reboot warnings in game chat.** The storm, Deep Desert wipe and reboot warnings now also appear in
  game chat, at the same times as the Discord pings.
  [Game chat warnings](https://docs.crimson-skies.org/bot/features/game-world#game-chat-warnings)
* **Casino daily limits.** Set how many Solaris you may stake in the casino each day. Lowering it works at once;
  raising or removing it waits 24 hours. A break you take from the casino now also keeps you away from the poker
  tables. [Responsible play](https://docs.crimson-skies.org/dashboard/features/solaris-exchange#responsible-play)
* **Faster Portal.** The Portal page loads less code before it shows, so it opens sooner, most of all on phones.
  [First-load JavaScript](https://docs.crimson-skies.org/dashboard/features/portal-widgets#first-load-javascript-137)
* **Base storage meter fixed.** A base's storage on your character page showed 0 of 0 when the server reported
  storage per container. It now adds the containers up.
  [Base upkeep](https://docs.crimson-skies.org/dashboard/features/base-upkeep)
* **New sign-in alerts.** When your account signs in on a browser it has not used before, your inbox shows the
  device, time and rough location, and links straight to that sign-in so you can end it if it was not you.
  [New sign-in alerts](https://docs.crimson-skies.org/dashboard/features/sessions#new-sign-in-alerts-139)
* **Leaderboards read better with screen readers.** Every leaderboard row is read with its rank and name together,
  and the dungeon records say how they are sorted and announce it when you change the order.
  [Dungeon leaderboard](https://docs.crimson-skies.org/dashboard/features/dungeon-leaderboard#what-the-page-shows)
* **High-contrast theme.** Pick **High contrast** in the Appearance studio for black surfaces, white text and borders,
  solid panels with nothing behind the text, and a large yellow focus ring. Every page passes the contrast check with
  it on. [High contrast](https://docs.crimson-skies.org/dashboard/features/appearance#high-contrast-134)
* **Lighter map images.** The Deep Desert map now downloads as about 1.8 MB instead of 23.5 MB in browsers that
  show AVIF, the Arrakeen and Harko Village maps are a quarter to a third of their old size, and map images stay in your browser
  between visits until a release changes them.
  [Lighter map images](https://docs.crimson-skies.org/dashboard/features/maps#lighter-map-images-136)

### For staff and guild leaders

* **Passkeys for staff checks.** Staff with two-step verification can add a passkey (fingerprint, face, phone or
  security key) under **Passkeys for staff checks** on the Signed-in devices page, then choose **Use a passkey**
  whenever a staff page asks to confirm it is you. The authenticator code still works as the fallback.
  [Administrators](https://docs.crimson-skies.org/dashboard/administration/administrators#passkeys-138)
* **Guild chat channels.** Each in-game guild can get a private Discord channel that only its linked members can see.
  The guild's game chat shows there and members can answer from Discord. Staff turn it on with
  `GUILD_CHAT_CHANNELS=on` alongside guild roles. See
  [Guild chat channels](https://docs.crimson-skies.org/bot/rabbitmq-discord#guild-chat-channels).
* **Ticket transcripts on the dashboard.** When a ticket closes, its transcript goes to the dashboard and the archive
  post gets a **View transcript** button instead of a text file. Only the member who opened the ticket and staff can
  read it, and it is removed after the server's retention period (`TICKET_TRANSCRIPT_RETENTION_DAYS`, 365 days by
  default). See [Ticket transcripts](https://docs.crimson-skies.org/dashboard/features/ticket-transcripts).
* **Ticket teams and answer timers.** Each ticket type (Account & Linking, Technical Support, Report a Player and the
  rest) can have its own staff role. That role sees those tickets and is the only one pinged when one opens. Set a
  wait time and any ticket nobody has answered by then is flagged once in a staff channel, with how long it waited.
  See [Ticket category staff roles and answer timers](https://docs.crimson-skies.org/bot/features/support-and-moderation#ticket-category-staff-roles-and-answer-timers).
* **New account review.** Set a minimum account age and members whose Discord account is newer are held with a
  limited role when they join. They get a DM explaining the wait, and staff get a card with **Approve** and **Kick**
  buttons; the card shows who decided, or that the member left. Off by default.
  [New account review](https://docs.crimson-skies.org/bot/features/support-and-moderation#new-account-review)
* **Raid mode.** `/moderation raid action:on` turns on slowmode, pauses invites and holds new members for review in one
  command; `action:admit` lets members in one by one and `action:off` puts everything back, even after a restart.
  [Raid mode](https://docs.crimson-skies.org/bot/features/support-and-moderation#raid-mode)
* **Guild roles.** With `GUILD_ROLES=on`, linked members get a Discord role for their in-game guild, created, renamed
  and removed by the bot as guilds change. `/roles guilds` turns it on or off for the server, sets the smallest guild
  that gets a role and updates now. Only roles the bot made are touched.
  [Guild roles](https://docs.crimson-skies.org/bot/features/members#guild-roles)
* **Faction roles.** With `FACTION_ROLES=on`, linked members get an Atreides or Harkonnen role for the House they have
  more reputation with, the same rule as the faction bar, and it follows them when their reputation tips the other
  way. Members can hide theirs with `/factions role:`, and staff manage it with `/roles factions`.
  [Faction roles](https://docs.crimson-skies.org/bot/features/members#faction-roles)
* **Bounty claimed posts.** Set `BOUNTY_CLAIMS_CHANNEL_ID` (or pick the channel on the dashboard's Discord bot page)
  and the bot posts every collected bounty there: who collected it, on whom and the reward. Character names only;
  the poster is never named and nobody is pinged.
  [Bounty claimed posts](https://docs.crimson-skies.org/bot/features/economy#bounty-claimed-posts)
* **Guild bank daily limits.** Guild leaders can cap what each member may take from the guild bank per day. A
  withdrawal past the limit becomes a request another manager must approve, nobody can approve their own, and the log
  shows who approved each one.
  [Bank](https://docs.crimson-skies.org/dashboard/features/bank#daily-withdrawal-limits-and-officer-approval-104)
* **Guild savings goals.** The guild Leader and ranks with the guild bank permission can name what the guild is saving
  for, such as a new base, with a target and an optional deadline. Every member sees a progress bar from the guild's
  Solaris and the days left. A goal never holds or blocks Solaris.
  [Bank](https://docs.crimson-skies.org/dashboard/features/bank#savings-goal-129)
* **Guild events on everyone's calendar.** When scheduling an operation, tick **Guild event** and every member of the
  guild sees it on the community calendar and in their personal calendar feed without signing up. If the guild has
  Discord reminders on, the reminders go to every member too.
  [Guilds](https://docs.crimson-skies.org/dashboard/features/guilds#guild-events-on-the-calendar-128)
* **Guild war seasons.** The PvP leaderboard has a **Guild war seasons** tab that adds each month's guild wars weeks
  into one season: standings by kills with weeks won, the top fighters, the biggest rivalries, and each week's winner
  with the biggest climb and fall. Past seasons stay on the tab for three years.
  [Guild wars scoreboard](https://docs.crimson-skies.org/dashboard/features/guild-wars#seasons-130)
* **A tab bar on phones.** On a phone, a bar along the bottom of the screen takes you to the Portal, the live map,
  the bank and your inbox in one tap, and **Menu** opens everything else. It stays clear of the gesture bar or home
  indicator, and tablets and computers keep the usual navigation.
  [Dashboard](https://docs.crimson-skies.org/dashboard/features/dashboard#phone-tab-bar-132)
* **Weekly casino jackpot.** When the server turns it on, every finished casino round adds a small share of its
  wager, paid by the house, to a weekly jackpot and gives you a ticket. When the week ends one ticket is drawn and the
  whole pot goes into that player's bank. The casino page shows the pot and your tickets.
  [Solaris Exchange](https://docs.crimson-skies.org/dashboard/features/solaris-exchange#weekly-community-jackpot-126)
* **Warning points.** `/moderation warn` gives a member 1 to 10 points. Reaching set totals within 30 days times them
  out automatically (by default 3 points: an hour, 5: a day, 8: a week). `/moderation warnings` shows a member's
  history and `/moderation unwarn` takes a warning back. Warnings also show on the member's history on the dashboard.
  [Warning points](https://docs.crimson-skies.org/bot/features/support-and-moderation#warning-points)
* **AutoMod in one command.** `/moderation automod` creates or updates the bot's AutoMod rules right away, including a
  new rule against scam links that pretend to be Discord or Steam, and can post every blocked message with the member
  to a staff channel.
  [Discord AutoMod rules](https://docs.crimson-skies.org/bot/features/support-and-moderation#discord-automod-rules)
* **Guild officers and rank permissions.** Guild leaders can now choose what Officers and Members may manage on
  **My guild → Settings → Rank permissions**: the guild bank, projects, recruits (applications, applicant chat and
  onboarding) and guild events. Every guild tool checks the member's current in-game rank before acting. The defaults
  match what each rank could do before, so nobody's access changes until the leader changes it.
  [Guilds](https://docs.crimson-skies.org/dashboard/features/guilds)
* **Application inbox moved.** Anyone allowed to handle recruits finds applications on the **Onboarding** tab instead
  of Settings. [Guild recruitment](https://docs.crimson-skies.org/dashboard/features/guild-recruitment)
* **Tested on Firefox and Safari.** The dashboard's browser tests now run on Firefox and Safari (WebKit) as well as
  Chrome, so a page that breaks in one of them is caught before release.
* **Audit log filters and export.** Filter the audit log by action, person, outcome and dates, share the filtered view
  as a link, and download it as CSV (administrators) or JSON (owner). Every download is itself logged.
  [Staff tools](https://docs.crimson-skies.org/dashboard/administration/staff)
* **Fairer giveaway rerolls.** `/giveaway start` takes entry rules, and `/giveaway reroll winner:` swaps out just one
  winner while the others keep their win. Every reroll is logged with who ran it.
  [Giveaway entry rules and rerolls](https://docs.crimson-skies.org/bot/features/community#giveaway-entry-rules-and-rerolls)
* **Squad room templates.** `/voice templates` turns a voice channel into a template with a name and player limit; the
  voice panel lists them for members.
  [Squad room templates](https://docs.crimson-skies.org/bot/voice-rooms#squad-room-templates)
* **Redis memory alerts.** The Redis card on the status page turns **Degraded** when Redis passes 80% of its memory
  limit, and the database page shows the five key groups that grew the most in the last week.
  [Redis memory alerts](https://docs.crimson-skies.org/dashboard/features/service-monitoring#redis-memory-alerts-158)
* **Bot metrics.** The status page shows how many commands the bot ran and how many failed in each of the last 24
  hours, with guilds, members and gateway latency, and `/api/metrics` exports the same numbers to Prometheus.
  [Bot metrics for monitoring](https://docs.crimson-skies.org/bot/features/owner-controls#bot-metrics-for-monitoring)
* **Bot settings history with undo.** The Bot page's Settings tab lists the last 50 module and setting changes with
  who made them, and **Undo** puts a change back when nobody changed it since. `GAME_CHAT_WARNINGS` on the bot picks
  which game chat warnings are sent.
  [Settings history and undo](https://docs.crimson-skies.org/dashboard/features/bot-control#settings-history-and-undo-153)
* **Scheduled Discord announcements.** The Bot page's Announcements tab has an optional **Post at** time (one minute
  to 30 days ahead). Waiting posts are listed with their status and can be cancelled until they go out.
  [Scheduled announcements](https://docs.crimson-skies.org/dashboard/features/bot-control#scheduled-announcements-152)
* **Economy overview.** The new Economy page (`/admin/economy`) shows the Solari characters hold in game, and how much
  the dashboard added (prizes, rewards, casino payouts) and removed (casino stakes) each day over the last 30 days,
  next to bank, casino and bounty movements.
  [Economy overview](https://docs.crimson-skies.org/dashboard/features/economy-overview)
* **Staff pages in your language.** The moderator, administrator and owner pages now show their headings, buttons,
  tabs, table headers and labels in your dashboard language, like the member pages. Longer explanations are still in
  English. [Languages](https://docs.crimson-skies.org/dashboard/features/languages#what-is-translated)

## Bot and dashboard 2.1.0

A reliability release that follows the December 15 game chat outage, when Discord messages stopped reaching the game.

* **Chat persona restore after a server wipe.** If a wipe removes the chat bridge's persona from the game database,
  game chat still reaches Discord but Discord messages stop showing in game. The RabbitMQ guide now explains how to
  spot that and has a script that restores the persona with its original IDs.
  [Persona missing after a server wipe](https://docs.crimson-skies.org/bot/rabbitmq-discord#persona-missing-after-a-server-wipe)
* **Live Chat says why Discord messages are missing.** When the bot and dashboard share one persona and
  `CHAT_DISCORD_BOT_FUNCOM_ID` is not set, the dashboard now counts those messages as unverified relays and logs which
  setting fixes it, instead of treating them as its own echoes. [Live chat](https://docs.crimson-skies.org/dashboard/features/live-chat)
* **Node.js 22 or newer.** The dashboard now declares it, so the automatic updater won't install this release on an
  older Node.js. The egg's standard Node.js 22 image is unaffected.

## Mid-December 2026: bot 2.0.34 and dashboard 2.0.46

### For players

* **Season pass redesigned.** The season pass now reads like a battle pass: a level badge, a reward track with a
  node for every level and a **Jump to your level** button. **Claim All** no longer leaves a reward marked as ready,
  and season progress sync works for veteran characters and behind Cloudflare.
  [Community seasons](https://docs.crimson-skies.org/dashboard/features/community-seasons)
* **Holiday bonus week.** Weekly race prizes are doubled from December 28 to January 3, and winners of the last eight
  weeks stay on the new **Hall of fame** tab. [Hall of fame](https://docs.crimson-skies.org/dashboard/features/hall-of-fame)
* **Public player cards.** Share your character at a private link from the **Privacy** centre, now with an optional
  **Ko-fi supporter** badge. [Player cards](https://docs.crimson-skies.org/dashboard/features/player-cards)
* **Server config page.** `/server-config` shows the game server's settings as members may see them.
  [Server config](https://docs.crimson-skies.org/dashboard/features/server-config)
* **Translate button on announcements.** Press **Translate** under a bot announcement for a private copy in your
  own Discord language.
* **Advent and New Year.** A DM on December 24 before the last advent door opens (you can turn it off under the
  calendar), and fireworks over the Portal at midnight on New Year's Eve.
* **Rounder, calmer dashboard.** Rounded progress bars and live map controls, softer shadows that follow your theme,
  and placeholder cards instead of "Loading…" text.

### For staff and owners

* **Rule book.** Edit the community rules under **Admin → Rule book**, with version history and an optional change
  notice. The bot rebuilds the rules post in Discord within about 15 seconds.
  [Rule book](https://docs.crimson-skies.org/dashboard/features/rule-book) · [Rules post](https://docs.crimson-skies.org/bot/features/panels#community-rules-post)
* **Prize amounts.** Set each weekly race's prizes under **Admin → Prizes**; changes start with the race's next week.
  [Weekly races](https://docs.crimson-skies.org/dashboard/features/weekly-races)
* **Better announcements.** Up to five link buttons under a dashboard announcement, plus the Translate button.
  [Discord bot page](https://docs.crimson-skies.org/dashboard/features/bot-control)
* **Pause history.** The Discord bot page lists the last 50 pauses and resumes, and **Service status** shows paused
  bot features to members.
* **Scheduled giveaways and expiring sticky notes.** `/giveaway start starts:` and `/sticky set ends:`.
  [Giveaways](https://docs.crimson-skies.org/bot/features/community#giveaways)
* **`/moderation unban`.** Lifts the Discord ban and the linked character's game ban together.
* **Offline and back-online alerts.** A DM when a watched Discord account goes offline, and another when it comes
  back. [Offline alerts](https://docs.crimson-skies.org/bot/features/game-world#offline-alerts)
* **Ko-fi supporter role.** Supporters who paid publicly with Discord connected get a role, which they can remove
  themselves. [Ko-fi supporter role](https://docs.crimson-skies.org/bot/features/panels#ko-fi-supporter-role)
* **More alerts and panels.** A storm countdown stat counter, quiet hours for spice alerts, price arrows on the trade
  rates panel, bank and bounty totals in the weekly recap, and tags on patch notes threads.
* **Database CSV export.** Download the open Redis value or page of PostgreSQL rows under **Owner → Database**.
* **Roadmap by month.** Roadmap items show their planned month, with quarter tiles and a **Target month** filter.
  [Roadmap](https://docs.crimson-skies.org/dashboard/features/roadmap)
* **Player bank go-live.** The bank's go-live checklist and record. [Bank go-live](https://docs.crimson-skies.org/dashboard/deployment/bank-go-live)

## Early December 2026: bot 2.0.31 and dashboard 2.0.40

### For players

* **Player bank, trades and guild bank.** Store Solaris and items off your character, trade with other players with a
  one-time code and share a guild vault. In Discord: `/bank balance` and `/bank withdraw`.
  [Player bank](https://docs.crimson-skies.org/dashboard/features/bank)
* **Bounty board.** Put Solaris on another player; whoever kills them in PvP collects it. `/bounty` in Discord, or the
  **Bounties** tab of the PvP leaderboard. [Bounty board](https://docs.crimson-skies.org/dashboard/features/bounties)
* **Weekly PvP and playtime races, guild wars and login streaks.** New weekly races with prizes, a guild-vs-guild
  scoreboard and daily streaks that pay Solaris. [Weekly races](https://docs.crimson-skies.org/dashboard/features/weekly-races)
* **Spice, reboot and storm alerts.** Spice field pings with a map of the Deep Desert, warnings before each daily
  reboot and the Tuesday wipe, and storm cards with a countdown. [Alerts](https://docs.crimson-skies.org/bot/features/game-world)
* **Market history.** `/market-history` shows how an item's lowest price moved over five days.
* **Player reports.** Report a cheater or griefer from the ticket panel or a member's **Apps** menu.
* **Live map.** Sandworm trails, smooth worm movement, spice by sector and a reboot countdown.
* **Automatic verification.** No more captcha: you get the member role when you join.

### For staff and owners

* **Discord bot page.** Pause bot modules, refresh panels, post announcements, change the bot's channels and roles
  and restart it from **Admin → Discord bot**. [Discord bot page](https://docs.crimson-skies.org/dashboard/features/bot-control)
* **Owner database viewer.** Browse the bot's PostgreSQL and the dashboard's Redis, read-only, under
  **Owner → Database**. [Database viewer](https://docs.crimson-skies.org/dashboard/administration/database-viewer)
* **Ko-fi.** A **Support me** button on the dashboard and thank-you posts in Discord for every supporter.
  [Ko-fi donations](https://docs.crimson-skies.org/dashboard/features/kofi-donations)
* **Terms of Service and Privacy Policy** at `/terms` and `/privacy-policy`, covering both apps.
  [Legal pages](https://docs.crimson-skies.org/dashboard/features/legal-pages)
* **New panels.** Server settings, trade rates, donations, an Import Base button, a live player list and stat counter
  channels. [Panels](https://docs.crimson-skies.org/bot/features/panels)
* **`/sticky` and `/roles`.** Keep a note at the bottom of a channel, and build the role panel from Discord.
  [Members and roles](https://docs.crimson-skies.org/bot/features/members)
* **Bans reach the game.** `/moderation ban` also bans the member's linked character on the game server.
* **Bot release notes go live by themselves.** A bot release now shows on the dashboard's changelog and in Discord
  within minutes, without a dashboard update.
