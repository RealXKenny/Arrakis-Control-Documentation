#!/usr/bin/env python3
"""Rewrite the command tables in bot/command-reference.md from scripts/export-bot-commands.mjs output.

Usage: python scripts/command-reference.py /tmp/commands.json

Everything above the first "## " heading of the page (its introduction) is kept. A command that is not in GROUPS
goes under "Other commands" and is reported, so it can be given a group.
"""
import json, pathlib, sys

PAGE = pathlib.Path(__file__).resolve().parent.parent / "bot" / "command-reference.md"
GROUPS = {
    "Community": ["giveaway", "remind", "voice", "level", "achievements", "chat", "suggestions", "music", "roles",
                  "sticky", "advent", "poker", "lfg", "notify", "guild"],
    "Economy and trading": ["bank", "trade", "daily", "bounty", "leaderboard", "market", "market-history", "market-watch"],
    "Game and server info": ["dune", "base", "factions", "storm", "server-usage", "changelog", "roadmap", "help"],
    "Staff and owner": ["moderation", "player", "server", "backup", "bot", "update"],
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


def main():
    commands = json.loads(pathlib.Path(sys.argv[1]).read_text("utf-8"))
    slash = {c["name"]: c for c in commands if not c.get("ctx")}
    menus = [c["name"] for c in commands if c.get("ctx")]
    out = []
    for title, names in GROUPS.items():
        present = [n for n in names if n in slash]
        if present:
            out += [f"## {title}", ""]
            for name in present:
                out += section(slash.pop(name))
    if slash:
        print("Not in a group yet: " + ", ".join(sorted(slash)))
        out += ["## Other commands", ""]
        for name in sorted(slash):
            out += section(slash[name])
    if menus:
        out += ["## Message and user menu commands", "", "Right-click a message or member, then **Apps**:", ""]
        out += [f"- **{name}**" for name in menus]
    text = PAGE.read_text("utf-8")
    intro = text[: text.index("\n## ") + 1] if "\n## " in text else text
    PAGE.write_text(intro + "\n".join(out) + "\n", "utf-8")


if __name__ == "__main__":
    main()
