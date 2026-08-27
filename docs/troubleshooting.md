---
title: Troubleshooting Guide
description: Common errors and how to resolve them
version: 1.0.0
---

# Troubleshooting Guide

This guide covers common errors you may encounter when building or deploying the documentation site.

## Linter Errors

### Missing Frontmatter

If the linter reports a missing frontmatter field, add it to the top of the markdown file:

```yaml
---
title: Your Title
description: A short description
version: 1.0.0
---
```

### Broken Links

All internal links must point to existing files. Check that the target file exists in the `docs/` directory.

## Build Failures

### MkDocs Cannot Find a Page

Verify that every page referenced in `mkdocs.yml` exists in the `docs/` directory with the correct path.

## Getting Help

Open an issue in the repository or ask in the team chat.
