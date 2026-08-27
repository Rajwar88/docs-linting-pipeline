# Docs Linting Pipeline

_A documentation quality gate that catches problems before they reach production — and proves it every time._

---

## What This Pipeline Does

Documentation degrades silently. A missing description field, a broken internal link, a page with no headings — these things slip through because nobody is systematically checking for them. This pipeline exists to make that checking automatic, explicit, and integrated into the workflow.

It runs three categories of checks on every markdown file in your documentation:

1. **Frontmatter validation** — Every doc must have `title`, `description`, and `version` in its YAML frontmatter. No exceptions. These fields are the metadata that makes docs searchable, versioned, and maintainable.

2. **Broken internal link detection** — Every `[text](file.md)` link is checked against existing files in the docs directory. A link to a file that doesn't exist is flagged with the exact line number.

3. **Missing header detection** — Every document must have at least one H1 or H2 header. A doc without a clear heading structure is a doc that's hard to navigate and hard to maintain.

The linter exits with code 1 and prints clear error messages when validation fails, or with code 0 and a passing message when everything is clean. That makes it suitable for CI pipelines, pre-commit hooks, and manual runs alike.

---

## Philosophy: Shifting Quality Left

In traditional documentation workflows, quality checks happen at the end — after the doc is written, after it's reviewed, and often after it's already been published. That's too late. By the time someone notices a missing field or a broken link, the doc has already been shared, linked to, and potentially relied on.

Shifting quality left means moving the check to where it can actually prevent problems: before the doc is merged, before it's deployed, and ideally before it's even submitted for review. A linting pipeline that runs on every push and every pull request gives authors immediate feedback — fix the issue while the file is still on your machine, not after a reviewer points it out three days later.

This isn't about gatekeeping or slowing things down. It's about making the feedback loop tight enough that quality becomes the default, not a separate step. When the linter runs automatically and tells you exactly what's wrong and where, fixing it becomes part of writing — not a separate cleanup pass.

---

## Project Structure

```
docs-linting-pipeline/
├── lint.py                    # The linter — runs all checks
├── mkdocs.yml                 # MkDocs configuration
├── requirements.txt           # Python dependencies
├── .github/
│   └── workflows/
│       └── lint.yml           # GitHub Actions workflow
└── docs/
    ├── index.md               # Valid frontmatter (passes)
    ├── api.md                 # Missing description + version (fails)
    ├── deployment.md          # Valid frontmatter (passes)
    └── troubleshooting.md     # Valid frontmatter (passes)
```

---

## How to Run Locally

### Prerequisites

- Python 3.9 or higher
- No external dependencies beyond the standard library (the linter uses only `os`, `re`, `sys`, `pathlib`)

### Run the linter

```bash
# Lint all markdown files in the docs/ directory
python lint.py docs/
```

### Run on a specific file

```bash
python lint.py docs/api.md
```

### Exit codes

| Code | Meaning |
|------|---------|
| 0 | All checks passed |
| 1 | One or more checks failed |
| 2 | Usage error (wrong arguments, directory not found) |

---

## Sample Output

### When Everything Passes

```
$ python lint.py docs/

Linting 3 file(s) in /path/to/docs/...


✅ All checks passed!
```

### When Checks Fail

```
$ python lint.py docs/

Linting 4 file(s) in /path/to/docs/...


❌ Found 3 lint error(s):

  docs/api.md
    :1 [frontmatter] Missing required frontmatter field: description
    :1 [frontmatter] Missing required frontmatter field: version
    :5 [broken_link] Broken internal link: 'nonexistent.md' (line 5)

  docs/deployment.md
    :1 [missing_header] Document has no H1 or H2 header
```

Each error shows:
- Which file has the problem
- The line number where it occurs (when applicable)
- Which check failed
- A clear, actionable message describing what's wrong

---

## GitHub Actions Integration

The `.github/workflows/lint.yml` workflow runs on:

- **Push to `main`** — validates the docs branch before deployment
- **Pull requests targeting `main`** — validates docs before they can be merged

When linting fails on a pull request, the workflow posts a comment to the PR with the error output, formatted like this:

> 🚫 Build failed: Docs linting found errors.
>
> ```
> docs/api.md
>   :1 [frontmatter] Missing required frontmatter field: description
>   :1 [frontmatter] Missing required frontmatter field: version
> ```
>
> Please fix the issues above before merging.

This gives reviewers and authors immediate, contextualized feedback without requiring anyone to pull the branch locally and run the linter manually.

---

## Sample failing file: `docs/api.md`

This file is intentionally broken to demonstrate the failure mode:

```markdown
---
title: API Reference
---

# API Reference

> Missing `description` and `version` fields — the linter will catch both.
```

Running the linter against this file produces:

```
docs/api.md
  :1 [frontmatter] Missing required frontmatter field: description
  :1 [frontmatter] Missing required frontmatter field: version
```

To fix it, add the missing fields to the frontmatter:

```yaml
---
title: API Reference
description: Public API endpoints and usage
version: 1.0.0
---
```

---

## Extending the Pipeline

The linter is designed to be extended. To add a new check:

1. Write a function that takes `(file_path, text)` and returns a list of `LintError` objects
2. Call it from `lint_file()` alongside the existing checks
3. The error format is already defined — just follow the pattern

Possible extensions:

- **Spelling and grammar checks** — integrate with a spell checker or language tool
- **Line length enforcement** — flag lines that exceed a maximum width
- **Heading hierarchy validation** — ensure H1 → H2 → H3 ordering is correct
- **Template compliance** — verify every doc follows the same structural conventions
- **Dead content detection** — flag pages that haven't been updated in a configured time window

---

## Why This Matters in an Interview

This pipeline demonstrates a few things worth talking about:

- **Automation as a quality strategy** — not just a time-saver, but a way to make quality checks unavoidable
- **Feedback loops** — the value of catching problems when they're cheap to fix
- **Explicit standards** — the linter encodes what "good" looks like, so nobody has to guess
- **Extensibility** — the pipeline grows with your needs, it doesn't lock you into a fixed set of checks

If you're building documentation systems or working on developer tooling, this is a concrete example of how to make quality a property of the workflow, not a hope you attach to the end.

---

*Good documentation is what's left when the linter has nothing left to complain about.*

---

## Part of the Tech Writing Workflows Portfolio

This project is one of five in the [Tech Writing Workflows portfolio](https://github.com/rajwa/tech-writing-workflows) — a collection of documentation systems, workflow-first thinking, and executable evidence.

- [Portfolio README](https://github.com/rajwa/tech-writing-workflows)
- [docs-workflow-blueprint](https://github.com/rajwa/docs-workflow-blueprint) — Before/after workflow diagrams
- [docs-cycle-time-metrics](https://github.com/rajwa/docs-cycle-time-metrics) — PR cycle time analysis and simulation
- [release-notes-automator](https://github.com/rajwa/release-notes-automator) — Automated release notes from merged PRs
- [docs-prioritization-engine](https://github.com/rajwa/docs-prioritization-engine) — Support-ticket-driven documentation prioritization
