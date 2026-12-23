# Command reference

Every slash command the bot registers, generated from the bot's own command definitions (bot 3.0.1). Options in `[brackets]` are optional. Commands marked with a permission are hidden from members without it unless the server changes that in **Server Settings → Integrations**; the bot checks access again when a command runs.

{% hint style="info" %}
Most member commands answer privately. Commands that read the dashboard (`/bank`, `/bounty`, `/market-history`, `/leaderboard`, `/roadmap`, `/changelog`) need `DASHBOARD_URL` and `DASHBOARD_API_TOKEN`. Owner commands only run for members with the `OWNER_ROLE_ID` role, whatever Discord shows.
{% endhint %}

How each feature behind these commands works is in the [feature reference](features/features/); a member cheat sheet is in the game guides under **Every member command**.

## Community

### /giveaway

Run a giveaway: members press Enter and the bot draws the winners. Needs **Manage Server** by default.

| Command            | Options                                                                                                  | What it does                                                                        |
| ------------------ | -------------------------------------------------------------------------------------------------------- | ----------------------------------------------------------------------------------- |
| `/giveaway start`  | `prize` `duration` `[winners]` `[channel]` `[starts]` `[require_linked]` `[min_level]` `[required_role]` | Start a giveaway in this channel or another one.                                    |
| `/giveaway end`    | `id`                                                                                                     | End a giveaway now and draw its winners, or cancel one that hasn't been posted yet. |
| `/giveaway reroll` | `id` `[winner]`                                                                                          | Replace one winner of an ended giveaway, or draw one more winner.                   |
| `/giveaway list`   | –                                                                                                        | See the giveaways that are running.                                                 |

### /remind

Set yourself a reminder, see your reminders, or cancel one.

| Command          | Options                 | What it does                                         |
| ---------------- | ----------------------- | ---------------------------------------------------- |
| `/remind me`     | `in` `what` `[private]` | Get a ping here (or a direct message) after a delay. |
| `/remind list`   | –                       | See the reminders you have waiting.                  |
| `/remind clear`  | –                       | Cancel all of your waiting reminders.                |
| `/remind cancel` | `id`                    | Cancel one of your reminders.                        |

### /voice

Create and manage temporary voice rooms.

| Command            | Options                                   | What it does                                                          |
| ------------------ | ----------------------------------------- | --------------------------------------------------------------------- |
| `/voice setup`     | `join` `category` `panel`                 | Configure join-to-create rooms (Manage Server required).              |
| `/voice panel`     | –                                         | Restore the voice control panel (Manage Server required).             |
| `/voice disable`   | –                                         | Stop new rooms; existing rooms keep working (Manage Server required). |
| `/voice templates` | `action` `[channel]` `[name]` `[players]` | Add, remove or list squad room templates (Manage Server required).    |
| `/voice rename`    | `name`                                    | Rename the room you own and are currently in.                         |
| `/voice limit`     | `users`                                   | Set your room's user limit.                                           |
| `/voice lock`      | –                                         | Prevent new members from joining your room.                           |
| `/voice unlock`    | –                                         | Restore your room's original join permissions.                        |
| `/voice hide`      | –                                         | Hide your room from other members.                                    |
| `/voice show`      | –                                         | Restore your room's original visibility.                              |
| `/voice delete`    | –                                         | Delete the room you own and disconnect its members.                   |
| `/voice permit`    | `member`                                  | Allow a member to see and join your room.                             |
| `/voice reject`    | `member`                                  | Deny a member access and disconnect them from your room.              |
| `/voice kick`      | `member`                                  | Disconnect a member currently in your room.                           |

### /level

View community levels and message activity.

| Command                 | Options                          | What it does                                                |
| ----------------------- | -------------------------------- | ----------------------------------------------------------- |
| `/level rank`           | `[member]`                       | View your community level or another member's level.        |
| `/level card`           | `color`                          | Choose the color of your rank card.                         |
| `/level leaderboard`    | –                                | View the server's top community levels.                     |
| `/level event schedule` | `duration-minutes` `[starts-at]` | Schedule a double-XP window now or at an ISO date and time. |
| `/level event status`   | –                                | Show the scheduled or active double-XP event.               |
| `/level event stop`     | –                                | Cancel the scheduled or active double-XP event.             |
| `/level roles status`   | –                                | Show every configured level role and its required level.    |

### /achievements

View your community achievements or another member's progress.

| Command         | Options    | What it does                                                   |
| --------------- | ---------- | -------------------------------------------------------------- |
| `/achievements` | `[member]` | View your community achievements or another member's progress. |

### /chat

