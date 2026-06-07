# CLI-Hub Registry Submission

## Sonarr CLI

**Name:** cli-anything-sonarr  
**Version:** 1.0.0  
**Description:** CLI harness for Sonarr - manage TV series from the command line  
**Keywords:** sonarr, tv, pvr, series, episodes, automation

### Installation

```bash
pip install cli-anything-sonarr
```

### Quick Start

```bash
# Configure
cli-anything-sonarr config save

# List series
cli-anything-sonarr series list

# Search for a series
cli-anything-sonarr series search "Breaking Bad"

# Add a series by TVDB ID
cli-anything-sonarr series add 81189

# Interactive mode
cli-anything-sonarr
```

### Features

- ✅ List and search TV series
- ✅ Add/remove series to monitor
- ✅ Manage episode searches
- ✅ Monitor download queue
- ✅ Check quality profiles
- ✅ System status
- ✅ JSON output support
- ✅ Interactive REPL mode
- ✅ Environment variable configuration

### Requirements

- Python 3.10+
- Sonarr instance running
- Valid Sonarr API key

### Configuration

```bash
# Interactive setup
cli-anything-sonarr config save

# Environment variables
export SONARR_HOST=localhost
export SONARR_PORT=8989
export SONARR_API_KEY=your_api_key
```

### Documentation

See `agent-harness/cli_anything/sonarr/skills/SONARR_AGENT_SKILLS.md` for comprehensive agent integration guide.

---

## Radarr CLI

**Name:** cli-anything-radarr  
**Version:** 1.0.0  
**Description:** CLI harness for Radarr - manage movies from the command line  
**Keywords:** radarr, movies, pvr, automation

### Installation

```bash
pip install cli-anything-radarr
```

### Quick Start

```bash
# Configure
cli-anything-radarr config save

# List movies
cli-anything-radarr movie list

# Search for a movie
cli-anything-radarr movie search "The Matrix"

# Add a movie by TMDB ID
cli-anything-radarr movie add 603

# Interactive mode
cli-anything-radarr
```

### Features

- ✅ List and search movies
- ✅ Add/remove movies to monitor
- ✅ Monitor download queue
- ✅ Check quality profiles
- ✅ System status
- ✅ JSON output support
- ✅ Interactive REPL mode
- ✅ Environment variable configuration

### Requirements

- Python 3.10+
- Radarr instance running
- Valid Radarr API key

### Configuration

```bash
# Interactive setup
cli-anything-radarr config save

# Environment variables
export RADARR_HOST=localhost
export RADARR_PORT=7878
export RADARR_API_KEY=your_api_key
```

### Documentation

See `agent-harness/cli_anything/radarr/skills/RADARR_AGENT_SKILLS.md` for comprehensive agent integration guide.
