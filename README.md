# Arrakis Control documentation

Source of the documentation site for the Arrakis Control [bot](https://github.com/RealXKenny/Arrakis-Control-Bot) and
[dashboard](https://github.com/RealXKenny/Arrakis-Control-Dashboard), published with GitBook Git Sync.

| Folder | Site section | Comes from |
| --- | --- | --- |
| `home/` | Home | Written here. |
| `dashboard/` | Dashboard | The dashboard's `docs/` folder, plus the pages listed as site pages in the sync script. |
| `bot/` | Bot | The bot's `guides/` folder; `features.md` is split into `features/` pages. |
| `game-guides/` | Game guides | The bot's `data/forum-guides/` folder. |

`gitbook-docs.yaml` maps the folders to the site's sections. Its `key` values are how GitBook recognises each section
and space between syncs, so never rename them. Each folder's `SUMMARY.md` is its navigation: a page that is not listed
there does not appear on the site.

## Refreshing from the apps

The copies do not update themselves. With both app repositories checked out next to this one:

```bash
pip install pyyaml
python scripts/sync-from-apps.py --bot ../Arrakis-Control-Bot --dashboard ../Arrakis-Control-Dashboard
```

The script replaces the copied pages, makes their front matter valid YAML, turns links that leave a folder into GitHub
links, splits the bot's feature reference into pages, and lists any page that still needs a line in `SUMMARY.md`. Pages
written for the site (the landing pages, `SUMMARY.md` files, the bot's getting started and command reference) are kept.

To regenerate the bot's command reference after commands change, build the bot and run:

```bash
(cd ../Arrakis-Control-Bot && npm ci && npm run build && node ../Arrakis-Control-Documentation/scripts/export-bot-commands.mjs > /tmp/commands.json)
python scripts/command-reference.py /tmp/commands.json
```

## Checks

The **Front matter** workflow runs on every push and pull request:

```bash
python .github/scripts/check-front-matter.py home bot dashboard game-guides   # GitBook refuses invalid YAML headers
python .github/scripts/check-links.py home bot dashboard game-guides          # relative links stay inside their folder
python .github/scripts/check-summary.py home bot dashboard game-guides        # every page is in the navigation
```