Talk to the Arrakis Control chatbot, teach it answers, or manage what it learned.

| Command         | Options               | What it does                                                                      |
| --------------- | --------------------- | --------------------------------------------------------------------------------- |
| `/chat ask`     | `message` `[private]` | Ask the chatbot anything about the server, your level, storms and more.           |
| `/chat teach`   | `question` `answer`   | Staff: teach the chatbot an answer to a question.                                 |
| `/chat forget`  | `answer`              | Staff: remove an answer the chatbot was taught.                                   |
| `/chat taught`  | –                     | Staff: list the answers the chatbot was taught.                                   |
| `/chat learned` | `[search]`            | Staff: see what the chatbot learned from chat.                                    |
| `/chat unlearn` | `answer`              | Staff: remove something the chatbot learned from chat.                            |
| `/chat purge`   | `confirm`             | Staff: forget everything the chatbot learned from chat (taught answers stay).     |
| `/chat mood`    | –                     | See how the chatbot is feeling.                                                   |
| `/chat optout`  | –                     | Stop the chatbot learning from your messages and forget what it learned from you. |
| `/chat optin`   | –                     | Let the chatbot learn from your messages again.                                   |

### /suggestions

Suggestion forum assistant: summaries, similar posts, statuses and features.

| Command                      | Options                           | What it does                                                                |
| ---------------------------- | --------------------------------- | --------------------------------------------------------------------------- |
| `/suggestions similar`       | `[post]`                          | Find suggestions that read like this post.                                  |
| `/suggestions summary`       | `[post]` `[public]`               | Summarize the discussion in a suggestion post.                              |
| `/suggestions status`        | `status` `[post]` `[note]`        | Staff: set a suggestion's status and notify the suggester.                  |
| `/suggestions panel`         | `[post]`                          | Staff: post or refresh the assistant panel in a suggestion post.            |
| `/suggestions feature start` | `name` `[keywords]` `[reference]` | Start a feature and pick the matching suggestions to move to Working on it. |
| `/suggestions feature link`  | `feature` `[post]`                | Link one more suggestion to a feature in progress.                          |
| `/suggestions feature done`  | `feature` `[reference]` `[note]`  | Mark a feature as added and update every linked suggestion.                 |
| `/suggestions feature list`  | –                                 | List features and how many suggestions each covers.                         |

### /music

Music requests, playback and controls.

| Command                  | Options    | What it does                                                           |
| ------------------------ | ---------- | ---------------------------------------------------------------------- |
| `/music play`            | `query`    | Request a song or playlist in the music lounge.                        |
| `/music queue`           | –          | Show the current song and upcoming requests.                           |
| `/music now`             | –          | Show the current song and artwork.                                     |
| `/music skip`            | –          | Skip your song, or vote to skip someone else's.                        |
| `/music pause`           | –          | Pause your currently playing song.                                     |
| `/music resume`          | –          | Resume your currently playing song.                                    |
| `/music volume`          | `level`    | Set the volume while your song is playing.                             |
| `/music stop`            | –          | Clear requests and return to waiting music (Owner or DJ role).         |
| `/music clear`           | –          | Clear upcoming songs (Owner or DJ role).                               |
| `/music panel`           | –          | Publish or refresh the music controls (Manage Server).                 |
| `/music playlist save`   | `name`     | Save the current song and queue as a playlist (up to 10).              |
| `/music playlist play`   | `playlist` | Queue one of your playlists, or a shared one by its code.              |
| `/music playlist list`   | –          | Show your playlists and their share codes.                             |
| `/music playlist delete` | `name`     | Delete one of your playlists.                                          |
| `/music playlist import` | `link`     | Queue a Spotify, YouTube or other playlist or album (up to 200 songs). |

### /roles

Choose which roles members can pick on the role panel. Needs **Manage Roles** by default.

| Command           | Options                                  | What it does                                                                               |
| ----------------- | ---------------------------------------- | ------------------------------------------------------------------------------------------ |
| `/roles add`      | `role` `group` `[emoji]` `[description]` | Put a role on the role panel, or change its group, emoji or description.                   |
| `/roles remove`   | `role`                                   | Take a role off the role panel. Members keep it until they change their roles.             |
| `/roles list`     | –                                        | See every role on the role panel and any that can't be shown.                              |
| `/roles refresh`  | –                                        | Rebuild the role panel post now.                                                           |
| `/roles guilds`   | `action` `[min-members]`                 | Give linked members a role for their in-game guild, or turn that off.                      |
| `/roles factions` | `action`                                 | Give linked members an Atreides or Harkonnen role from their reputation, or turn that off. |

