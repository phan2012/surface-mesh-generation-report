#!/usr/bin/env python3
"""Check relative Markdown/HTML links in the repository.

Only local link targets are checked. External URLs, anchors, and special URI
schemes are skipped. The script uses only the Python standard library.
"""

from __future__ import annotations

import re
import sys
from pathlib import Path
from urllib.parse import unquote

ROOT = Path(__file__).resolve().parent.parent
SKIP_DIRS = {".git", ".tools", "node_modules", ".venv", "venv", "__pycache__"}
SKIP_SCHEMES = (
    "http://",
    "https://",
    "mailto:",
    "tel:",
    "ftp://",
    "ftps://",
    "data:",
    "javascript:",
    "file:",
)

MD_LINK_RE = re.compile(r"!?\[[^\]]*\]\(([^)\s]+)(?:\s+[\"'][^\"']*[\"'])?\)")
HTML_LINK_RE = re.compile(r"""\b(?:href|src)\s*=\s*["']([^"']+)["']""", re.IGNORECASE)
INLINE_CODE_RE = re.compile(r"`[^`\n]*`")


def strip_fenced_code(text: str) -> str:
    out: list[str] = []
    fence: str | None = None
    for line in text.splitlines():
        stripped = line.lstrip()
        if fence is None:
            if stripped.startswith("```") or stripped.startswith("~~~"):
                fence = stripped[:3]
                continue
            out.append(line)
        else:
            if stripped.startswith(fence):
                fence = None
            continue
    return "\n".join(out)


def is_external(target: str) -> bool:
    lowered = target.strip().lower()
    if not lowered:
        return True
    if lowered.startswith("#"):
        return True
    return lowered.startswith(SKIP_SCHEMES)


def resolve_target(source: Path, target: str) -> Path:
    target = target.strip()
    if target.startswith("<") and target.endswith(">"):
        target = target[1:-1]
    # Remove fragment and query, then percent-decode.
    target = target.split("#", 1)[0].split("?", 1)[0]
    target = unquote(target)
    target = target.replace("\\", "/")
    if target.startswith("/"):
        return (ROOT / target.lstrip("/")).resolve()
    return (source.parent / target).resolve()


def main() -> int:
    md_files = sorted(
        p for p in ROOT.rglob("*.md") if not any(part in SKIP_DIRS for part in p.parts)
    )
    checked = 0
    errors: list[str] = []
    external = 0

    for md_path in md_files:
        try:
            raw = md_path.read_text(encoding="utf-8")
        except UnicodeDecodeError:
            errors.append(f"{md_path.relative_to(ROOT)}: not valid UTF-8")
            continue

        text = strip_fenced_code(raw)
        text = INLINE_CODE_RE.sub("", text)

        targets = [m.group(1) for m in MD_LINK_RE.finditer(text)]
        targets += [m.group(1) for m in HTML_LINK_RE.finditer(text)]

        for target in targets:
            if is_external(target):
                if target.strip() and not target.strip().startswith("#"):
                    external += 1
                continue
            checked += 1
            resolved = resolve_target(md_path, target)
            try:
                resolved.relative_to(ROOT)
            except ValueError:
                errors.append(
                    f"{md_path.relative_to(ROOT)}: link escapes repository: {target}"
                )
                continue
            if not resolved.exists():
                errors.append(
                    f"{md_path.relative_to(ROOT)}: broken link: {target} "
                    f"(resolved to {resolved.relative_to(ROOT) if resolved.is_relative_to(ROOT) else resolved})"
                )

    print(f"Scanned {len(md_files)} Markdown file(s).")
    print(f"Checked {checked} local link(s); skipped {external} external/anchor link(s).")
    if errors:
        print(f"FAILED: {len(errors)} issue(s).")
        for err in errors:
            print(f"  - {err}")
        return 1
    print("SUCCESS: all local links resolve.")
    return 0


if __name__ == "__main__":
    sys.exit(main())
