# CLAUDE.md

This file provides guidance to Claude Code (claude.ai/code) when working with code in this repository.

## Project Overview

Das ELIZA-Handbuch verwendet Hugo mit eigenen Layouts. Caddy liefert es auf Exoscale aus. Die synchronisierten Inhalte im Hauptrepository pflegen. Workflow und Build-Anleitung liegen hier.

## Commands

### Local Development
```bash
# Start development server with drafts
hugo server -D
# Site available at http://localhost:1313/

# Production build
hugo --gc --minify
```

### Install Hugo (macOS)
```bash
brew install hugo
```

## Architecture

### Content Synchronization Flow
```
eliza.uv (GitLab)              eliza-docs (GitHub)
├── eliza/<module>/user_manual/  →  content/docs/<module>/
└── scripts/sync_docs_to_github.py
                                    ↓ GitHub Actions
                                 docs.eliza.swiss
```

Content originates in `eliza.uv/eliza/<module>/user_manual/` directories. The sync script (`scripts/sync_docs_to_github.py` in eliza.uv) copies to `content/docs/`. GitHub Actions prüft jeden Push auf main. Die Veröffentlichung erfolgt manuell gemäss [Anleitung](ci/README.md).

### Key Files
- `config.toml` - Hugo site configuration
- `.github/workflows/hugo.yaml` - CI/CD pipeline (Hugo 0.147.0 extended)
- `layouts/` – eigene Vorlagen
- `content/docs/` - All documentation modules (23 modules, ~182 files)

### Documentation Structure
Each module follows this pattern:
```
content/docs/<module>/
├── _index.md           # Module overview
├── 01-topic.md         # Numbered chapters
├── 02-topic.md
└── images/             # Module-specific images
```

Front matter uses `weight` for ordering and German content (de-ch locale).

## Sync Commands (from eliza.uv repository)
```bash
# Dry run
python scripts/sync_docs_to_github.py --dry-run --verbose

# Sync all modules
python scripts/sync_docs_to_github.py --push

# Sync single module
python scripts/sync_docs_to_github.py --module dms --push
```