### /sticky

Keep a note at the bottom of a channel that moves down as members chat. Needs **Manage Messages** by default.

| Command           | Options                                          | What it does                                                                       |
| ----------------- | ------------------------------------------------ | ---------------------------------------------------------------------------------- |
| `/sticky set`     | `channel` `[preset]` `[text]` `[after]` `[ends]` | Add or change a channel's sticky note, from a ready-made text or your own.         |
| `/sticky remove`  | `channel`                                        | Remove a channel's sticky note and delete its message.                             |
| `/sticky setup`   | –                                                | Add the ready-made sticky note to every channel named like a preset that has none. |
| `/sticky list`    | –                                                | See every channel with a sticky note.                                              |
| `/sticky refresh` | `channel`                                        | Move a channel's sticky note to the bottom now.                                    |

### /advent

See today's advent calendar door and the free in-game gifts you can claim.

| Command   | Options | What it does                                                               |
| --------- | ------- | -------------------------------------------------------------------------- |
| `/advent` | –       | See today's advent calendar door and the free in-game gifts you can claim. |

### /poker

Open a play-money Texas Hold'em table as a Discord Activity.

| Command  | Options | What it does                                                 |
| -------- | ------- | ------------------------------------------------------------ |
| `/poker` | –       | Open a play-money Texas Hold'em table as a Discord Activity. |

### /lfg

Find a group for a dungeon, PvP or a Deep Desert trip.

| Command | Options                                                                      | What it does                                           |
| ------- | ---------------------------------------------------------------------------- | ------------------------------------------------------ |
| `/lfg`  | `[template]` `[activity]` `[spots]` `[title]` `[ping]` `[open-for]` `[note]` | Find a group for a dungeon, PvP or a Deep Desert trip. |

### /notify

Choose which DMs the bot sends you: upkeep, market, reminders, events and more.

| Command   | Options | What it does                                                                    |
| --------- | ------- | ------------------------------------------------------------------------------- |
| `/notify` | –       | Choose which DMs the bot sends you: upkeep, market, reminders, events and more. |

The panel also has a menu that snoozes one kind for a week. The same menu wakes it early.

### /language

Choose the language Arrakis Control answers you in, here and on the dashboard.

| Command     | Options      | What it does                                                                   |
| ----------- | ------------ | ------------------------------------------------------------------------------ |
| `/language` | `[language]` | Choose the language Arrakis Control answers you in, here and on the dashboard. |

### /poll

Run a community poll: members vote once, and results show in Discord and on the dashboard. Needs **Manage Server** by default.

| Command         | Options                                              | What it does                                 |
| --------------- | ---------------------------------------------------- | -------------------------------------------- |
| `/poll create`  | `question` `answers` `duration` `[role]` `[channel]` | Start a poll in this channel or another one. |
| `/poll end`     | `id`                                                 | Close a poll now and post its result.        |
| `/poll results` | `id`                                                 | See a poll's votes so far, privately.        |
| `/poll list`    | –                                                    | See the polls that are running.              |

### /guild

See your guild at a glance: who is online, the guild bank, operations and guild wars.

| Command  | Options | What it does                                                                          |
| -------- | ------- | ------------------------------------------------------------------------------------- |
| `/guild` | –       | See your guild at a glance: who is online, the guild bank, operations and guild wars. |

### /friends

Follow friends and get a DM when they log into the game.

| Command           | Options  | What it does                                                  |
| ----------------- | -------- | ------------------------------------------------------------- |
| `/friends add`    | `player` | Follow a player and get a DM when they log in (up to 20).     |
| `/friends remove` | `player` | Stop following a player.                                      |
| `/friends list`   | –        | Show the players you follow.                                  |
| `/friends online` | –        | See which of the players you follow are in game now.          |
| `/friends alerts` | `state`  | Pause or resume all friend alerts without unfollowing anyone. |
| `/friends hide`   | –        | Stop others from following your linked character.             |
| `/friends show`   | –        | Let others follow your linked character again.                |

### /gifts

A secret holiday gift exchange. The bot only matches members; what they give each other is up to them.

| Command | Options | What it does |
| --- | --- | --- |
| `/gifts join` | `wishlist` (optional) | Join, or change your wishlist. |
| `/gifts leave` | | Leave before the draw. |
| `/gifts status` | | Whether you joined, and who you are giving to. |
| `/gifts draw` | | Manage Server: match everyone and DM each member their person. Needs at least 3. |
| `/gifts reset` | | Manage Server: clear the exchange. |

### /crowd-alerts

Get a DM when the game server becomes quiet enough to join, or busy.

