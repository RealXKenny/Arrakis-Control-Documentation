# Leaderboards, bank and market

## Leaderboard command

`/leaderboard solaris` shows the wealthiest Dune players. A player's total is their banked Solari Credit (`GET /api/players/{playerId}/currency`, the row labelled "Solari Credit"), plus the Solaris coins they carry (`GET /api/players/{playerId}/solaris-coin`), plus the Solaris coins stored at the bases they own (`GET /api/players/{playerId}/bases?access=owner`, then `GET /api/bases/{baseId}/inventory`; co-owned bases count only for their owner); each row shows the total and the split. A player whose bases cannot be read is counted as unavailable rather than shown short. The bot pages the Dune Console player directory (`GET /api/players`, up to 2,000 players; each row's id is `actor_id`) and reads both balances per player with bounded concurrency, since the Console has no bulk balance endpoint. A directory whose rows carry no usable id is reported as an error instead of an empty ranking.

`/leaderboard friends` ranks only the players you follow with `/friends`, by the same Solari total, and only you see the answer.

`/leaderboard rival player:<name>` compares your linked character with another player on Solaris, playtime and PvP kills: both ranks and who is ahead. Only you see the answer.

`/leaderboard playtime` ranks every character in the player directory by total time played (`total_playtime_seconds`, the same value `/profile` shows), cached for five minutes.

`/leaderboard pvp` ranks players by PvP kills from the Console's recorded combat history (`GET /api/players/combat?leaderboardLimit=all`, the same source as the PvP line on `/profile`), then by fewest deaths, and shows each player's deaths and K/D ratio. Deaths count only deaths to other players; storms, sandworms and self-inflicted deaths are left out, and players with no PvP kill or death are not listed. It is cached for one minute. A Console that does not record combat yet gets a short notice instead of an empty board.

`/leaderboard ice` ranks players by Processed Ice (the game 1.6.0 item currency): what they carry (`GET /api/players/{playerId}/processed-ice`, the same number `/profile` shows) plus what is stored in the bases they own (`GET /api/players/{playerId}/bases?access=owner`, then `GET /api/bases/{baseId}/inventory`; co-owned bases count only for their owner). Each row shows the total and the carried / in bases split. A Console that cannot read Processed Ice gets a short notice instead of an empty board.

`/leaderboard builders` ranks the top base builders by building pieces (`piece_count`) across the bases each player owns, from the same `bases?access=owner` reply, then by placed objects (`placeable_count`: machines, storage, furniture); each row also shows how many bases they own. Only players who own a base are listed, and a base counts for its owner only. Both boards come from one shared crawl of the player directory, cached for five minutes.

`/leaderboard dungeons` shows the fastest run for every dungeon and difficulty from `GET /api/dungeons/leaderboard` (the same source as the dashboard's dungeon leaderboard): dungeon, difficulty, best time, party and how many runs were counted, cached for five minutes. Only character names are shown.

With `DASHBOARD_URL` and `DASHBOARD_API_TOKEN` set, `/leaderboard solaris`, `dungeons`, `pvp` and `playtime` (and their live posts) also show the dashboard's weekly race above the all-time board: the top three this week (most Solaris earned, most dungeon runs cleared, most PvP kills, or most time played), the prize for each place, and last week's winners with their prize and whether it was paid. The dashboard runs the races and pays the prizes (`SOLARIS_WEEKLY_PRIZES`, `DUNGEON_WEEKLY_PRIZES` in the game once the winner logs out; `PVP_WEEKLY_PRIZES`, `PLAYTIME_WEEKLY_PRIZES` into the winner's player bank, collected on the dashboard's PvP or Playtime page, so their status reads "in their bank" or "not collected yet"); the bot reads `GET /api/v1/bot/weekly-leaderboards`, cached for a minute. Without the dashboard the weekly section is simply left out.

`/leaderboard pvp` and the live PvP post also show the dashboard's guild wars scoreboard under the weekly race: the top five guilds this week by the PvP kills their members got (each member's kills and deaths count for the guild they are in at the time), with deaths, K/D and top fighter, the three biggest rivalries between guilds, and last week's top guilds. The dashboard keeps the scoreboard; the bot only shows it.

