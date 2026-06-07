# cli-anything-radarr

CLI harness for Radarr - manage movies from the command line or via agents.

## Prerequisites

Radarr must be running. Install:

```bash
# Docker
docker run --name radarr -p 7878:7878 linuxserver/radarr

# Or manually from https://radarr.video/
```

## Installation

```bash
cd agent-harness
pip install -e .
cli-anything-radarr --help
```

## Configuration

```bash
# Interactive setup
cli-anything-radarr config save

# Or set environment variables
export RADARR_HOST=localhost
export RADARR_PORT=7878
export RADARR_API_KEY=your_api_key
```

## Usage

```bash
# Test connection
cli-anything-radarr test

# List all movies
cli-anything-radarr movie list

# Search for a movie
cli-anything-radarr movie search "The Matrix"

# Add a movie by TMDB ID
cli-anything-radarr movie add 603

# Check download queue
cli-anything-radarr queue list

# System status
cli-anything-radarr status show

# JSON output
cli-anything-radarr movie list --json
```

## Configuration File

Configuration is stored at: `~/.config/cli-anything/radarr/config.json`

## Environment Variables

- `RADARR_HOST` - Radarr server hostname (default: localhost)
- `RADARR_PORT` - Radarr server port (default: 7878)
- `RADARR_API_KEY` - API key for authentication
- `RADARR_USE_SSL` - Use HTTPS (default: false)