| Command               | Options   | What it does                                         |
| --------------------- | --------- | ---------------------------------------------------- |
| `/crowd-alerts quiet` | `players` | Get a DM when this many players or fewer are online. |
| `/crowd-alerts busy`  | `players` | Get a DM when this many players or more are online.  |
| `/crowd-alerts show`  | –         | Show your server alerts.                             |
| `/crowd-alerts off`   | `[which]` | Turn your server alerts off.                         |

### /report-scam

Privately tell staff about a scam message someone sent you.

| Command        | Options            | What it does                                                |
| -------------- | ------------------ | ----------------------------------------------------------- |
| `/report-scam` | `sender` `message` | Privately tell staff about a scam message someone sent you. |

### /lyrics

Read the lyrics of the song playing now.

| Command   | Options | What it does                             |
| --------- | ------- | ---------------------------------------- |
| `/lyrics` | –       | Read the lyrics of the song playing now. |

### /trivia

Test what you know about Dune with one question.

| Command   | Options | What it does                                     |
| --------- | ------- | ------------------------------------------------ |
| `/trivia` | –       | Test what you know about Dune with one question. |

## Economy and trading

### /bank

See your player bank and its history, take Solaris or items out, or pay a member.

| Command                  | Options                    | What it does                                                            |
| ------------------------ | -------------------------- | ----------------------------------------------------------------------- |
| `/bank balance`          | –                          | See your stored Solaris, items and recent transfers.                    |
| `/bank history`          | `[page]`                   | See your past deposits and withdrawals.                                 |
| `/bank pay`              | `member` `amount` `[note]` | Send Solaris from your bank to another linked member.                   |
| `/bank withdraw solaris` | `amount`                   | Move Solaris from your bank to your character while you are logged out. |
| `/bank withdraw item`    | `item` `[quantity]`        | Move an item from your bank to your character while you are logged out. |

### /trade

Trade Solaris and items with another player, held safely in both banks until you both agree.

| Command         | Options                                       | What it does                                                                 |
| --------------- | --------------------------------------------- | ---------------------------------------------------------------------------- |
| `/trade offer`  | `[solaris]` `[item]` `[quantity]` `[partner]` | Offer Solaris or an item from your bank and get a code for the other player. |
| `/trade answer` | `code` `[solaris]` `[item]` `[quantity]`      | Answer a trade code with what you give in return, then confirm.              |
| `/trade list`   | –                                             | See your recent trades and accept or cancel them.                            |

### /duel

Challenge a member to a coin flip or dice throw for Solaris.

| Command | Options                    | What it does                                                 |
| ------- | -------------------------- | ------------------------------------------------------------ |
| `/duel` | `member` `amount` `[game]` | Challenge a member to a coin flip or dice throw for Solaris. |

### /daily

See your daily login streak and collect its Solaris rewards into your bank.

| Command  | Options | What it does                                                                |
| -------- | ------- | --------------------------------------------------------------------------- |
| `/daily` | –       | See your daily login streak and collect its Solaris rewards into your bank. |

### /season

See your season pass level, points and next reward, and which rewards you have claimed.

| Command   | Options | What it does                                                                            |
| --------- | ------- | --------------------------------------------------------------------------------------- |
| `/season` | –       | See your season pass level, points and next reward, and which rewards you have claimed. |

### /bounty

Put Solaris on another player's head, or collect a bounty you earned in PvP.

| Command           | Options           | What it does                                                                   |
| ----------------- | ----------------- | ------------------------------------------------------------------------------ |
| `/bounty board`   | –                 | See the open bounties and your own.                                            |
| `/bounty mine`    | –                 | See the bounties you posted and how they ended.                                |
| `/bounty post`    | `target` `amount` | Put Solaris from your bank on a player; whoever kills them in PvP collects it. |
| `/bounty cancel`  | `bounty`          | Take down one of your open bounties and get the Solaris back.                  |
| `/bounty collect` | –                 | Collect every bounty you earned with a PvP kill into your bank.                |

### /leaderboard

Server leaderboards: the wealthiest players and the fastest dungeon runs.

| Command                   | Options             | What it does                                                                   |
| ------------------------- | ------------------- | ------------------------------------------------------------------------------ |
| `/leaderboard solaris`    | `[page]` `[player]` | The wealthiest players: banked Solari, coins carried and coins in their bases. |
| `/leaderboard dungeons`   | `[page]`            | The fastest run for every dungeon and difficulty.                              |
| `/leaderboard playtime`   | `[page]` `[player]` | The players with the most time in game.                                        |
| `/leaderboard pvp`        | `[page]` `[player]` | The players with the most PvP kills, with their deaths and K/D ratio.          |
| `/leaderboard ice`        | `[page]` `[player]` | The players with the most Processed Ice, carried and in their bases.           |
| `/leaderboard builders`   | `[page]` `[player]` | The top base builders: most building pieces across the bases they own.         |
| `/leaderboard halloffame` | –                   | Past weekly race winners and the most weekly wins.                             |