Solari balances are kept as decimal strings and sorted without precision loss. Both boards are shown ten per page with First, Previous, Next, and Last buttons. The optional one-based `page` argument sets the initial page. The ranking is cached process-locally for five minutes (simultaneous requests share one crawl), players whose balance cannot be read are counted as unavailable rather than ranked, and controls are bound to the requesting member and expire after 15 minutes. The output is public, and live Console behavior should be confirmed on a real server.

`/leaderboard solaris`, `playtime`, `pvp`, `ice` and `builders` take an optional `player:` name. The board opens on the page holding that character, with a line saying where they rank; part of a name works, and accents and capitals don't matter. `/leaderboard halloffame` shows the characters with the most weekly race wins and the last four weeks' winners, from the dashboard's hall of fame (needs `DASHBOARD_URL` and `DASHBOARD_API_TOKEN`).

Every board lists everyone ranked, ten to a page, with First, Previous, Next and Last buttons. The member who ran the command pages their reply in place; anyone else who presses a button, or anyone after the reply's 15-minute controls have lapsed, gets their own private copy at the page they asked for.

### Weekly race results post

Set `WEEKLY_RECAP_CHANNEL_ID` and, each time the dashboard closes a week of the Solaris, dungeon runs, PvP or playtime race (or the guild wars scoreboard), the bot posts that week's podium and prizes in the channel once, with the Translate button. It checks every 15 minutes and uses the channel's recent history as the record, so a restart never posts a week twice; a week without a winner isn't posted. `WEEKLY_RECAP_ROLE_ID` optionally pings a role with each post. It needs `DASHBOARD_URL` and `DASHBOARD_API_TOKEN`, and only shard 0 posts.

With dashboard 2.0.43 or later and its player bank switched on, the same channel also gets one **Weekly bank and bounties** post per week: how many deposits and withdrawals the bank had and about how many Solari they moved, the biggest single deposit and withdrawal, and how many bounties were claimed and paid. Amounts are rounded (such as 1.5M) and nobody is named. A week where nothing moved isn't posted, and nothing is posted while the bank is off.

### Monthly leaderboard recap

