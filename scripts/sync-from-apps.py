#!/usr/bin/env python3
"""Refresh the documentation copies from the bot and dashboard repositories.

Usage:
  python scripts/sync-from-apps.py --bot ../Arrakis-Control-Bot --dashboard ../Arrakis-Control-Dashboard

What it does, for each space (dashboard <- dashboard docs/, bot <- bot guides/, game-guides <- bot data/forum-guides/):
  1. Replaces the copied files with the app repository's current files. Pages that belong to this site
     (listed in SITE_PAGES below, such as SUMMARY.md and the landing pages) are kept as they are.
  2. Rewrites front matter into valid YAML (GitBook refuses the sync otherwise): values with ": " are quoted and a
     repeated key such as `source:` becomes a list.
  3. Rewrites links that leave the copied folder (../../SECURITY.md, ../data/README.md, ...) into GitHub links, and the
     bot's guide placeholders ([text]({dashboard}/path), {#SETTING|text}) into plain text, or into links to
     --dashboard-url when given.
  4. Lists pages that are missing from the space's SUMMARY.md, so new pages get a place in the navigation.

Run `python .github/scripts/check-front-matter.py bot dashboard game-guides` and
`python .github/scripts/check-links.py home bot dashboard game-guides` afterwards.
"""
import argparse, json, os, pathlib, re, shutil, sys, urllib.parse

ROOT = pathlib.Path(__file__).resolve().parent.parent
GITHUB = {"bot": "RealXKenny/Arrakis-Control-Bot", "dashboard": "RealXKenny/Arrakis-Control-Dashboard"}
SPACES = [  # (space folder, app, folder inside the app repository)
    ("dashboard", "dashboard", "docs"),
    ("bot", "bot", "guides"),
    ("game-guides", "bot", "data/forum-guides"),
]
PAGE_OR_IMAGE = {".md", ".png", ".jpg", ".jpeg", ".gif", ".webp", ".svg"}
# Pages written for this site. The sync never replaces or deletes them.
SITE_PAGES = {
    "dashboard": {"SUMMARY.md", "README.md", "features/README.md", "changelog/README.md", "architecture/README.md",
                  "legal/README.md", "development/project-history.md"},
    "bot": {"SUMMARY.md", "README.md", "getting-started.md", "command-reference.md", "assets/panels"},  # features/ is generated
    "game-guides": {"SUMMARY.md", "README.md"},
}


def keep(space, rel):
    rel = rel.as_posix()
    return any(rel == p or rel.startswith(p + "/") for p in SITE_PAGES[space])


def copy_space(space, source):
    target = ROOT / space
    saved = {}
    for path in target.rglob("*"):
        rel = path.relative_to(target)
        if path.is_file() and keep(space, rel):
            saved[rel] = path.read_bytes()
    shutil.rmtree(target, ignore_errors=True)
    shutil.copytree(source, target)
    for rel, data in saved.items():
        (target / rel).parent.mkdir(parents=True, exist_ok=True)
        (target / rel).write_bytes(data)


def yaml_value(value):
    import yaml
    try:
        if yaml.safe_load(f"k: {value}") == {"k": value}:
            return value
    except Exception:
        pass
    return json.dumps(value, ensure_ascii=False)


def fix_front_matter(text):
    import yaml
    match = re.match(r"^---\r?\n(.*?)\r?\n---\r?\n", text, re.S)
    if not match:
        return text
    block = match.group(1)
    try:
        if isinstance(yaml.safe_load(block), dict) and len(re.findall(r"^source:", block, re.M)) <= 1:
            return text
    except Exception:
        pass
    keys, order = {}, []
    for line in block.splitlines():
        if not line.strip():
            continue
        if line.startswith("  - ") and order:  # already a list
            keys[order[-1]].append(line[4:].strip())
            continue
        key, _, value = line.partition(":")
        key, value = key.strip(), value.strip()
        if key not in keys:
            keys[key], order = [], order + [key]
        if value:
            keys[key].append(value)
    lines = []
    for key in order:
        values = keys[key]
        if len(values) == 1:
            lines.append(f"{key}: {yaml_value(values[0])}")
        else:
            lines.append(f"{key}:")
            lines += [f"  - {yaml_value(v)}" for v in values]
    return "---\n" + "\n".join(lines) + "\n---\n" + text[match.end():]


def outside_code(text, fn):
    """Apply fn to the text outside fenced and inline code."""
    parts = re.split(r"(```.*?```|`[^`\n]*`)", text, flags=re.S)
    return "".join(p if i % 2 else fn(p) for i, p in enumerate(parts))