### /market

Browse active CHOAM Exchange sell orders and lowest asking prices.

| Command   | Options                                     | What it does                                                       |
| --------- | ------------------------------------------- | ------------------------------------------------------------------ |
| `/market` | `[search]` `[category]` `[seller]` `[page]` | Browse active CHOAM Exchange sell orders and lowest asking prices. |

### /market-history

See how an item's lowest market price moved over the last five days.

| Command           | Options                     | What it does                                                         |
| ----------------- | --------------------------- | -------------------------------------------------------------------- |
| `/market-history` | `item` `[grade]` `[public]` | See how an item's lowest market price moved over the last five days. |

### /market-watch

Get a DM when a market item's price reaches yours, using your dashboard market planner watchlist.

| Command                | Options                                           | What it does                                                          |
| ---------------------- | ------------------------------------------------- | --------------------------------------------------------------------- |
| `/market-watch add`    | `item` `[below]` `[above]` `[grade]` `[cooldown]` | Watch a market item and get a DM when its lowest price reaches yours. |
| `/market-watch list`   | –                                                 | Show the market items you are watching.                               |
| `/market-watch remove` | `watch`                                           | Stop watching a market item.                                          |

## Game and server info

### /dune

Quick Dune: Awakening reference: vehicles, regions, storms, spice, water and more.

| Command | Options             | What it does                                                                       |
| ------- | ------------------- | ---------------------------------------------------------------------------------- |
| `/dune` | `topic` `[private]` | Quick Dune: Awakening reference: vehicles, regions, storms, spice, water and more. |

### /base

See your bases' water, generator fuel and how long they last.

| Command | Options               | What it does                                                  |
| ------- | --------------------- | ------------------------------------------------------------- |
| `/base` | `[public]` `[alerts]` | See your bases' water, generator fuel and how long they last. |

### /whereami

See where your character is on the map, with the nearest named place.

| Command     | Options | What it does                                                          |
| ----------- | ------- | --------------------------------------------------------------------- |
| `/whereami` | –       | See where your character is on the map, with the nearest named place. |

### /factions

See how many players are Atreides, Harkonnen or neutral.

| Command     | Options              | What it does                                             |
| ----------- | -------------------- | -------------------------------------------------------- |
| `/factions` | `[private]` `[role]` | See how many players are Atreides, Harkonnen or neutral. |

### /storm

Show the Coriolis storm schedule and its stages.

| Command  | Options | What it does                                     |
| -------- | ------- | ------------------------------------------------ |
| `/storm` | –       | Show the Coriolis storm schedule and its stages. |

### /server-usage

View CPU, memory, network and disk resource graphs.

| Command         | Options                             | What it does                                        |
| --------------- | ----------------------------------- | --------------------------------------------------- |
| `/server-usage` | `server` `[period]` `[aggregation]` | View CPU, memory, network and disk resource graphs. |

### /changelog

Show the release notes of the bot or the dashboard.

| Command      | Options                 | What it does                                        |
| ------------ | ----------------------- | --------------------------------------------------- |
| `/changelog` | `[product]` `[version]` | Show the release notes of the bot or the dashboard. |

### /roadmap

See what's being built, tested and planned for the bot and the dashboard.

| Command    | Options    | What it does                                                              |
| ---------- | ---------- | ------------------------------------------------------------------------- |
| `/roadmap` | `[status]` | See what's being built, tested and planned for the bot and the dashboard. |

### /help

Browse the bot command directory.

| Command | Options                 | What it does                      |
| ------- | ----------------------- | --------------------------------- |
| `/help` | `[category]` `[search]` | Browse the bot command directory. |

## Staff and owner

### /moderation

Moderation commands and controls.

