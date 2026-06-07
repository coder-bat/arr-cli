# Sonarr & Radarr CLI

CLI harnesses for Sonarr (TV series manager) and Radarr (movie manager) built with the [CLI-Anything framework](https://github.com/HKUDS/CLI-Anything).

## Overview

This project provides command-line interfaces to manage Sonarr and Radarr instances from the terminal or programmatically via AI agents.

### Sonarr CLI

Manage TV series, episodes, quality profiles, and download queues.

```bash
cd sonarr/agent-harness
pip install -e .
cli-anything-sonarr --help
```

### Radarr CLI

Manage movies, download queues, and quality profiles.

```bash
cd radarr/agent-harness
pip install -e .
cli-anything-radarr --help
```

## Features

### Sonarr
- ✅ List and search series
- ✅ Add/remove series
- ✅ Manage episodes
- ✅ Monitor quality profiles
- ✅ Check download queue
- ✅ System status
- ✅ JSON output support

### Radarr
- ✅ List and search movies
- ✅ Add/remove movies
- ✅ Monitor quality profiles
- ✅ Check download queue
- ✅ System status
- ✅ JSON output support

## Configuration

Each CLI supports configuration via:
- Interactive setup: `cli-anything-sonarr config save`
- Environment variables: `SONARR_HOST`, `SONARR_PORT`, `SONARR_API_KEY`
- Config file: `~/.config/cli-anything/sonarr/config.json`

## Development

### Running Tests

```bash
# Sonarr tests
cd sonarr/agent-harness
pytest cli_anything/sonarr/tests/

# Radarr tests
cd radarr/agent-harness
pytest cli_anything/radarr/tests/
```

### Structure

```
sonarr/
├── agent-harness/
│   ├── setup.py
│   ├── MANIFEST.in
│   └── cli_anything/sonarr/
│       ├── sonarr_cli.py          # Main CLI entry point
│       ├── core/
│       │   ├── client.py          # API client
│       │   └── config.py          # Configuration manager
│       └── tests/
└── README.md

radarr/
├── agent-harness/
│   ├── setup.py
│   ├── MANIFEST.in
│   └── cli_anything/radarr/
│       ├── radarr_cli.py          # Main CLI entry point
│       ├── core/
│       │   ├── client.py          # API client
│       │   └── config.py          # Configuration manager
│       └── tests/
└── README.md
```

## Requirements

- Python 3.10+
- requests
- click
- prompt-toolkit

## License

See LICENSE file for details.
