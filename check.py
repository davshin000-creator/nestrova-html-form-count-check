"""Independent, intentionally narrow static count check; no proprietary engine."""
from html.parser import HTMLParser
from pathlib import Path
import json
import sys

class Counter(HTMLParser):
    def __init__(self):
        super().__init__(convert_charrefs=True)
        self.counts = dict(forms=0, required_controls=0)
    def handle_starttag(self, tag, attrs):
        if tag == "form":
            self.counts["forms"] += 1
        if tag in {"input", "select", "textarea"} and any(k == "required" for k, _ in attrs):
            self.counts["required_controls"] += 1

def count(root, name):
    if Path(name).is_absolute():
        raise ValueError("relative path required")
    p = (root / name).resolve(strict=True)
    if not p.is_relative_to(root) or not p.is_file() or p.suffix.lower() not in {".html", ".htm"}:
        raise ValueError("HTML file within workspace required")
    with p.open("rb") as stream:
        raw = stream.read(2_000_001)
    if len(raw) > 2_000_000:
        raise ValueError("file exceeds 2 MB")
    c = Counter()
    c.feed(raw.decode("utf-8"))
    c.close()
    return c.counts

def main(args):
    try:
        root = Path(args[0]).resolve(strict=True)
        before, after = (count(root, p) for p in args[1:3])
        print(json.dumps({"baseline": before, "candidate": after}))
        return int(before != after)
    except (ValueError, OSError, IndexError) as exc:
        print("Invalid input: expected two readable UTF-8 HTML files within workspace", file=sys.stderr)
        return 2

if __name__ == "__main__":
    sys.exit(main(sys.argv[1:]))