def rewrite_links(text, page, space_dir, source_dir, repo_dir, repo, dashboard_url):
    def placeholder(chunk):
        def dash(m):
            label, path = m.group(1), m.group(2)
            return f"[{label}]({dashboard_url.rstrip('/')}{path})" if dashboard_url else label
        chunk = re.sub(r"\[([^\]]+)\]\(\{dashboard\}(/[^)\s]*)\)", dash, chunk)
        chunk = re.sub(r"\{#[A-Z0-9_]+\|([^}]+)\}", r"\1", chunk)
        if dashboard_url:
            chunk = chunk.replace("{dashboard}", dashboard_url.rstrip("/"))
        else:
            chunk = re.sub(r" at \{dashboard\}", "", chunk)
            chunk = chunk.replace("{dashboard}", "the dashboard")
        return chunk

    def link(m):
        before, url, after = m.group(1), m.group(2), m.group(3)
        if re.match(r"^[a-zA-Z][a-zA-Z0-9+.-]*:|^#|^/", url):
            return m.group(0)
        path, _, anchor = url.partition("#")
        if not path:
            return m.group(0)
        src = (source_dir / page.relative_to(space_dir)).parent
        resolved = (src / urllib.parse.unquote(path)).resolve()
        try:
            resolved.relative_to(source_dir.resolve())
            # Pages and pictures stay relative; other files (.sql, .example, ...) are not pages on the site, so they
            # link to GitHub where they can be read and downloaded.
            if resolved.is_dir() or resolved.suffix.lower() in PAGE_OR_IMAGE:
                return m.group(0)
        except ValueError:
            pass
        try:
            rel = resolved.relative_to(repo_dir.resolve()).as_posix()
        except ValueError:
            return m.group(0)
        kind = "tree" if resolved.is_dir() else "blob"
        new = f"https://github.com/{repo}/{kind}/main/{rel}" + (f"#{anchor}" if anchor else "")
        return f"{before}{new}{after}"

    def links(chunk):
        chunk = placeholder(chunk)
        chunk = re.sub(r"(\]\()([^)\s]+)((?:\s+\"[^\"]*\")?\))", link, chunk)
        chunk = re.sub(r"((?:src|href)=\")([^\"]+)(\")", link, chunk)
        return chunk

    return outside_code(text, links)


# The bot's feature reference is one very long page. On the site it is split into one page per area; every "## "
# section of guides/features.md must be named here (a new one goes to "More features" and is reported).
BOT_FEATURE_PAGES = [
    ("members", "Members, roles and languages", [
        "Languages", "Automatic member verification", "Self-assignable roles", "Sticky notes", "Community leveling",
        "Link previews", "Interactive command help", "Dashboard reminders", "Choose your DMs (/notify)", "Welcome DM",
        "Guild roles", "Faction roles"]),
    ("support-and-moderation", "Tickets, reports and moderation", [
        "Support tickets", "Message archive and edit/delete logs", "Staff applications", "Discord AutoMod rules",
        "Warning points", "Raid mode", "New account review", "Honeypot moderation"]),
    ("game-world", "Game chat, storms and alerts", [
        "Discord ↔ game chat over RabbitMQ", "Weekly Coriolis storm panel", "Live player list", "Server status player chart", "Stat counter channels",
        "Dune patch notes", "Dune: Awakening quick reference", "Offline alerts"]),
    ("economy", "Leaderboards, bank and market", [
        "Leaderboard command", "Player bank", "Player trades (/trade)", "Your guild (/guild)", "Daily streak (/daily)", "Bounty board", "CHOAM market command", "Market price alerts (/market-watch)", "Trade rates panel",
        "Import Base panel"]),
    ("community", "Voice, music, events and fun", [
        "Join-to-create voice rooms", "Lavalink music lounge", "Poker Activity", "Giveaways", "Find a group (/lfg)",
        "Community event attendance"]),
    ("guides-and-ai", "Guides, suggestions and the chatbot", [
        "Game guide forums", "Suggestion forum assistant", "Chatbot"]),
    ("panels", "Panels, announcements and donations", [
        "Persistent panels", "Panel artwork", "Image descriptions", "Community FAQ panel", "Server settings panel", "Donation panel",
        "Ko-fi thank-you posts", "Ko-fi supporter role", "Community rules post", "Release announcements"]),
    ("owner-controls", "Owner and staff controls", [
        "Module switches from the dashboard", "Owner server controls", "Owner update controls", "Backup controls",
        "Owner player administration", "Bot metrics for monitoring"]),
]


def slug(heading):
    text = re.sub(r"[`*_]", "", heading.strip().lower())
    text = re.sub(r"[^\w\s-]", "", text)
    return re.sub(r"\s+", "-", text)


