#!/usr/bin/env python3
"""Verify the repository's release artifacts and required files.

This script intentionally uses only the Python standard library so it can run
in a minimal CI environment and on Windows/macOS/Linux.
"""

from __future__ import annotations

import hashlib
import re
import sys
import zipfile
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent

PDF_REL = "report/曲面网格生成技术报告.pdf"
DOCX_REL = "report/source/曲面网格生成技术报告.docx"
EXPECTED_PDF_PAGES = 106

REQUIRED_PATHS = [
    "README.md",
    "README.en.md",
    "LICENSE",
    "NOTICE.md",
    "CITATION.cff",
    "CHANGELOG.md",
    "CONTRIBUTING.md",
    "CODE_OF_CONDUCT.md",
    "SECURITY.md",
    ".gitignore",
    ".gitattributes",
    ".editorconfig",
    "report/README.md",
    "report/曲面网格生成技术报告.pdf",
    "report/source/曲面网格生成技术报告.docx",
    "report/SHA256SUMS",
    "docs/README.md",
    "docs/reading-guide.md",
    "docs/outline.md",
    "docs/report-metadata.md",
    "docs/errata.md",
    "docs/faq.md",
    "docs/releases/v1.0.0.md",
    "docs/releases/v1.0.1.md",
    "docs/assets/cover.png",
    "scripts/verify_repo.py",
    "scripts/check_links.py",
    ".github/PULL_REQUEST_TEMPLATE.md",
    ".github/ISSUE_TEMPLATE/config.yml",
    ".github/ISSUE_TEMPLATE/errata.yml",
    ".github/ISSUE_TEMPLATE/content-suggestion.yml",
    ".github/ISSUE_TEMPLATE/question.yml",
    ".github/workflows/validate.yml",
]

errors: list[str] = []
oks: list[str] = []


def ok(message: str) -> None:
    oks.append(message)
    print(f"[OK]   {message}")


def fail(message: str) -> None:
    errors.append(message)
    print(f"[FAIL] {message}")


def sha256(path: Path) -> str:
    digest = hashlib.sha256()
    with path.open("rb") as fh:
        for chunk in iter(lambda: fh.read(1024 * 1024), b""):
            digest.update(chunk)
    return digest.hexdigest()


def count_pdf_pages(path: Path) -> int:
    data = path.read_bytes()
    # Good enough for this report's uncompressed page objects; used as a sanity
    # check together with the published SHA-256, not as a general PDF parser.
    return len(re.findall(rb"/Type\s*/Page(?!s)", data))


def parse_checksums(path: Path) -> dict[str, str]:
    entries: dict[str, str] = {}
    for lineno, raw in enumerate(path.read_text(encoding="utf-8").splitlines(), 1):
        line = raw.strip()
        if not line or line.startswith("#"):
            continue
        parts = line.split(None, 1)
        if len(parts) != 2:
            fail(f"report/SHA256SUMS line {lineno}: expected '<sha256>  <path>'")
            continue
        digest, rel = parts
        digest = digest.lower()
        rel = rel.lstrip("*").strip()
        if not re.fullmatch(r"[0-9a-f]{64}", digest):
            fail(f"report/SHA256SUMS line {lineno}: invalid SHA-256 digest")
            continue
        entries[rel] = digest
    return entries