| Command                         | Options                                                                                       | What it does                                                                |
| ------------------------------- | --------------------------------------------------------------------------------------------- | --------------------------------------------------------------------------- |
| `/moderation ban`               | `user` `[reason]`                                                                             | Ban a member from the server.                                               |
| `/moderation unban`             | `user` `[reason]`                                                                             | Unban a member, and lift their linked character's game ban.                 |
| `/moderation kick`              | `user` `[reason]`                                                                             | Kick a member from the server.                                              |
| `/moderation timeout`           | `user` `minutes` `[reason]`                                                                   | Timeout a member.                                                           |
| `/moderation case`              | `number`                                                                                      | Look up a moderation case by its number.                                    |
| `/moderation cases`             | `user`                                                                                        | See a member's moderation cases, newest first.                              |
| `/moderation evidence`          | `number` `note`                                                                               | Attach a note or a link to a moderation case.                               |
| `/moderation report`            | `[year]`                                                                                      | Count a year's moderation cases by kind.                                    |
| `/moderation purge`             | `amount`                                                                                      | Delete recent messages from this channel.                                   |
| `/moderation warn`              | `user` `reason` `[points]`                                                                    | Warn a member. Warning points add up and time the member out at set totals. |
| `/moderation warnings`          | `user`                                                                                        | See a member's warnings and the points that count right now.                |
| `/moderation unwarn`            | `warning`                                                                                     | Remove a warning so its points stop counting.                               |
| `/moderation automod`           | `[action]` `[alert-channel]`                                                                  | Set up AutoMod rules against scam links, mass mentions and invite spam.     |
| `/moderation raid`              | `action` `[slowmode]` `[pause-invites]` `[hold-joins]` `[review-channel]` `[member]` `[held]` | Raid mode: slowmode, paused invites and new members held for review.        |
| `/moderation slowmode-schedule` | `action` `[channel]` `[seconds]` `[start]` `[end]` `[days]` `[time-zone]` `[id]`              | Turn slow mode on in a channel at set times, and off again at the end time. |
| `/moderation allowed-links`     | `action` `[channel]` `[sites]`                                                                | Choose which websites may be linked in a channel; other links are removed.  |
| `/moderation message-log`       | `[kind]` `[member]` `[channel]` `[from]` `[to]` `[page]`                                      | Search deleted and edited messages by member, channel and date.             |

### /player

Player commands and controls.

| Command                                     | Options                                                                                                       | What it does                            |
| ------------------------------------------- | ------------------------------------------------------------------------------------------------------------- | --------------------------------------- |
| `/player actions ban`                       | `player-id` `confirm` `[reason]`                                                                              | Persistently ban a player account.      |
| `/player actions kick`                      | `player-id` `confirm`                                                                                         | Kick a player from the game server.     |
| `/player actions ban-status`                | `player-id`                                                                                                   | Show persistent account-ban status.     |
| `/player actions repair-login-queue`        | `player-id`                                                                                                   | Repair a player's login queue state.    |
| `/player actions spawn-vehicle`             | `player-id` `vehicle-id` `template` `offset`                                                                  | Spawn a vehicle near a player.          |
| `/player actions teleport`                  | `player-id` `x` `y` `z` `yaw` `[online]` `[partition-id]`                                                     | Teleport a player to coordinates.       |
| `/player actions unban`                     | `player-id` `confirm`                                                                                         | Remove a persistent account ban.        |
| `/player bulk kick-all-online`              | `confirm` `confirmation`                                                                                      | Kick every online player.               |
| `/player list`                              | –                                                                                                             | Show online and offline Dune players.   |
| `/player profile`                           | –                                                                                                             | Show your linked Dune player profile.   |
| `/player equipment augment-item`            | `player-id` `item-id` `augments-json` `augment-quality` `confirmation`                                        | Apply augments to an inventory item.    |
| `/player equipment refuel-vehicle`          | `player-id` `vehicle-id` `confirmation`                                                                       | Refuel a player's vehicle.              |
| `/player equipment repair-gear`             | `player-id` `confirmation`                                                                                    | Repair all player equipment.            |
| `/player equipment repair-vehicle-decay`    | `player-id` `threshold-percent` `confirmation`                                                                | Repair vehicle decay above a threshold. |
| `/player inventory delete-item`             | `player-id` `confirm` `item-id`                                                                               | Delete an inventory item.               |
| `/player inventory modify-item`             | `player-id` `confirm` `item-id` `values-json`                                                                 | Modify inventory item values.           |
| `/player items add-xp`                      | `player-id` `amount`                                                                                          | Add character XP.                       |
| `/player items give-item-id`                | `player-id` `item-id` `quantity` `[durability]` `[quality]` `[grade]` `[augments-json]` `[augment-quality]`   | Give an item by template ID.            |
| `/player items give-item`                   | `player-id` `item-name` `quantity` `[durability]` `[quality]` `[grade]` `[augments-json]` `[augment-quality]` | Give an item by name.                   |
| `/player items give-items`                  | `player-id` `items-json` `[history-scope]` `[history-friendly]`                                               | Give multiple items from JSON.          |
| `/player items refill-water`                | `player-id` `[amount]`                                                                                        | Refill player hydration.                |
| `/player items set-skill-module`            | `player-id` `module` `level`                                                                                  | Set a skill module level.               |
| `/player items set-skill-points`            | `player-id` `points`                                                                                          | Set available skill points.             |
| `/player progression faction-reputation`    | `player-id` `faction-id` `amount` `confirmation`                                                              | Add faction reputation.                 |
| `/player progression add-currency`          | `player-id` `currency-id` `amount` `confirmation`                                                             | Add player currency.                    |
| `/player progression add-intel`             | `player-id` `amount` `confirmation`                                                                           | Add player intel.                       |
| `/player progression specialization-add-xp` | `player-id` `track-type` `amount` `confirmation`                                                              | Add specialization XP.                  |
| `/player progression assign-faction`        | `player-id` `faction-id` `confirmation`                                                                       | Assign Atreides, Harkonnen, or Neutral. |
| `/player progression journey-complete`      | `player-id` `node-id` `confirmation`                                                                          | Complete a journey node.                |
| `/player progression tutorial-complete`     | `player-id` `tutorial-id` `confirmation`                                                                      | Complete a tutorial.                    |
| `/player progression keystones-grant-all`   | `player-id` `confirmation`                                                                                    | Grant all specialization keystones.     |
| `/player progression specialization-max`    | `player-id` `track-type` `confirmation`                                                                       | Max out a specialization.               |
| `/player progression keystones-reset-all`   | `player-id` `confirm` `confirmation`                                                                          | Reset all specialization keystones.     |
| `/player progression journey-reset`         | `player-id` `confirm` `node-id` `confirmation`                                                                | Reset a journey node.                   |
| `/player progression specialization-reset`  | `player-id` `confirm` `track-type` `confirmation`                                                             | Reset a specialization.                 |
| `/player progression tutorial-reset`        | `player-id` `confirm` `tutorial-id` `confirmation`                                                            | Reset a tutorial.                       |
| `/player progression unlock-recipe`         | `player-id` `recipe-id` `confirmation`                                                                        | Unlock a crafting recipe.               |
| `/player progression unlock-research`       | `player-id` `item-key` `confirmation`                                                                         | Unlock a research item.                 |
| `/player reset clean-inventory`             | `player-id` `confirm`                                                                                         | Remove invalid inventory items.         |
| `/player reset reset-progression`           | `player-id` `confirm`                                                                                         | Reset a player's character level.       |
| `/player catalog`                           | `catalog` `[query]`                                                                                           | Search the bundled game reference data. |

