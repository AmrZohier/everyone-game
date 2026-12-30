"""Lightweight Markdown checks for the repository's inline-link conventions."""

import re
from pathlib import Path
from urllib.parse import unquote, urlsplit

ROOT = Path(__file__).resolve().parents[1]
errors = []
links = []
anchors = {}
pages = [p for p in ROOT.rglob("*.md")
         if not {".git", ".venv", "node_modules"}.intersection(p.parts)]

for page in pages:
    name = page.relative_to(ROOT).as_posix()
    anchors[name] = set()
    content = page.read_text(encoding="utf-8")
    level = titles = 0
    fenced = False
    for number, line in enumerate(content.splitlines(), 1):
        location = f"{name}:{number}"
        if line.rstrip() != line or "\t" in line:
            errors.append(f"{location} trailing whitespace or tab")
        if line.startswith("```"):
            fenced = not fenced
            continue
        if fenced:
            continue
        if match := re.match(r"^(#+)(.*)$", line):
            size = len(match[1])
            if size > 6 or not re.match(r"^ \S", match[2]):
                errors.append(f"{location} invalid heading")
            if size > level + 1 and not name.startswith(".github/"):
                errors.append(f"{location} skipped heading level")
            level = size
            titles += size == 1
            anchors[name].add(re.sub(r"[^\w -]", "", match[2].strip().lower()).replace(" ", "-"))
        for target in re.findall(r"\[[^\]]*\]\(([^)]*)\)", line):
            links.append((name, location, target))
    if fenced or not content.endswith("\n"):
        errors.append(f"{name} unclosed fence or missing final newline")
    if titles != 1 and not name.startswith(".github/"):
        errors.append(f"{name} expected one top-level title")

indexed = set()
for name, location, target in links:
    url = urlsplit(target)
    if url.scheme in {"https", "mailto"}:
        continue
    source = ROOT / name
    path = (source.parent / unquote(url.path)).resolve() if url.path else source
    if not target or url.scheme or url.netloc or not path.is_relative_to(ROOT) or not path.is_file():
        errors.append(f"{location} invalid link {target}")
        continue
    key = path.relative_to(ROOT).as_posix()
    if key.endswith(".md") and key not in anchors:
        errors.append(f"{location} incorrect path case {target}")
    if url.fragment and unquote(url.fragment) not in anchors.get(key, set()):
        errors.append(f"{location} missing heading {target}")
    if name == "docs/README.md":
        indexed.add(key)

for name in anchors:
    if name.startswith("docs/") and name != "docs/README.md" and name not in indexed:
        errors.append(f"{name} missing from documentation map")

if not {"README.md", "docs/README.md", "docs/planning/current-status.md",
        "docs/decisions/decision-register.md"}.issubset(anchors):
    errors.append("Missing required entry point")
if errors:
    raise SystemExit("\n".join(errors))
print(f"Checked {len(pages)} Markdown files and scanned {len(links)} inline links.")