def main() -> int:
    print(f"Repository root: {ROOT}")
    print("Checking required files ...")

    for rel in REQUIRED_PATHS:
        path = ROOT / rel
        if not path.is_file() or path.stat().st_size == 0:
            fail(f"missing or empty required file: {rel}")
        else:
            ok(f"required file: {rel}")

    # --- PDF -------------------------------------------------------------
    pdf = ROOT / PDF_REL
    if pdf.is_file():
        if pdf.read_bytes()[:5] != b"%PDF-":
            fail("PDF does not start with %PDF-")
        else:
            ok("PDF magic header")
        pages = count_pdf_pages(pdf)
        if pages != EXPECTED_PDF_PAGES:
            fail(f"PDF page count is {pages}, expected {EXPECTED_PDF_PAGES}")
        else:
            ok(f"PDF page count: {pages}")
        ok(f"PDF size: {pdf.stat().st_size:,} bytes")
        ok(f"PDF SHA-256: {sha256(pdf)}")

    # --- DOCX ------------------------------------------------------------
    docx = ROOT / DOCX_REL
    if docx.is_file():
        if not zipfile.is_zipfile(docx):
            fail("DOCX is not a valid ZIP/OOXML package")
        else:
            with zipfile.ZipFile(docx) as zf:
                names = set(zf.namelist())
                for entry in ("[Content_Types].xml", "word/document.xml"):
                    if entry not in names:
                        fail(f"DOCX missing required OOXML entry: {entry}")
                    else:
                        ok(f"DOCX entry: {entry}")
        ok(f"DOCX size: {docx.stat().st_size:,} bytes")
        ok(f"DOCX SHA-256: {sha256(docx)}")

    # --- checksums -------------------------------------------------------
    checksum_file = ROOT / "report/SHA256SUMS"
    if checksum_file.is_file():
        entries = parse_checksums(checksum_file)
        for rel, expected in entries.items():
            path = ROOT / rel
            if not path.is_file():
                fail(f"SHA256SUMS references missing file: {rel}")
                continue
            actual = sha256(path)
            if actual != expected:
                fail(f"SHA-256 mismatch for {rel}: expected {expected}, got {actual}")
            else:
                ok(f"SHA-256 matches: {rel}")
        if PDF_REL not in entries:
            fail(f"SHA256SUMS is missing {PDF_REL}")
        if DOCX_REL not in entries:
            fail(f"SHA256SUMS is missing {DOCX_REL}")

    # --- key metadata sanity checks -------------------------------------
    checks = [
        ("CITATION.cff", ["version:", "1.0.1", "CC-BY-NC-SA-4.0", "曲面网格生成技术报告"]),
        ("README.md", ["曲面网格生成技术报告", "CITATION.cff", "report/曲面网格生成技术报告.pdf", "AI 参与声明", "v1.0.1"]),
        ("README.en.md", ["Surface Mesh Generation", "CITATION.cff", "README.md", "AI involvement disclosure", "v1.0.1"]),
        ("LICENSE", ["Attribution-NonCommercial-ShareAlike 4.0 International", "NonCommercial", "ShareAlike"]),
        ("CHANGELOG.md", ["[1.0.1]", "[1.0.0]", "2026-12-22"]),
        ("docs/report-metadata.md", ["bb81d9109cb5481372fa800f83656a37c9153a68219090d3cf2843f69f784fbc", "106", "AI 参与声明"]),
        ("docs/errata.md", ["已确认勘误", "ERR-YYYY-NNN", "v1.0.1"]),
    ]
    for rel, needles in checks:
        path = ROOT / rel
        if not path.is_file():
            fail(f"metadata check skipped, missing: {rel}")
            continue
        text = path.read_text(encoding="utf-8")
        missing = [n for n in needles if n not in text]
        if missing:
            fail(f"{rel} missing expected text: {', '.join(missing)}")
        else:
            ok(f"metadata sanity: {rel}")

    # --- cover image -----------------------------------------------------
    cover = ROOT / "docs/assets/cover.png"
    if cover.is_file():
        if cover.read_bytes()[:8] != b"\x89PNG\r\n\x1a\n":
            fail("docs/assets/cover.png is not a PNG")
        else:
            ok("cover image PNG header")

    print()
    if errors:
        print(f"FAILED: {len(errors)} error(s), {len(oks)} check(s) passed.")
        for err in errors:
            print(f"  - {err}")
        return 1

    print(f"SUCCESS: {len(oks)} check(s) passed.")
    return 0


if __name__ == "__main__":
    sys.exit(main())
