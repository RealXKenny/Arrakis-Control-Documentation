"""Fail when a Markdown file's front matter is not valid YAML (GitBook Git Sync refuses those).

Usage: python check-front-matter.py <folder> [<folder> ...]
"""
import sys, re, pathlib, yaml
class U(yaml.SafeLoader): pass
def cm(loader, node, deep=False):
    keys=set()
    for k,_ in node.value:
        kk=loader.construct_object(k)
        if kk in keys: raise yaml.constructor.ConstructorError(None,None,f"duplicate key {kk}",k.start_mark)
        keys.add(kk)
    return yaml.SafeLoader.construct_mapping(loader,node,deep)
U.add_constructor(yaml.resolver.BaseResolver.DEFAULT_MAPPING_TAG, cm)
bad=0; n=0
for root in sys.argv[1:]:
  for p in sorted(pathlib.Path(root).rglob('*.md')):
    t=p.read_text(encoding='utf-8')
    m=re.match(r'^---\r?\n(.*?)\r?\n---\r?\n', t, re.S)
    if not m: continue
    n+=1
    try:
        d=yaml.load(m.group(1), Loader=U)
        if not isinstance(d, dict): raise ValueError("not a mapping")
    except Exception as e:
        bad+=1; print(p, '::', str(e).splitlines()[0])
print(f"{n} files with front matter, {bad} invalid")
sys.exit(1 if bad else 0)