### /server

Server commands and controls.

| Command                       | Options                                                                  | What it does                                                                        |
| ----------------------------- | ------------------------------------------------------------------------ | ----------------------------------------------------------------------------------- |
| `/server event-attendance`    | `[channel]` `[event]`                                                    | Mark the signed-up members in the event voice channel as attended.                  |
| `/server lfg-templates`       | `action` `[name]` `[activity]` `[spots]` `[title]` `[note]` `[open-for]` | Add, change or remove the ready-made groups members pick in /lfg.                   |
| `/server chat-relay`          | `action` `[channel]` `[map-chat]` `[proximity-chat]` `[to-game]`         | Choose which game chats each bridge channel shows and whether it sends to the game. |
| `/server broadcast`           | `action` `[message]`                                                     | Send one staff message to every game chat, or list recent broadcasts.               |
| `/server restart`             | `[immediate]`                                                            | Restart all Dune server services.                                                   |
| `/server start`               | –                                                                        | Start the Dune server.                                                              |
| `/server stop`                | –                                                                        | Stop the Dune server.                                                               |
| `/server cleanup-build-cache` | –                                                                        | Clean the Dune Docker build cache.                                                  |
| `/server cleanup-images`      | –                                                                        | Clean obsolete Dune Docker images.                                                  |
| `/server fix-network`         | –                                                                        | Fix the Dune server network binding.                                                |
| `/server vps`                 | –                                                                        | List your Advin VPS servers.                                                        |
| `/server status`              | –                                                                        | Show the current Dune server status.                                                |
| `/server restart-service`     | `service` `[immediate]`                                                  | Restart one Dune server service.                                                    |
| `/server services`            | –                                                                        | List Dune server services and their status.                                         |

### /backup

Backup commands and controls.