def split_bot_features(space_dir):
    """Split bot/features.md into bot/features/<area>.md pages and fix every link to it."""
    source = space_dir / "features.md"
    if not source.exists():
        return []
    text = source.read_text("utf-8")
    parts = re.split(r"(?m)^(?=## )", text)
    intro, sections = parts[0], parts[1:]
    page_of = {}
    for page, _, headings in BOT_FEATURE_PAGES:
        for heading in headings:
            page_of[heading] = page
    pages = {page: [] for page, _, _ in BOT_FEATURE_PAGES}
    unknown = []
    anchors = {}
    for section in sections:
        heading = section.splitlines()[0][3:].strip()
        page = page_of.get(heading)
        if page is None:
            unknown.append(heading)
            page = "more"
            pages.setdefault("more", [])
        pages[page].append(section)
        for line in section.splitlines():
            if line.startswith("#"):
                anchors[slug(line.lstrip("#"))] = page

    def fix(chunk, in_features):
        def repl(m):
            before, url, after = m.group(1), m.group(2), m.group(3)
            if re.match(r"^[a-zA-Z][a-zA-Z0-9+.-]*:|^/", url):
                return m.group(0)
            path, _, anchor = url.partition("#")
            if in_features:
                if not path:  # same page anchor in the old long page
                    page = anchors.get(anchor)
                    return f"{before}{page}.md#{anchor}{after}" if page else m.group(0)
                if path == "features.md":
                    page = anchors.get(anchor)
                    return f"{before}{page + '.md' if page else 'README.md'}{'#' + anchor if anchor else ''}{after}"
                return f"{before}../{url}{after}"
            if path.endswith("features.md") and (path == "features.md" or path.endswith("/features.md")):
                prefix = path[: -len("features.md")]
                page = anchors.get(anchor) if anchor else None
                target = f"{prefix}features/{page + '.md' if page else 'README.md'}"
                return f"{before}{target}{'#' + anchor if anchor else ''}{after}"
            return m.group(0)
        return re.sub(r"(\]\()([^)\s]+)((?:\s+\"[^\"]*\")?\))", repl, chunk)

    folder = space_dir / "features"
    folder.mkdir(exist_ok=True)
    titles = dict((page, title) for page, title, _ in BOT_FEATURE_PAGES)
    titles["more"] = "More features"
    index = ["# Feature reference", "",
             "How each bot feature behaves, the settings that turn it on and its limits, grouped by area. "
             "Every command is listed in the [command reference](../command-reference.md).", ""]
    for page, content in pages.items():
        if not content:
            continue
        body = f"# {titles[page]}\n\n" + "".join(content)
        (folder / f"{page}.md").write_text(outside_code(body, lambda c: fix(c, True)), "utf-8")
        names = [s.splitlines()[0][3:].strip() for s in content]
        index.append(f"## [{titles[page]}]({page}.md)\n")
        index.append(", ".join(names) + ".\n")
    (folder / "README.md").write_text("\n".join(index), "utf-8")
    source.unlink()
    for page in space_dir.rglob("*.md"):
        if folder in page.parents:
            continue
        old = page.read_text("utf-8")
        new = outside_code(old, lambda c: fix(c, False))
        if new != old:
            page.write_text(new, "utf-8")
    return unknown


def summary_paths(space_dir):
    summary = space_dir / "SUMMARY.md"
    if not summary.exists():
        return None
    return {urllib.parse.unquote(p.split("#")[0]) for p in re.findall(r"\]\(([^)]+\.md)[^)]*\)", summary.read_text("utf-8"))}


def main():
    parser = argparse.ArgumentParser()
    parser.add_argument("--bot", required=True, type=pathlib.Path)
    parser.add_argument("--dashboard", required=True, type=pathlib.Path)
    parser.add_argument("--dashboard-url", default="", help="public dashboard URL for the guides' page links (optional)")
    args = parser.parse_args()
    repos = {"bot": args.bot.resolve(), "dashboard": args.dashboard.resolve()}
    missing = []
    for space, app, folder in SPACES:
        source = repos[app] / folder
        if not source.is_dir():
            sys.exit(f"{source} not found")
        copy_space(space, source)
        space_dir = ROOT / space
        for page in space_dir.rglob("*.md"):
            if keep(space, page.relative_to(space_dir)):
                continue
            text = page.read_text("utf-8")
            new = rewrite_links(fix_front_matter(text), page, space_dir, source, repos[app], GITHUB[app], args.dashboard_url)
            # Planning ids such as "(N092)" or "(N021–N030)" mean nothing to readers of the site.
            new = re.sub(r"(?m)^(# .*?)\s*\(N\d{3}(?:[–-]N\d{3})?\)\s*$", r"\1", new, count=1)
            if new != text:
                page.write_text(new, "utf-8")
        if space == "bot":
            for heading in split_bot_features(space_dir):
                print(f"New bot feature section, add it to BOT_FEATURE_PAGES: {heading}")
        listed = summary_paths(space_dir)
        if listed is not None:
            for page in sorted(space_dir.rglob("*.md")):
                rel = page.relative_to(space_dir).as_posix()
                if rel != "SUMMARY.md" and rel not in listed and "/translations/" not in f"/{rel}":
                    missing.append(f"{space}/{rel}")
    if missing:
        print("Not in SUMMARY.md yet (add them so they show in the navigation):")
        print("\n".join(f"  {m}" for m in missing))


if __name__ == "__main__":
    main()
