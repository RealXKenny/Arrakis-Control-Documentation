# Guides, suggestions and the chatbot

## Dashboard links in chatbot answers

With `DASHBOARD_URL` set, a chatbot answer about the market, bank, casino, achievements, map, guilds, events, vehicles or bases ends with a link to that dashboard page. Answers in game chat have no link.

## Patch notes in the chatbot

The chatbot reads the three newest patch notes from Funcom's site, at most every six hours, and answers questions about them with a short extract and the article's link.

## Game guide forums

The bot fills your guide forums with full Dune: Awakening guides, written for this server and current to game version 1.6.0 (Blood and Ice). Set any of these to a **forum** channel:

| Setting | Forum | What it gets |
| --- | --- | --- |
| `GUIDES_CHANNEL_ID` | guides | Trials of Aql, the Polar Sink story, Testing Stations, class trainer quests, the Deep Desert, Landsraad, the Lasgun |
| `GAME_TIPS_CHANNEL_ID` | game-tips | survival, worms and storms, classes, fast travel, taxes, factions, storage, research, PvP, treasure, cold |
| `BUILDS_CHANNEL_ID` | builds | character builds, specializations and base building (where to build, power, circuits, moving, Deep Desert bases, building sets) |
| `CRAFTING_CHANNEL_ID` | crafting | augments, best weapons, armor and tools, recycling and every vehicle |
| `RESOURCES_CHANNEL_ID` | resources | water, spice, every ore, Polar Sink materials and where to farm each crafting component |
| `HOW_TO_CHANNEL_ID` | how-to | for members: how to use the bot and the dashboard (start here, linking your character, signing in, profile, leaderboards and prizes, Solaris and the casino, map, chat, the chatbot, reminders and storms, events, poker, levels, voice and music, tickets, suggestions, languages, a dashboard tour and every member command) |

Each guide is one forum post with steps, locations and numbers, split over several messages when it is long, and tagged (a topic tag such as **Guide** or **Resource** plus tags like **Quests** or **Farming**). The bot creates missing tags when it has Manage Channels; without it, posts are made untagged. A small line at the end credits the guide sites each post is based on; `GUIDE_SOURCES=off` hides it.

The how-to guides are written for members, not admins. They don't credit outside sites, and the guide scout never posts in that forum. `[text]({dashboard}/path)` in a guide links to that page of `DASHBOARD_URL` (plain text when it isn't set), and `{#SETTING|text}` mentions the channel in that `*_CHANNEL_ID` setting (such as `{#LINK_PANEL_CHANNEL_ID|the link-account channel}`), or shows the text when it isn't set; changing those settings edits the posts on the next start. A guide with `pinned: yes` in its header (the how-to "Start here") is pinned when it's posted, which needs Manage Threads.

The guides live in `data/forum-guides/<topic>/` as Markdown files, one per post, posted in file-name order. Edit a file and the bot edits its post on the next start; add a file and it posts it. A post a moderator deletes is never posted again. Needs `DATABASE_URL`, and the bot needs View Channel, Send Messages, Create Posts and Send Messages in Threads in each forum. Only shard 0 posts.

### New guides from the web

The guide scout keeps the forums growing. Every `GUIDE_SCOUT_HOURS` (default 6) it checks Method's Dune: Awakening guide list for guides it has not posted yet and posts a new one, tagged **New**, in the forum that fits (or the guides forum when that topic's forum isn't set). Guides the written posts already cover are skipped, and guides to events that are over (the Scourge event, CHOAM salvage rights) are left out.

- Every post is a **full guide** in the same style as the written ones: `##` sections, numbered steps, bullets and **bold** names and numbers, written by the chatbot's AI (`CHATBOT_AI`) in its own words from the page. The model writes it a part at a time (a few sections per request, so nothing is cut off) and the guide is only posted when every part came out; a page that fails three times is left out. Writing one takes the model a few minutes of CPU, so the AI writes one guide per check, the first check waits 20 minutes after the bot starts, and a write-up that fails to post is kept and posted next check instead of being written again. While the model is still loading, guides wait for it.
- Without the AI (`CHATBOT_AI` off, or `GUIDE_SCOUT_AI=off` to save CPU) the scout still keeps its list but posts nothing: it never posts a list of headings with a link.
- Link-only posts made by 2.0.19 and 2.0.20 are replaced on the next start: when a written guide covers the same page it takes the post over (rewritten in place in the same forum, or the old post is deleted when the guide lives in another forum), posts of event guides that are over are deleted (needs Manage Threads), and any other one is queued so the AI rewrites the post in place.

The scout only ever reads the guide site built into the bot, never a link someone posts. `GUIDE_SCOUT=off` turns it off and keeps the written guides.

## Suggestion forum assistant

Set `SUGGESTIONS_FORUM_CHANNEL_ID` (PostgreSQL required) to let the bot manage a suggestions forum without any paid AI service: it tags new posts, replies to the suggester, lists similar posts, summarizes long discussions and adds a staff-only status panel (Planned, Working on it, Back burner, Not doing, Added) to each post. It also follows the GitHub repositories by itself and moves matching suggestions to Planned, In Progress and Implemented as issues, pull requests and releases appear, while staff buttons stay as overrides. `/suggestions feature start` and `/suggestions feature done` do the same by hand. See [the setup guide](../suggestions.md).

## Chatbot

The bot has its own homemade chatbot with no outside AI. Ping the bot, reply to one of its answers or use `/chat ask`. It answers from the FAQ panel, the `/help` command list, live levels, the level and Solari leaderboards, the Coriolis storm schedule, game server status and the latest release notes, does quick math and dice, and says so when it doesn't know. It learns questions and answers from public chat, answers questions by itself when it is confident (after giving members a head start), looks unknown topics up online (game wiki, DuckDuckGo instant answers and Wikipedia, with a source link), answers definitions, weather, news headlines, Steam prices and player counts and currency conversions, can run its own optional AI model inside the bot (`CHATBOT_AI`), and has a mood and per-member rapport that change with how it is treated. Learned answers, taught answers (`/chat teach`) and its mood are kept in PostgreSQL. Members can opt out with `/chat optout`, deleted messages are forgotten, and staff manage what it learned with `/chat learned`, `/chat unlearn` and `/chat purge`. See [the chatbot guide](../chatbot.md).

