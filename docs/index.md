---
title: Home
description: Welcome to the Docs Linting Pipeline demo site
version: 1.0.0
---

# Welcome

This is a demo documentation site built to showcase a docs linting pipeline. The goal: catch problems before they reach production.

## What You'll Find Here

- **API Reference** — the public API surface (currently missing a description)
- **Deployment Guide** — how to get this running in your environment
- **Troubleshooting** — common errors and how to fix them

## Quick Start

```bash
pip install -r requirements.txt
python lint.py docs/
```

Run the linter and see what it catches. The `api.md` file is deliberately broken to demonstrate failure mode.
