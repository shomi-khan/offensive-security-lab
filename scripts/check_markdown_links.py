#!/usr/bin/env python3
"""Check repository-local Markdown links without requiring third-party packages."""

from pathlib import Path
import re
import sys
from urllib.parse import unquote, urlsplit

ROOT = Path(__file__).resolve().parents[1]
LINK_RE = re.compile(r"!?(?:\[[^\]]*\])\(\s*(?:<([^>]+)>|([^\s)]+))")


def markdown_files():
    return sorted(
        path for path in ROOT.rglob("*.md")
        if ".git" not in path.parts
    )


def check_file(source: Path):
    errors = []
    content = source.read_text(encoding="utf-8")
    for match in LINK_RE.finditer(content):
        raw_target = match.group(1) or match.group(2)
        target = urlsplit(raw_target)

        # External URLs, mail links, and same-document anchors are not local files.
        if target.scheme or target.netloc or not target.path:
            continue

        relative = Path(unquote(target.path))
        resolved = (ROOT / relative) if relative.is_absolute() else (source.parent / relative)
        resolved = resolved.resolve()

        if not resolved.exists():
            errors.append((raw_target, "target does not exist"))
        elif resolved.is_dir() and not (resolved / "README.md").is_file():
            errors.append((raw_target, "directory has no README.md"))

    return errors


def main():
    failures = []
    files = markdown_files()
    for source in files:
        for target, reason in check_file(source):
            failures.append((source.relative_to(ROOT), target, reason))

    if failures:
        print(f"Found {len(failures)} broken local Markdown link(s):")
        for source, target, reason in failures:
            print(f"- {source}: {target} ({reason})")
        return 1

    print(f"Checked local Markdown links in {len(files)} files: no broken links found.")
    return 0


if __name__ == "__main__":
    sys.exit(main())
