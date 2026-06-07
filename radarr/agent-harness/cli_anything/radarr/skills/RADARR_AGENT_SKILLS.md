# Radarr Agent Skills

## Overview

These skills enable AI agents to control Radarr (movie manager) from the command line.

## Quick Start

```bash
# Install
pip install cli-anything-radarr

# Configure
cli-anything-radarr config save

# List movies
cli-anything-radarr movie list --json
```

## Core Skills

### Movie Management

#### List All Movies
```bash
cli-anything-radarr movie list [--json]
```
Returns all monitored movies with status information.

#### Search for Movies
```bash
cli-anything-radarr movie search "The Matrix" [--json]
```
Search TMDB database for movies by name.

#### Add a Movie
```bash
cli-anything-radarr movie add <tmdb_id> [--quality-profile ID] [--root-folder /path] [--json]
```
Add a new movie to monitor.

**Example:**
```bash
cli-anything-radarr movie add 603  # The Matrix
```

### Queue Management

#### List Download Queue
```bash
cli-anything-radarr queue list [--json]
```
Display current download queue items.

**Response shape (Radarr v3):** the client unwraps the paginated envelope
that `/api/v3/queue` returns, so `--json` gives you a flat list of
download-client records. Each record has top-level fields like
`title` (the release name, e.g. `"Movie.Name.2025.1080p.WEBRip.x264"`),
`movieId`, `size` (bytes), `status` (`downloading`, `paused`, `completed`,
`downloadClientUnavailable`), `timeleft`, `sizeleft`, `indexer`,
`protocol`. A nested `movie` object appears only after the download has
been linked to a library entry, so don't rely on it existing.

**Note:** Radarr v3 paginates `/queue` with default `pageSize=20`. The
CLI returns the first page only. For a full report, call the API
directly with `?pageSize=500`.

### System Operations

#### Check System Status
```bash
cli-anything-radarr status show [--json]
```
Get Radarr version and system information.

#### Test Connection
```bash
cli-anything-radarr test
```
Verify connection to Radarr server.

## Configuration

### Environment Variables
- `RADARR_HOST` - Server hostname (default: localhost)
- `RADARR_PORT` - Server port (default: 7878)
- `RADARR_API_KEY` - API key for authentication
- `RADARR_USE_SSL` - Use HTTPS (default: false)

### Interactive Configuration
```bash
cli-anything-radarr config save
```

### View Configuration
```bash
cli-anything-radarr config show
```

## Interactive Mode

Run without arguments to start interactive REPL:
```bash
cli-anything-radarr
# radarr> movie list
# radarr> movie search "Inception"
# radarr> queue list
# radarr> exit
```

## JSON Output for Agents

All commands support `--json` for machine-readable output:

```bash
cli-anything-radarr movie list --json
```

Output example:
```json
[
  {
    "id": 1,
    "tmdbId": 603,
    "title": "The Matrix",
    "year": 1999,
    "status": "monitored"
  }
]
```

## API Endpoints

Radarr uses REST API v3 at `http://localhost:7878/api/v3`

### Movie Endpoints
- `GET /movie` - List all movies
- `POST /movie` - Add new movie
- `DELETE /movie/{id}` - Remove movie
- `GET /movie/lookup?term=...` - Search movies

### Queue & History
- `GET /queue` - Download queue
- `GET /history` - Download history
- `POST /command` - Trigger search commands

## Common Use Cases

### Find and Add a Movie
```bash
# Search for movie
cli-anything-radarr movie search "Inception"

# Add using TMDB ID
cli-anything-radarr movie add 27205
```

### Monitor Quality
```bash
# Check all movies
cli-anything-radarr movie list --json | jq '.[] | {title, status}'
```

### Check Download Status
```bash
# List queue
cli-anything-radarr queue list --json
```

## Agent Workflows

### Auto-Monitor Movie
```bash
# Search → Extract TMDB ID → Add to Radarr
cli-anything-radarr movie search "$MOVIE_NAME" --json | jq '.[0].tmdbId' | xargs -I {} cli-anything-radarr movie add {}
```

### Batch Status Check
```bash
# Get all movies in JSON
cli-anything-radarr movie list --json | jq '.[] | {title, year, status}'
```

### Find Movies by Year
```bash
# Search and filter by year
cli-anything-radarr movie search "2024" --json | jq '.[] | select(.year == 2024)'
```

## Troubleshooting

### Connection Refused
```bash
cli-anything-radarr test
# Check RADARR_HOST and RADARR_PORT environment variables
```

### API Key Invalid
```bash
cli-anything-radarr config save
# Re-enter valid API key from Radarr Settings
```

### Permission Denied
Verify Radarr API key has sufficient permissions in Radarr Settings → Auth.

## Resources

- [Radarr Wiki](https://wiki.servarr.com/radarr/)
- [API Documentation](https://radarr.video/)
- [GitHub Repository](https://github.com/Radarr/Radarr)
