#!/usr/bin/env python3
"""
Docs Linting Pipeline — lints markdown files in a documentation directory.

Checks:
1. Required frontmatter fields: title, description, version
2. Broken internal links (links pointing to non-existent .md files)
3. Missing headers (doc has no H1/H2-level heading)

Exit code 1 with clear error messages on failure.
Exit code 0 with "All checks passed!" on success.
"""

import os
import re
import sys
from pathlib import Path
from typing import NamedTuple


class LintError(NamedTuple):
    file: str
    line: int | None
    check: str
    message: str


def extract_frontmatter(text: str) -> dict | None:
    """Extract YAML frontmatter from a markdown document."""
    match = re.match(r"^---\s*\n(.*?)\n---", text, re.DOTALL)
    if not match:
        return None
    fm = {}
    for line in match.group(1).strip().splitlines():
        if ":" in line:
            key, _, value = line.partition(":")
            fm[key.strip()] = value.strip().strip('"').strip("'")
    return fm if fm else None


def check_frontmatter(file_path: Path, text: str) -> list[LintError]:
    """Check that required frontmatter fields are present."""
    errors = []
    required = ["title", "description", "version"]
    fm = extract_frontmatter(text)

    if fm is None:
        errors.append(LintError(
            file=str(file_path),
            line=1,
            check="frontmatter",
            message="Missing YAML frontmatter block (--- ... ---)"
        ))
        return errors

    for field in required:
        if field not in fm or not fm[field]:
            errors.append(LintError(
                file=str(file_path),
                line=1,
                check="frontmatter",
                message=f"Missing required frontmatter field: {field}"
            ))

    return errors


def extract_internal_links(text: str) -> list[tuple[int, str]]:
    """Extract internal markdown links from text. Returns (line_number, target)."""
    links = []
    for i, line in enumerate(text.splitlines(), 1):
        # Match [text](path.md) or [text](path.md#anchor)
        for m in re.finditer(r"\[([^\]]*)\]\(([^)]+\.md)(?:#([^\)]*))?\)", line):
            links.append((i, m.group(2)))
    return links


def check_broken_links(file_path: Path, text: str, docs_dir: Path) -> list[LintError]:
    """Check that all internal links point to existing files."""
    errors = []
    links = extract_internal_links(text)

    for line_num, target in links:
        # Resolve target relative to docs_dir
        resolved = (docs_dir / target).resolve()
        if not resolved.exists():
            errors.append(LintError(
                file=str(file_path),
                line=line_num,
                check="broken_link",
                message=f"Broken internal link: '{target}' (line {line_num})"
            ))

    return errors


def check_missing_headers(file_path: Path, text: str) -> list[LintError]:
    """Check that the document has at least one H1 or H2 header."""
    errors = []
    lines = text.splitlines()

    # Skip frontmatter
    content_start = 0
    if lines and lines[0].strip() == "---":
        for i, line in enumerate(lines):
            if line.strip() == "---" and i > 0:
                content_start = i + 1
                break

    content = "\n".join(lines[content_start:])

    # Look for H1 or H2 headers
    has_header = bool(re.search(r"^#{1,2}\s+.+", content, re.MULTILINE))

    if not has_header:
        errors.append(LintError(
            file=str(file_path),
            line=1,
            check="missing_header",
            message="Document has no H1 or H2 header"
        ))

    return errors


def lint_file(file_path: Path, docs_dir: Path) -> list[LintError]:
    """Run all checks on a single markdown file."""
    errors = []

    try:
        text = file_path.read_text(encoding="utf-8")
    except Exception as e:
        errors.append(LintError(
            file=str(file_path),
            line=None,
            check="read_error",
            message=f"Could not read file: {e}"
        ))
        return errors

    errors.extend(check_frontmatter(file_path, text))
    errors.extend(check_broken_links(file_path, text, docs_dir))
    errors.extend(check_missing_headers(file_path, text))

    return errors


def find_markdown_files(docs_dir: Path) -> list[Path]:
    """Find all .md files in the docs directory."""
    return sorted(docs_dir.glob("*.md"))


def print_results(errors: list[LintError]) -> int:
    """Print results and return exit code (0 = pass, 1 = fail)."""
    if not errors:
        print("\u2705 All checks passed!")
        return 0

    print(f"\n\u274c Found {len(errors)} lint error(s):\n")

    # Group by file for cleaner output
    by_file: dict[str, list[LintError]] = {}
    for err in errors:
        by_file.setdefault(err.file, []).append(err)

    for file, file_errors in by_file.items():
        print(f"  {file}")
        for err in file_errors:
            line_info = f":{err.line}" if err.line else ""
            print(f"    {line_info} [{err.check}] {err.message}")
        print()

    return 1


def main():
    if len(sys.argv) < 2:
        print("Usage: python lint.py <docs_directory>")
        print("       python lint.py <file.md>")
        print("Example: python lint.py docs/")
        print("Example: python lint.py docs/api.md")
        sys.exit(2)

    path = Path(sys.argv[1]).resolve()

    if path.is_file():
        # Single file mode — lint just that file
        if path.suffix != ".md":
            print(f"Error: '{path}' is not a markdown file.")
            sys.exit(2)
        md_files = [path]
        docs_dir = path.parent
    elif path.is_dir():
        md_files = find_markdown_files(path)
        docs_dir = path
        if not md_files:
            print(f"No markdown files found in '{path}'.")
            sys.exit(0)
    else:
        print(f"Error: '{path}' does not exist.")
        sys.exit(2)

    print(f"Linting {len(md_files)} file(s) in {docs_dir}...\n")

    all_errors: list[LintError] = []
    for md_file in md_files:
        all_errors.extend(lint_file(md_file, docs_dir))

    exit_code = print_results(all_errors)
    sys.exit(exit_code)


if __name__ == "__main__":
    main()
