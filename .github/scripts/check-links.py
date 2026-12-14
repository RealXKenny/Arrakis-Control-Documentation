"""Fail when a relative link in a Markdown page points at a file that is not in the same space.

GitBook publishes each space folder on its own, so a link that leaves the folder (../../SECURITY.md) or names a missing
file is broken on the site. Links in code blocks and inline code are ignored.

Usage: python check-links.py <space folder> [<space folder> ...]
"""
import pathlib, re, sys, urllib.parse

bad = 0
for root in sys.argv[1:]:
    space = pathlib.Path(root).resolve()
    for page in sorted(space.rglob("*.md")):
        if "translations" in page.relative_to(space).parts:
            continue
        text = re.sub(r"```.*?```|`[^`\n]*`", "", page.read_text(encoding="utf-8"), flags=re.S)
        for match in re.finditer(r"\]\(([^)\s]+)(?:\s+\"[^\"]*\")?\)|(?:src|href)=\"([^\"]+)\"", text):
            url = match.group(1) or match.group(2)
            if re.match(r"^[a-zA-Z][a-zA-Z0-9+.-]*:|^#|^/", url):
                continue
            path = urllib.parse.unquote(url.split("#")[0])
            if not path:
                continue
            target = (page.parent / path).resolve()
            if not str(target).startswith(str(space)) or not target.exists():
                bad += 1
                print(f"{page.relative_to(space.parent)} :: {url}")
print(f"{bad} broken links")
sys.exit(1 if bad else 0)
