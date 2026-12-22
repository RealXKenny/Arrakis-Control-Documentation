"""Fail when a space's SUMMARY.md names a missing page, or a page is missing from SUMMARY.md.

GitBook builds each space's navigation from its SUMMARY.md, so a page left out of it does not appear on the site.
Translated release notes (changelog/translations) are read by the apps, not the site, and are skipped. So is a
page at its release-sync path when .github/gitbook-layout.json names the copy the GitBook menu lists instead.

Usage: python check-summary.py <space folder> [<space folder> ...]
"""
import json, pathlib, re, sys, urllib.parse

layout_file = pathlib.Path(__file__).resolve().parent.parent / "gitbook-layout.json"
layout = json.loads(layout_file.read_text("utf-8")) if layout_file.exists() else {}
bad = 0
for root in sys.argv[1:]:
    space = pathlib.Path(root)
    summary = space / "SUMMARY.md"
    if not summary.exists():
        print(f"{summary} :: missing")
        bad += 1
        continue
    listed = {urllib.parse.unquote(p.split("#")[0]) for p in re.findall(r"\]\(([^)\s]+)\)", summary.read_text("utf-8"))}
    for path in sorted(listed):
        if not (space / path).exists():
            print(f"{summary} :: names {path}, which does not exist")
            bad += 1
    for page in sorted(space.rglob("*.md")):
        rel = page.relative_to(space).as_posix()
        if rel == "SUMMARY.md" or "translations" in page.relative_to(space).parts:
            continue
        if rel not in listed and layout.get(root, {}).get(rel) not in listed:
            print(f"{space}/{rel} :: not in SUMMARY.md")
            bad += 1
print(f"{bad} problems")
sys.exit(1 if bad else 0)