| Command                  | Options                                            | What it does                                                 |
| ------------------------ | -------------------------------------------------- | ------------------------------------------------------------ |
| `/backup list`           | –                                                  | Show available Dune server backups and auto-backup status.   |
| `/backup configure-auto` | `enabled` `time` `retention-days` `interval-hours` | Save automatic backup settings.                              |
| `/backup create`         | –                                                  | Create a new server backup.                                  |
| `/backup delete-all`     | `confirm`                                          | Delete every server backup.                                  |
| `/backup delete`         | `backup` `confirm`                                 | Delete one server backup.                                    |
| `/backup download`       | `backup`                                           | Download a server backup archive.                            |
| `/backup import`         | `backup` `metadata`                                | Import an external backup and its metadata.                  |
| `/backup restore`        | `backup` `confirm`                                 | Restore the server from a backup.                            |
| `/backup restore-system` | `backup` `[identity]` `[audit-log]`                | Preview an encrypted system backup restore, then confirm it. |

### /bot

Bot commands and controls.

| Command                     | Options     | What it does                                                       |
| --------------------------- | ----------- | ------------------------------------------------------------------ |
| `/bot reload`               | `area`      | Reload bot modules without restarting the process.                 |
| `/bot restore-member-posts` | `[confirm]` | Re-post missing welcome and goodbye cards, without pinging anyone. |
| `/bot info`                 | –           | View information about this bot.                                   |
| `/bot ping`                 | –           | Check the bot response time.                                       |
| `/bot userinfo`             | `[user]`    | Display information about a Discord member.                        |

### /update

Update commands and controls.

| Command                        | Options                                                                                                                             | What it does                            |
| ------------------------------ | ----------------------------------------------------------------------------------------------------------------------------------- | --------------------------------------- |
| `/update game apply`           | –                                                                                                                                   | Apply available Dune game updates.      |
| `/update game auto-status`     | –                                                                                                                                   | Show automatic game-update settings.    |
| `/update game check`           | `[fresh]`                                                                                                                           | Check for Dune game updates.            |
| `/update game configure-auto`  | `enabled` `interval-minutes` `apply-enabled` `notify-enabled` `notify-minutes` `wait-until-empty` `max-wait-minutes` `confirmation` | Save automatic game-update settings.    |
| `/update runtime fix-steamcmd` | –                                                                                                                                   | Repair SteamCMD issues.                 |
| `/update runtime repair`       | –                                                                                                                                   | Repair the update runtime installation. |
| `/update stack apply`          | –                                                                                                                                   | Apply available server stack updates.   |
| `/update stack check`          | –                                                                                                                                   | Check for server stack updates.         |

### /duty

Staff: go on or off duty, which gives or removes the duty role.

| Command     | Options | What it does                        |
| ----------- | ------- | ----------------------------------- |
| `/duty on`  | –       | Go on duty and get the duty role.   |
| `/duty off` | –       | Go off duty and drop the duty role. |

### /answer

Staff: post a saved answer, or manage the saved answers.

| Command          | Options       | What it does                         |
| ---------------- | ------------- | ------------------------------------ |
| `/answer send`   | `name`        | Post a saved answer in this channel. |
| `/answer save`   | `name` `text` | Save a new answer or replace one.    |
| `/answer remove` | `name`        | Delete a saved answer.               |
| `/answer list`   | –             | See the names of the saved answers.  |

### /temprole

Staff: give a role that takes itself back after a while.

| Command            | Options               | What it does                         |
| ------------------ | --------------------- | ------------------------------------ |
| `/temprole give`   | `member` `role` `for` | Give a member a role for a set time. |
| `/temprole remove` | `member` `role`       | Take a temporary role back now.      |
| `/temprole list`   | `member`              | See a member's temporary roles.      |

### /tickets

Staff: the ticket queue, ticket priority and earlier tickets like this one.

| Command             | Options | What it does                                        |
| ------------------- | ------- | --------------------------------------------------- |
| `/tickets queue`    | –       | See the open tickets, most urgent and oldest first. |
| `/tickets priority` | `level` | Set how urgent the ticket in this channel is.       |
| `/tickets similar`  | –       | Find closed tickets like the one in this channel.   |

### /maintenance

Staff: announce planned maintenance in this channel.

| Command        | Options                                | What it does                                         |
| -------------- | -------------------------------------- | ---------------------------------------------------- |
| `/maintenance` | `in_minutes` `length_minutes` `[note]` | Staff: announce planned maintenance in this channel. |

### /spotlight

Staff: celebrate a member in this channel.

| Command      | Options           | What it does                               |
| ------------ | ----------------- | ------------------------------------------ |
| `/spotlight` | `member` `reason` | Staff: celebrate a member in this channel. |

## Message and user menu commands

Right-click a message or member, then **Apps**:

* **Report player**
* **Translate**