Set `MONTHLY_RECAP_CHANNEL_ID` (or pick **Monthly recap channel** on the dashboard's Discord bot page) and, on the first of each month (New York time), the bot posts last month's recap there once, with the Translate button:

- **Solaris, PvP and playtime:** the top three at the end of the month and the three biggest climbers, meaning those who gained the most Solari, kills or hours during the month, with how many places they moved up.
- **Dungeons:** how many dungeon runs were completed and the records set or beaten during the month.
- Links to the full Solaris, PvP, playtime and dungeon boards on the dashboard when `DASHBOARD_URL` is an `https` address, else a pointer to `/leaderboard`.

The game only reports all-time totals, so the bot keeps one snapshot of the boards per month in PostgreSQL (`bot_monthly_leaderboards`, created on start) and compares last month's snapshot with this month's. It checks every 15 minutes on shard 0 and takes the month's snapshot on its first check. If a board can't be read, it waits up to six hours into the month and then takes the snapshot without that board, which is then left out of the recaps that use it. The first recap comes a month after the setting is turned on, and a recap that starts mid-month says so in its "Counted from" line. A character whose Solari couldn't be read at the start of the month isn't listed as a climber, and a character new that month counts from zero for playtime and PvP. Each recap is posted once, even across restarts. It needs `DATABASE_URL`; the dashboard is only used for the links.

### Live leaderboard posts

Each board can have a post that the bot keeps up to date by editing it in place, in a channel of its own:

| Setting | Post |
|---|---|
| `LEADERBOARD_SOLARIS_CHANNEL_ID` | Solari leaderboard: this week's race with prizes and last week's winners, then the all-time top 10 with the banked, carried and base-stored split |
| `LEADERBOARD_DUNGEONS_CHANNEL_ID` | Dungeon records: this week's runs race, then the first ten records |
| `LEADERBOARD_PLAYTIME_CHANNEL_ID` | Playtime leaderboard: the ten characters with the most time played |
| `LEADERBOARD_PVP_CHANNEL_ID` | PvP leaderboard: the ten players with the most PvP kills, with deaths and K/D ratio |
| `LEADERBOARD_ICE_CHANNEL_ID` | Processed Ice leaderboard: the ten players with the most Processed Ice, carried plus stored in the bases they own |
| `LEADERBOARD_BUILDERS_CHANNEL_ID` | Top base builders: the ten players with the most building pieces across the bases they own, with base and placed-object counts |

Every post shows the first page and, when a board has more than ten entries, Previous, Next and Last buttons. Those open a private copy of the full board for the member who pressed them, at the page they asked for, with its own page buttons, so everyone ranked can be seen without one member's paging moving the shared post. A board whose channel is empty is off, and two boards may share a channel. They use the same data as `/leaderboard`. The bot checks every `LEADERBOARD_REFRESH_MINUTES` (1 to 60, default 2) and edits a post only when what it shows changed; the post's "Updated" time is the last change. The all-time Solari and playtime boards are re-read from the Console at most every five minutes (their shared caches), and the weekly races follow the dashboard feed, which re-reads online players every 30 seconds. Moving a board to another channel leaves its old post behind for you to delete. Posts carry the Translate button, never mention anyone, and need `DATABASE_URL` like every persistent panel, plus View Channel, Read Message History, Send Messages, Attach Files and Embed Links in each channel. A board that cannot be read keeps its last post and retries on the next check. Only shard 0 publishes, the owner panel refresh re-publishes them, and a wrong setting turns only this feature off, with a warning in the console.

## CHOAM market command

Users can run `/market` to browse active CHOAM Exchange sell orders grouped by item and grade. Results show each item's lowest asking price, total stock, listing count, and a recommended listing price calculated from the Market Bot's saved buyback percentage. The interactive panel provides an All Categories/category menu and First, Previous, Next, and Last page buttons. Optional `search`, `category`, `seller`, and `page` arguments set the initial view; `seller` defaults to all sellers. Controls are bound to the requesting member and expire after 15 minutes.

The command reads `GET /api/exchange/items` through the configured Dune Console API key and never changes exchange rows. Ensure that key is permitted to read the exchange endpoint. If the game database does not support the exchange schema, the command reports the capability as unavailable.

## Trade rates panel

Set `TRADE_RATES_CHANNEL_ID` and the bot keeps one live post there: the CHOAM Exchange right now (active listings, how many come from players, different items for sale and the Market Bot's buyback rate) and the ten most listed items with their lowest ask, stock, listings and buyback price, plus how to price-check anything else with `/market` and `/market-history`. It reads the same Console routes as `/market` (`GET /api/exchange/items` sorted by listing count, `/api/exchange/stats` and `/api/exchange/market`), GETs only, every `TRADE_RATES_REFRESH_MINUTES` (5 to 120, default 15) on shard 0, and edits the post only when what it shows changed; the post's "Updated" time is the last change. A failed item read keeps the last post; missing totals or buyback rate are simply left out. It never mentions anyone and needs `DATABASE_URL` like every persistent panel.

Each item's lowest ask shows how it moved since yesterday, such as **1,250 Solaris** ▲ 250 or ▼ 75, in Solari. Yesterday means the last reading of the previous day in Eastern time; an item that was not in yesterday's list, or whose price did not change, shows no arrow. The bot remembers each item and grade's daily lowest ask in `bot_trade_prices` (created on startup, eight days kept). If that table cannot be read the post still updates, just without arrows.

## Import Base panel

Set `BASE_IMPORT_PANEL_CHANNEL_ID` to publish a persistent **Import Base** panel. A member presses **Import Base**, uploads one `.json` file (a base download from the Console's Download base, or a base backup, 64 MiB at most) and gets a private answer. The bot only checks that the file is JSON from Discord's CDN and passes it to the dashboard (`POST /api/v1/bot/base-backups`); the dashboard rebuilds it from its learned pieces exactly like its **Base Backups** page and sends it to the member's own linked character. Storage boxes and other containers come back empty and no items are copied. The website and Discord share the limits: five tries a minute and three imports per member per day (New York time); an import the server did not confirm tells the member to check the in-game base backup tool before trying again. It needs `DASHBOARD_URL`, `DASHBOARD_API_TOKEN` (the dashboard's `BOT_API_TOKEN`) and dashboard 2.0.39 or later; with an older dashboard members are told it needs a newer one.

## Player bank

`/duel member amount` (3.0.1, dashboard 3.0.1) challenges another member to a coin flip, or to a dice throw with `game:Dice`, for equal stakes from your player banks. The challenge is public and ends after 5 minutes; only the challenged member can accept it, and either of the two can call it off. Nothing moves until it is accepted. Then the dashboard holds both stakes, draws the result and pays the winner, with no house cut; tied dice are thrown again. It needs the bank and Solaris play switched on, the casino's stake cap and daily limits apply, and a member taking a casino break cannot duel.

`/bank` gives members their dashboard player bank in Discord. It needs `DASHBOARD_URL` and `DASHBOARD_API_TOKEN` (the dashboard's `BOT_API_TOKEN`), and the dashboard must have the bank switched on (`BANK_ENABLED=true`, egg "Player Bank Enabled"); while it is off, members can still see what they stored but cannot take anything out. Every answer is private.

- `/bank balance` shows the member's stored Solaris, up to 15 stored items, their five newest transfers and a link to the dashboard's bank page.
- `/bank history [page]` lists the member's past deposits and withdrawals, ten to a page, from the newest 200 the dashboard keeps. Payments and trades are not part of this list. Needs dashboard 3.0.1.
- `/bank pay member amount [note]` sends Solaris from the member's bank to another linked member's bank. From the large-trade amount set on the dashboard (100,000 Solaris when none is set) the bot asks to confirm first. Both members get a receipt by DM.
- `/bank withdraw solaris amount` and `/bank withdraw item item [quantity]` move Solaris or an item from the bank to the member's linked character. The item option suggests the member's own stored items as they type. Withdrawals work only while the character is logged out, exactly as on the dashboard, and are waiting in the inventory at the next login. Deposits stay on the dashboard, where the member picks the backpack item.

The dashboard does all the work (`POST /api/v1/bot/bank`): the bot names only the member who ran the command, and the dashboard finds their character through the game link, checks it is offline, and moves the Solaris or item with the same rules as its own bank page (one record per transfer, never sent twice; a reply from the game server that cannot be confirmed waits for an administrator on the dashboard's Admin → Transfers page). Each `/bank withdraw` is keyed by its Discord interaction, so the bot never sends a second withdrawal for one command. The bank only answers on the dashboard's own Discord server (`DISCORD_GUILD_ID`) and refuses members whose dashboard access is restricted.

## Player trades (/trade)

`/trade` lets two members swap Solaris and items between their dashboard player banks (#68). These are the same trades as on the dashboard's Bank page, so a trade started in Discord can be answered or accepted on the website and the other way round. It needs `DASHBOARD_URL`, `DASHBOARD_API_TOKEN` and dashboard 2.1.1 with the bank switched on. Every answer is private.

1. The first member runs `/trade offer` with Solaris, an item from their bank (suggested as they type), or both. What they offer is held in their bank straight away, and they get a one-time code. With `partner:@member`, the bot also sends that member the code by DM; otherwise they share it themselves.
2. The other member runs `/trade answer code:<code>` with what they give in return. The bot first shows both sides; nothing leaves their bank until they press **Confirm** (valid for 10 minutes, and only for them). Confirming holds their side and DMs the first member with **Accept** and **Cancel trade** buttons.
3. The first member accepts that exact answer (a changed answer has to be accepted again), and both sides move into the other bank. Either side can cancel while the dashboard allows it, and everything goes back to its bank. Trades expire on their own if nobody finishes them.

`/trade list` shows the ten newest trades with their buttons. Discord offers one item per side; trades with several items are made on the dashboard. The dashboard does all the work (`POST /api/v1/bot/bank-trades`): escrow on both sides, the code, the revision check on every step and the per-member limits are the website's. The bot names only the member who acted, sends each `/trade offer` once (keyed by its Discord interaction) and DMs the other member only when the dashboard says the change is news for them. A closed DM is not an error. Trades only work on the dashboard's own Discord server (`DISCORD_GUILD_ID`) and not for members whose dashboard access is restricted.

## Your guild (/guild)

`/guild` shows a member's in-game guild at a glance (#69): the guild's name, faction and size, how many guildmates are online right now (with up to ten names), the guild bank balance, this week's guild wars standing and the next three scheduled guild operations with their sign-ups. The answer is private, because the bank and who is online are for guildmates only. It needs `DASHBOARD_URL`, `DASHBOARD_API_TOKEN` and dashboard 2.1.1.

Everything comes from the dashboard (`POST /api/v1/bot/guild-overview`), so Discord and the dashboard's Guild page always agree. The bot sends only the member who ran the command; the dashboard finds their guild from their linked character and checks the live roster before it shows anything about the guild. A part the dashboard cannot read right now says so, and the rest still shows. Members without a guild get a link to the guilds that are recruiting, and members who are not linked are pointed at the player link panel. The reply is in the member's language.

## Where am I (/whereami)

`/whereami` shows where your own character is on the map (#113): the nearest named place (a Hagga Basin or Polar Sink region, or "near" the closest one when you are between regions; the Deep Desert sector and whether it is PvP or PvE; Arrakeen or Harko Village), the map, the coordinates and a link to the dashboard's live map. The answer is always private. It needs `DASHBOARD_URL`, `DASHBOARD_API_TOKEN` and dashboard 2.1.1.

It only works for your own character, and only while you are online or for 15 minutes after you log out; later it says when your character went offline and shows no position. Everything comes from the dashboard (`GET /api/v1/bot/whereami`): the bot sends only the member who ran the command, and the dashboard finds the character from the game link, checks the link again after reading the game server, and answers only for the community's own server over an encrypted Console connection. The position is the one the game saves about once a minute, so it can be up to a minute behind while you move. Members can ask four times a minute. A place the live map does not show (a dungeon or instance) is said as such. Members who are not linked are pointed at the player link panel. The reply is in the member's language.

## Market price alerts (/market-watch)

`/market-watch` adds, lists and removes market price alerts from Discord (#74). They use the same watchlist as the dashboard's Market planner, so an alert set in Discord shows on the planner and one set on the planner shows in `/market-watch list`. Every answer is private. It needs `DASHBOARD_URL`, `DASHBOARD_API_TOKEN` and dashboard 2.1.1.

- `/market-watch add item:<item> [below] [above] [grade] [cooldown]` watches an item. Item names autocomplete from the CHOAM Exchange as you type (with grade and lowest price); pick one, because the dashboard only accepts an exact item and never guesses. Set `below`, `above` or both (whole Solaris); `cooldown` is the shortest time between two alerts for the item (15 minutes, 1 hour, 4 hours or 1 day; 1 hour by default). Adding an item you already watch changes its prices instead of adding it twice. The planner holds up to 20 watches.
- `/market-watch list` shows your watches, their alert prices and whether price DMs are on, with a link to the planner.
- `/market-watch remove watch:<watch>` stops watching one; your watches autocomplete as you type.

The bot stores nothing itself: it sends only the member who ran the command to `POST /api/v1/bot/market-watch`, and the dashboard edits that member's own planner with its usual revision check, so a change made on the website at the same moment is never overwritten. Prices are checked by the dashboard about every 10 minutes and alerts arrive as DMs through the reminders feed, following the planner's rules (one DM per crossing, the cooldown, and the opt-out on the planner or in `/notify`). The reply is in the member's language.

## Daily streak (/daily)

`/daily` shows a member's daily login streak and collects its Solaris rewards into their dashboard player bank (#72). It is the dashboard's own login streak, not a separate Discord count: a streak day runs from the 4:00 AM Eastern reboot to the next one, and a day counts when the member's linked character is seen in the game, so Discord and the dashboard's **Daily streak** tab always show the same number. It needs `DASHBOARD_URL`, `DASHBOARD_API_TOKEN` and dashboard 2.1.1. The answer is private.

The reply shows the current and best streak, whether today already counts (and when the streak day ends, or the time left to keep or start a streak), and what the next streak day pays. When the member is linked, the bank is open and earned days are waiting, `/daily` collects them straight away and says how much went into the bank. Each character and streak day pays once, whichever side collects it: the dashboard keeps the claim markers (`POST /api/v1/bot/streaks`), so running `/daily` twice, or collecting on the website as well, never pays twice. If the bank cannot hold the whole amount, the rest waits until the member withdraws some Solaris. While the bank is closed, the reply shows what is waiting instead. Members who are not linked are pointed at the player link panel. The reward ladder is set on the dashboard (`LOGIN_STREAK_REWARDS`).

## Season pass (/season)

`/season` shows a member's season pass from the dashboard (#134): the season's name and number, their level out of the level cap, their points toward the next level, the next reward, when the season ends, and every reward they have unlocked, each marked claimed, ready to claim on the dashboard, being delivered, being checked by staff, or no longer available. An **Open the season pass** button opens the full track on the dashboard, where rewards are claimed. It needs `DASHBOARD_URL`, `DASHBOARD_API_TOKEN` and dashboard 2.1.1, and the answer is private and in the member's language.

The dashboard owns the season, the points and every claim (`POST /api/v1/bot/season`); `/season` only reads them and never claims anything, and the dashboard's Portal shows the same summary in its **Season pass** card. Points are what the member's last visit to the season pass stored: the pass checks the newest progress when it is opened, so a member who has not opened it for a while can see fewer points in Discord, and the reply says so. Up to the 15 newest unlocked rewards are listed, with a count of the earlier ones. Before a season starts the reply shows when it begins; with no season at all it says so.

## Processed Ice buyback

With `ICE_BUYBACK_PRICE` and `GAME_DATABASE_URL` set, players sell Processed Ice on the in-game CHOAM exchange and the bot buys it. Once a minute, on shard 0, it buys every player listing that asks the price or less per unit, cheapest first (100 listings a sweep), and pays the asking price. The seller collects the Solari at the exchange ("Take Solari"), as with the RedBlink Console's market bot. Listings above the price stay up.

The Console's market bot never buys Processed Ice, so this is the bot's own purchase and the two can't collide. It works like the Console's: in one transaction it adds the seller's payment and removes the listing and its item. It writes to the game database and takes no backup first, so keep the server's scheduled backups on.

- `ICE_BUYBACK_PRICE`: most Solari per unit. Empty, `0` or `off` turns the buyback off.
- `GAME_DATABASE_URL`: the game server's PostgreSQL database, reachable from the bot. This is not `DATABASE_URL`.

No tables or columns are added. The database user needs these rights on the existing exchange tables:

```sql
GRANT USAGE ON SCHEMA dune TO ice_buyback;
GRANT SELECT, INSERT, UPDATE, DELETE ON dune.dune_exchange_orders, dune.dune_exchange_sell_orders TO ice_buyback;
GRANT INSERT ON dune.dune_exchange_fulfilled_orders TO ice_buyback;
GRANT SELECT, DELETE ON dune.items TO ice_buyback;
GRANT USAGE ON ALL SEQUENCES IN SCHEMA dune TO ice_buyback;
```

To use the dashboard's `arrakis_readonly` login, give the same grants to it instead of `ice_buyback`. Its default of read-only transactions can stay: the buyback asks for a writable one itself. That login can then change the exchange tables and delete items, so it is no longer read-only for anyone who has its password.

To test without changing anything, set the two settings in `.env`, then run `npm run build` and `npm run ice:dry-run`. It does every step and rolls it back. List a small stack first, or the write rights are not exercised.

Before choosing a price, check what Glacial Ice costs from vendors: it refines 1:1 into Processed Ice, so a price above that cost is free money. Purchases are written to the bot's log.

## Bounty board

`/bounty` gives members the dashboard's bounty board in Discord (dashboard 2.0.36 or later). It needs `DASHBOARD_URL` and `DASHBOARD_API_TOKEN` (the dashboard's `BOT_API_TOKEN`), and posting or collecting needs the dashboard's player bank switched on (`BANK_ENABLED=true`). Every answer is private.

- `/bounty board` shows the open bounties (highest first, up to 10), which ones have a recorded kill and who made it, and the member's own bounties.
- `/bounty post target amount` puts Solaris from the member's player bank on a player's character (at least 1,000). The target option suggests characters with recorded PvP history as the member types. The Solaris stay reserved in the poster's bank until the target is killed in PvP or the bounty runs out after 7 days and comes back.
- `/bounty cancel bounty` takes down one of the member's own open bounties and returns the Solaris. Once a kill is recorded only dashboard administrators can remove it.
- `/bounty collect` collects every bounty the member's linked character earned with a recorded PvP kill into their player bank, and says why any was refused.
- `/bounty mine` lists the member's own bounties: the running ones, then how the finished ones ended (collected, ran out, taken down by them or by staff), up to 15. Needs dashboard 3.0.1.

The dashboard does all the work (`POST /api/v1/bot/bounties`): it reads kills from the game's recorded PvP history every minute and applies Kenny's strict rules: nobody collects their own bounty, nobody in the target's guild collects one on them, and each hunter collects one kill of the same player per day. A refused claim puts the bounty back on the board. A recorded kill that is not collected within 24 hours goes back on the board too. Each `/bounty post` is keyed by its Discord interaction, so one command never posts two bounties. The poster gets a DM, in their language, when their bounty is collected, runs out or is taken down (`bounty` items in the reminders feed).

### Bounty claimed posts

With `MARKET_REPORT_CHANNEL_ID` set (dashboard 3.0.1), the bot posts a daily market report in that channel from 8:00 AM New York time (#124): up to five items whose lowest asking price rose the most and five that fell the most over the last 24 hours, among the most listed items. A day with nothing to report has no post.

With `GUILD_WARS_REPORT_CHANNEL_ID` set (dashboard 3.0.2), the bot posts last week's guild war result in that channel on Monday from 9:00 AM New York time (#119): the top three guilds with their kills and deaths, and up to three rivalries. A week without a winner has no post.

With `BOUNTY_CLAIMS_CHANNEL_ID` set, the bot posts every collected bounty in that channel (#73): who collected it, on whom and the reward, such as "**Paul** collected the **25,000 Solaris** bounty on **Feyd**.", with a link to the dashboard's bounty board. It uses character names only, as the public board does, and never names the poster or pings anyone. Empty or `off` turns the posts off; the channel can also be set on the dashboard's Discord bot page. The bot reads `GET /api/v1/bot/bounty-claims` (dashboard 2.1.1) once a minute on shard 0 and posts each bounty once, recorded in `bot_dashboard_notices` (so it needs `DATABASE_URL`). When the posts are first turned on, bounties collected in the previous 24 hours are posted too.

## Live bounty board

Set `BOUNTY_BOARD_CHANNEL_ID` and the bot keeps one message in that channel listing every active bounty: who to kill, the reward, who posted it and when it ends, with a button to the website. It checks every two minutes and edits the message only when something changed. Posters are named on this board, unlike the website and the "bounty claimed" posts. It needs `DASHBOARD_URL`, `DASHBOARD_API_TOKEN` and dashboard 3.0.3 or later.

