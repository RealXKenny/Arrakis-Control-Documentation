#!/usr/bin/env python3
"""Rewrite the command tables in bot/command-reference.md from the bot's data/commands.json (bot roadmap #64).

Usage: python scripts/command-reference.py ../Arrakis-Control-Bot        # a bot checkout (reads data/commands.json)
       python scripts/command-reference.py /tmp/commands.json           # or the JSON file itself

The bot generates data/commands.json from its registered command code (npm run commands:export) and its test suite
fails while the file is stale, so every bot release tag carries a current list. scripts/sync-from-apps.py calls
write_reference() with the released bot, so the Release Sync workflow refreshes this page on every release without
running any bot code.

Everything above the first "## " heading of the page (its introduction) is kept, except that "(bot X.Y.Z)" in it is
set to the bot version the list came from. A command that is not in GROUPS goes under "Other commands" and is
reported, so it can be given a group.
"""
import json, pathlib, re, sys

PAGE = pathlib.Path(__file__).resolve().parent.parent / "bot" / "command-reference.md"
GROUPS = {
    "Community": ["giveaway", "remind", "voice", "level", "achievements", "chat", "suggestions", "music", "roles",
                  "sticky", "advent", "poker", "lfg", "notify", "language", "poll", "guild", "friends", "crowd-alerts", "report-scam", "lyrics", "trivia", "award", "gifts", "job", "mentor", "unwrapped", "build", "loan", "tournament", "clip"],
    "Economy and trading": ["bank", "trade", "duel", "daily", "season", "bounty", "leaderboard", "market", "market-history", "market-watch"],
    "Game and server info": ["dune", "base", "whereami", "factions", "storm", "server-usage", "changelog", "roadmap", "help"],
    "Staff and owner": ["moderation", "player", "server", "backup", "bot", "update", "duty", "answer", "temprole", "tickets", "maintenance", "spotlight"],
}
PERMISSIONS = {"8": "Administrator", "32": "Manage Server", "268435456": "Manage Roles", "4": "Ban Members",
               "2": "Kick Members", "1099511627776": "Moderate Members", "8192": "Manage Messages",
               "16": "Manage Channels"}
SUBCOMMAND, GROUP = 1, 2


def cell(text):
    return text.replace("|", "\\|")


def options(node):
    names = [f"`{o['name']}`" if o.get("required") else f"`[{o['name']}]`"
             for o in node.get("options", []) if o["type"] not in (SUBCOMMAND, GROUP)]
    return " ".join(names) or "–"


def section(command):
    lines = [f"### /{command['name']}", ""]
    permission = command.get("default_member_permissions")
    need = f" Needs **{PERMISSIONS.get(str(permission), f'permission {permission}')}** by default." if permission else ""
    lines += [cell(command["description"]) + need, "", "| Command | Options | What it does |", "| --- | --- | --- |"]
    subs = [o for o in command.get("options", []) if o["type"] in (SUBCOMMAND, GROUP)]
    rows = []
    for sub in subs:
        if sub["type"] == GROUP:
            rows += [(f"/{command['name']} {sub['name']} {s['name']}", options(s), s["description"]) for s in sub["options"]]
        else:
            rows.append((f"/{command['name']} {sub['name']}", options(sub), sub["description"]))
    if not subs:
        rows.append((f"/{command['name']}", options(command), command["description"]))
    lines += [f"| `{name}` | {opts} | {cell(text)} |" for name, opts, text in rows]
    return lines + [""]


def render(commands):
    """The page's generated part: one section per group, then ungrouped commands, then the Apps menus.

    Returns (lines, ungrouped command names)."""
    slash = {c["name"]: c for c in commands if not c.get("ctx")}
    menus = [c["name"] for c in commands if c.get("ctx")]
    out = []
    for title, names in GROUPS.items():
        present = [n for n in names if n in slash]
        if present:
            out += [f"## {title}", ""]
            for name in present:
                out += section(slash.pop(name))
    ungrouped = sorted(slash)
    if ungrouped:
        out += ["## Other commands", ""]
        for name in ungrouped:
            out += section(slash[name])
    if menus:
        out += ["## Message and user menu commands", "", "Right-click a message or member, then **Apps**:", ""]
        out += [f"- **{name}**" for name in menus]
    return out, ungrouped


def write_reference(commands, bot_version=None):
    """Rewrite bot/command-reference.md from a command list; returns the names that still need a GROUPS entry."""
    out, ungrouped = render(commands)
    text = PAGE.read_text("utf-8")
    intro = text[: text.index("\n## ") + 1] if "\n## " in text else text
    if bot_version:
        intro = re.sub(r"\(bot \d+\.\d+\.\d+\)", f"(bot {bot_version})", intro, count=1)
    new = intro + "\n".join(out) + "\n"
    if new != text:
        PAGE.write_text(new, "utf-8")
    return ungrouped


def read_bot(path):
    """Commands and version from a bot checkout, or (commands, None) from a JSON file. None if the bot has no list."""
    path = pathlib.Path(path)
    if path.is_dir():
        source = path / "data" / "commands.json"
        if not source.is_file():
            return None
        version = json.loads((path / "package.json").read_text("utf-8")).get("version")
        return json.loads(source.read_text("utf-8")), version
    return json.loads(path.read_text("utf-8")), None


def main():
    found = read_bot(sys.argv[1])
    if found is None:
        sys.exit(f"{sys.argv[1]} has no data/commands.json (bot releases before 2.1.1 do not export their commands)")
    ungrouped = write_reference(*found)
    if ungrouped:
        print("Not in a group yet: " + ", ".join(ungrouped))


if __name__ == "__main__":
    main()
