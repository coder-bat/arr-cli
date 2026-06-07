# Sonarr Agent Skills

## Overview

These skills enable AI agents to control Sonarr (TV series manager) from the command line.

## Quick Start

```bash
# Install
pip install cli-anything-sonarr

# Configure
cli-anything-sonarr config save

# List series
cli-anything-sonarr series list --json
```

## Core Skills

### Series Management

#### List All Series
```bash
cli-anything-sonarr series list [--json]
```
Returns all monitored series with status information.

#### Search for Series
```bash
cli-anything-sonarr series search "Breaking Bad" [--json]
```
Search TVDB database for series by name.

#### Add a Series
```bash
cli-anything-sonarr series add <tvdb_id> [--quality-profile ID] [--root-folder /path] [--json]
```
Add a new series to monitor.

**Example:**
```bash
cli-anything-sonarr series add 81189  # Breaking Bad
```

### Episode Management

#### Search for Episode
```bash
cli-anything-sonarr episode search <episode_id> [--json]
```
Trigger manual search for a specific episode.

### Queue Management

#### List Download Queue
```bash
cli-anything-sonarr queue list [--json]
```
Display current download queue items.

**Response shape (Sonarr v3):** the client unwraps the paginated envelope
that `/api/v3/queue` returns, so `--json` gives you a flat list of
download-client records. Each record has top-level fields like
`title` (the release name, e.g. `"[Erai-raws] One Piece - 1162 [1080p]"`),
`seriesId`, `episodeId`, `seasonNumber` (as a string), `size` (bytes),
`status` (`downloading`, `paused`, `completed`, `downloadClientUnavailable`),
`timeleft`, `sizeleft`, `indexer`, `protocol`. A nested `series` and
`episode` object appears only after the download has been linked to a
library entry, so don't rely on those existing.

**Note:** Sonarr v3 paginates `/queue` with default `pageSize=20`. The
CLI returns the first page only. For a full report across many items,
call the API directly with `?pageSize=500`.

### System Operations

#### Check System Status
```bash
cli-anything-sonarr status show [--json]
```
Get Sonarr version and system information.

#### Test Connection
```bash
cli-anything-sonarr test
```
Verify connection to Sonarr server.

## Configuration

### Environment Variables
- `SONARR_HOST` - Server hostname (default: localhost)
- `SONARR_PORT` - Server port (default: 8989)
- `SONARR_API_KEY` - API key for authentication
- `SONARR_USE_SSL` - Use HTTPS (default: false)

### Interactive Configuration
```bash
cli-anything-sonarr config save
```

### View Configuration
```bash
cli-anything-sonarr config show
```

## Interactive Mode

Run without arguments to start interactive REPL:
```bash
cli-anything-sonarr
# sonarr> series list
# sonarr> series search "The Office"
# sonarr> queue list
# sonarr> exit
```

## JSON Output for Agents

All commands support `--json` for machine-readable output:

```bash
cli-anything-sonarr series list --json
```

Output example:
```json
[
  {
    "id": 1,
    "tvdbId": 81189,
    "title": "Breaking Bad",
    "status": "continuing",
    "seasonCount": 5
  }
]
```

## API Endpoints

Sonarr uses REST API v3 at `http://localhost:8989/api/v3`

### Series Endpoints
- `GET /series` - List all series
- `POST /series` - Add new series
- `DELETE /series/{id}` - Remove series
- `GET /series/lookup?term=...` - Search series

### Episode Endpoints
- `GET /episode?seriesId=...` - Get episodes for series
- `POST /command` - Trigger search commands

### Queue & History
- `GET /queue` - Download queue
- `GET /history` - Download history

## Common Use Cases

### Find and Add a Series
```bash
# Search for series
cli-anything-sonarr series search "The Office"

# Add using TVDB ID
cli-anything-sonarr series add 70998
```

### Monitor Specific Episode
```bash
# Search for episode by ID
cli-anything-sonarr episode search 12345
```

### Check Download Status
```bash
# List queue
cli-anything-sonarr queue list --json
```

## Agent Workflows

### Auto-Monitor Series
```bash
# Search → Extract TVDB ID → Add to Sonarr
cli-anything-sonarr series search "$SHOW_NAME" --json | jq '.[0].tvdbId' | xargs -I {} cli-anything-sonarr series add {}
```

### Batch Status Check
```bash
# Get all series status in JSON
cli-anything-sonarr series list --json | jq '.[] | {title, status}'
```

## Troubleshooting

### Connection Refused
```bash
cli-anything-sonarr test
# Check SONARR_HOST and SONARR_PORT environment variables
```

### API Key Invalid
```bash
cli-anything-sonarr config save
# Re-enter valid API key from Sonarr Settings
```

### Permission Denied
Verify Sonarr API key has sufficient permissions in Sonarr Settings → Auth.

## Resources

- [Sonarr Wiki](https://wiki.servarr.com/sonarr/)
- [API Documentation](https://sonarr.tv/)
- [GitHub Repository](https://github.com/Sonarr/Sonarr)
