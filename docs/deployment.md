---
title: Deployment Guide
description: How to deploy the documentation site to production
version: 1.0.0
---

# Deployment Guide

This guide covers deploying the documentation site from a local build to a production environment.

## Prerequisites

- Python 3.9 or higher
- MkDocs installed
- Access to the target hosting environment

## Build Steps

1. Install dependencies:
   ```bash
   pip install -r requirements.txt
   ```

2. Run the linter:
   ```bash
   python lint.py docs/
   ```

3. Build the site:
   ```bash
   mkdocs build
   ```

4. Deploy the `site/` directory to your hosting provider.

## Common Issues

See the [Troubleshooting Guide](troubleshooting.md) for help with deployment failures.

## Rollback

If a deployment fails, revert to the previous version using your CI/CD pipeline's rollback mechanism.
