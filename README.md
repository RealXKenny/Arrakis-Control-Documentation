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

### After each release (automatic)

The **Release Sync** workflow (`.github/workflows/release-sync.yml`) checks the bot's and dashboard's latest published
releases every hour. When either is newer than the tags in `.github/synced-releases.json`, it runs the sync script
against the two released tags, runs the three site checks, and opens a pull request named
`Sync the site with dashboard vX.Y.Z and bot vX.Y.Z`. Nothing is published until that pull request is merged.

- The pull request lists the sync script's output and each check's result. When a check fails (usually new pages that
  need a line in `SUMMARY.md`, or a new bot feature section that needs a place in `BOT_FEATURE_PAGES`), push the fixes
  to the pull request's branch; the Front matter checks run again on each push and must pass before it can merge.
- Only one sync pull request is open at a time, so fixes added to it are never done twice. Releases published while it
  is open are synced by the first hourly run after it is merged or closed.
- A sync pull request closed without merging is not opened again for the same releases. Run the workflow by hand with
  **force** to sync them anyway, or after changing the sync script.
- The repository setting **Allow GitHub Actions to create and approve pull requests** (Settings > Actions > General)
  must be on. The workflow uses its own `GITHUB_TOKEN`, so no secret is needed.
- GitHub pauses scheduled workflows in a public repository after 60 days without activity. If no release lands for
  that long, re-enable it from the Actions tab.
- The bot's command reference is not regenerated automatically (it needs a full bot build); see below.

### By hand

With both app repositories checked out next to this one:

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

The **Front matter** workflow runs on every push and pull request (and on the Release Sync branch, which starts it by hand):

```bash
python .github/scripts/check-front-matter.py home bot dashboard game-guides   # GitBook refuses invalid YAML headers
python .github/scripts/check-links.py home bot dashboard game-guides          # relative links stay inside their folder
python .github/scripts/check-summary.py home bot dashboard game-guides        # every page is in the navigation
```
