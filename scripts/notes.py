"""Create timestamped notes and rebuild the chronological and tag index."""
from datetime import datetime, timedelta, timezone
from pathlib import Path
import argparse
import re
import yaml

ROOT = Path(__file__).resolve().parents[1]
RAW = ROOT / "01_working/raw-notes"
TOKEN = r"[a-z0-9]+(?:-[a-z0-9]+)*"


def stamp():
    return datetime.now(timezone(timedelta(hours=9))).replace(microsecond=0)


def encode(meta, body):
    return "---\n" + yaml.safe_dump(meta, sort_keys=False, allow_unicode=True) + "---\n" + body


def read(path):
    head, body = path.read_text(encoding="utf-8").removeprefix("---\n").split("\n---\n", 1)
    return yaml.safe_load(head), body


def create(slug, tags, body, origin="conversation"):
    if not all(re.fullmatch(TOKEN, t) for t in [slug, *tags]) or not body.strip():
        raise ValueError("Use lowercase kebab-case and nonempty note text")
    now = stamp()
    key = f"RN-{now:%Y%m%d-%H%M%S}-{slug}"
    path = RAW / (key + ".md")
    meta = dict(id=key, type="raw_note", created_at=now.isoformat(), origin=origin,
                tags=sorted(set(tags)), relations=[])
    with path.open("x", encoding="utf-8") as out:
        out.write(encode(meta, body.rstrip() + "\n"))
    return key


def index():
    rows, tags = [], {}
    for p in sorted(RAW.glob("RN-*.md"), reverse=True):
        m, body = read(p)
        title = body.strip().splitlines()[0].lstrip("# ").replace("[", "(").replace("]", ")")
        title = title if len(title) <= 90 else title[:89] + '…'
        link = f'[{title}]({p.name})'
        rows.append(f'- {m["created_at"][:10]} · {link}')
        for tag in m["tags"]:
            tags.setdefault(tag, []).append("- " + link)
    lines = ["# Raw notes", "", "One entry per thought. Dates show when each record was added, including imports. [How to add a note](../../00_meta/workflow.md)", "", "## By capture date", "", *rows]
    for tag in sorted(tags):
        lines.extend(["", "## " + tag, "", *tags[tag]])
    return "\n".join(lines) + "\n"


if __name__ == "__main__":
    parser = argparse.ArgumentParser()
    parser.add_argument("slug", nargs="?")
    parser.add_argument("--tags", nargs="+")
    parser.add_argument("--text")
    args = parser.parse_args()
    if args.slug or args.tags or args.text:
        if not (args.slug and args.tags and args.text):
            parser.error("Supply slug, --tags and --text together")
        print(create(args.slug, args.tags, args.text))
    (RAW / "README.md").write_text(index(), encoding="utf-8")
