# cli-anything-sonarr

CLI harness for Sonarr - manage TV series from the command line or via agents.

## Prerequisites

Sonarr must be running. Install:

```bash
# Docker
docker run --name sonarr -p 8989:8989 linuxserver/sonarr

# Or manually from https://sonarr.tv/
```

## Installation

```bash
cd agent-harness
pip install -e .
cli-anything-sonarr --help
```

## Configuration

```bash
# Interactive setup
cli-anything-sonarr config save

# Or set environment variables
export SONARR_HOST=localhost
export SONARR_PORT=8989
export SONARR_API_KEY=your_api_key
```

## Usage

```bash
# Test connection
cli-anything-sonarr test

# List all series
cli-anything-sonarr series list

# Search for a series
cli-anything-sonarr series search "Breaking Bad"

# Add a series by TVDB ID
cli-anything-sonarr series add 81189

# Search for an episode
cli-anything-sonarr episode search 123

# Check download queue
cli-anything-sonarr queue list

# System status
cli-anything-sonarr status show

# JSON output
cli-anything-sonarr series list --json
```

## Configuration File

Configuration is stored at: `~/.config/cli-anything/sonarr/config.json`

## Environment Variables

- `SONARR_HOST` - Sonarr server hostname (default: localhost)
- `SONARR_PORT` - Sonarr server port (default: 8989)
- `SONARR_API_KEY` - API key for authentication
- `SONARR_USE_SSL` - Use HTTPS (default: false)
