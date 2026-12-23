"""Check runtime completeness, source parity, and local module/asset references."""
from pathlib import Path
import hashlib
import json
import re
from html.parser import HTMLParser
from urllib.parse import urlsplit, unquote

root = Path(__file__).resolve().parent.parent
dist = root / "dist"
dist_resolved = dist.resolve()
expected = json.loads((root / "docs/published-assets.sha256.json").read_text())
actual = {}
for path in sorted(dist.rglob("*")):
    if not path.is_file():
        continue
    relative = path.relative_to(dist)
    if not path.resolve().is_relative_to(dist_resolved):
        raise SystemExit(f"Runtime file resolves outside the runtime export: {relative}")
    actual[str(relative)] = hashlib.sha256(path.read_bytes()).hexdigest()
if actual != expected:
    raise SystemExit("Runtime bytes differ from the published snapshot; review and update provenance for intentional edits")

def check_reference(base, value):
    parsed = urlsplit(value)
    if parsed.scheme or parsed.netloc or not parsed.path or parsed.path.startswith("data:"):
        return
    local = (dist if parsed.path.startswith("/") else base) / unquote(parsed.path.lstrip("/"))
    if not local.resolve().is_relative_to(dist.resolve()):
        raise SystemExit(f"Local reference is outside the runtime export: {value}")
    if not local.exists():
        raise SystemExit(f"Local reference is missing from the runtime export: {local.relative_to(dist)}")

class Assets(HTMLParser):
    def __init__(self, base):
        super().__init__(); self.base = base
    def handle_starttag(self, tag, attrs):
        for key, value in attrs:
            if key in ("src", "href") and value:
                check_reference(self.base, value)

for path in dist.rglob("*.html"):
    Assets(path.parent).feed(path.read_text())
for path in list(dist.rglob("*.js")) + list(dist.rglob("*.mjs")):
    for value in re.findall(r"(?:from\s*|import\s*)['\"]([^'\"]+)['\"]", path.read_text()):
        check_reference(path.parent, value)
for path in dist.rglob("*.css"):
    for value in re.findall(r"url\(['\"]?([^)'\"]+)", path.read_text()):
        check_reference(path.parent, value)
print(f"PASS: {len(actual)} published runtime files byte-identical; local asset/module references resolve")
