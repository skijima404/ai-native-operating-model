"""Check local Markdown links and reachability from README.md."""
from pathlib import Path
import re

root = Path(__file__).resolve().parents[1]
pages = {p for p in root.rglob("*.md") if ".git" not in p.parts}
edges = {p: set() for p in pages}
errors = []
for page in pages:
    for link in re.findall(r"\]\(([^)]+)\)", page.read_text(encoding="utf-8")):
        if link.startswith(("https://", "http://", "#")):
            continue
        target = (page.parent / link.split("#")[0]).resolve()
        if root not in target.parents or not target.exists():
            errors.append(f"{page.relative_to(root)} -> {link}")
        elif target in pages:
            edges[page].add(target)
seen = set()
todo = [root / "README.md"]
while todo:
    page = todo.pop()
    if page not in seen:
        seen.add(page)
        todo.extend(edges.get(page, ()))
errors.extend(f"Unreachable: {p.relative_to(root)}" for p in pages - seen)
if errors:
    raise SystemExit("\n".join(sorted(errors)))
print(f"Checked {len(pages)} pages and {sum(map(len, edges.values()))} local connections.")
