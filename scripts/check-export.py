"""Check runtime completeness, source parity, and local module/asset references."""
from pathlib import Path
import hashlib
import json
import re
import sys
from html.parser import HTMLParser
from urllib.parse import urlsplit, unquote

root = Path(__file__).resolve().parent.parent
dist = root / "dist"
dist_resolved = dist.resolve()
# Source integration and successful live publication are separate evidence.
# Retain the historical published snapshot; a selected develop candidate
# has its own exact source-byte manifest. Legacy exports without that
# manifest still receive the original published-parity check.
args = sys.argv[1:]
if args not in ([], ["--published"]):
    raise SystemExit("Usage: check-export.py [--published]")
source_manifest = root / "docs/source-assets.sha256.json"
selected_source = args == [] and (source_manifest.exists() or source_manifest.is_symlink())
manifest = source_manifest if selected_source else root / "docs/published-assets.sha256.json"
if manifest.is_symlink() or not manifest.is_file() or manifest.resolve() != manifest:
    raise SystemExit("Runtime manifest is not a contained regular file")
def no_duplicate_entries(pairs):
    result = {}
    for key, value in pairs:
        if key in result:
            raise SystemExit("Runtime manifest contains duplicate path")
        result[key] = value
    return result
expected = json.loads(manifest.read_text(), object_pairs_hook=no_duplicate_entries)
if not isinstance(expected, dict) or any(
        not isinstance(value, str) or re.fullmatch(r"[0-9a-f]{64}", value) is None
        for value in expected.values()):
    raise SystemExit("Runtime manifest contains invalid SHA-256 entries")
actual = {}
for path in sorted(dist.rglob("*")):
    if not path.is_file():
        continue
    relative = path.relative_to(dist)
    if not path.resolve().is_relative_to(dist_resolved):
        raise SystemExit(f"Runtime file resolves outside the runtime export: {relative}")
    actual[str(relative)] = hashlib.sha256(path.read_bytes()).hexdigest()
if actual != expected:
    label = "selected source manifest" if selected_source else "published snapshot"
    raise SystemExit(f"Runtime bytes differ from the {label}; review and update the correct provenance for intentional edits")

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
if selected_source:
    print(f"PASS: {len(actual)} selected source runtime files byte-identical to source manifest; local asset/module references resolve; no published-state claim")
else:
    print(f"PASS: {len(actual)} published runtime files byte-identical; local asset/module references resolve")
