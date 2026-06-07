# Quick Start Guide - Sonarr & Radarr CLI

## Installation (5 minutes)

```bash
# Clone or navigate to arr-cli directory
cd arr-cli

# Install Sonarr CLI
cd sonarr/agent-harness
pip install -e .

# Install Radarr CLI
cd ../../radarr/agent-harness
pip install -e .
```

## Configuration (2 minutes)

### Method 1: Interactive Setup
```bash
cli-anything-sonarr config save
# Follow prompts to enter host, port, API key

cli-anything-radarr config save
# Follow prompts to enter host, port, API key
```

### Method 2: Environment Variables
```bash
export SONARR_HOST=localhost
export SONARR_PORT=8989
export SONARR_API_KEY=your_api_key

export RADARR_HOST=localhost
export RADARR_PORT=7878
export RADARR_API_KEY=your_api_key
```

## Usage Examples

### Sonarr CLI

#### Command Mode
```bash
# List all series
cli-anything-sonarr series list

# Search for a series
cli-anything-sonarr series search "Breaking Bad"

# Add a series (TVDB ID 81189 = Breaking Bad)
cli-anything-sonarr series add 81189

# Check download queue
cli-anything-sonarr queue list

# Get system status
cli-anything-sonarr status show

# Get JSON output (for agents/scripts)
cli-anything-sonarr series list --json
```

#### Interactive Mode
```bash
# Launch REPL
cli-anything-sonarr

# Inside REPL (type these commands):
sonarr> series list
sonarr> series search "The Office"
sonarr> series add 70998
sonarr> queue list
sonarr> status
sonarr> help
sonarr> exit
```

### Radarr CLI

#### Command Mode
```bash
# List all movies
cli-anything-radarr movie list

# Search for a movie
cli-anything-radarr movie search "The Matrix"

# Add a movie (TMDB ID 603 = The Matrix)
cli-anything-radarr movie add 603

# Check download queue
cli-anything-radarr queue list

# Get system status
cli-anything-radarr status show

# Get JSON output (for agents/scripts)
cli-anything-radarr movie list --json
```

#### Interactive Mode
```bash
# Launch REPL
cli-anything-radarr

# Inside REPL (type these commands):
radarr> movie list
radarr> movie search "Inception"
radarr> movie add 27205
radarr> queue list
radarr> status
radarr> help
radarr> exit
```

## Advanced Usage

### Scripting with JSON Output
```bash
# Get all series as JSON
cli-anything-sonarr series list --json > series.json

# Parse with jq
cli-anything-sonarr series list --json | jq '.[] | {title, status}'

# Search and extract TVDB ID
cli-anything-sonarr series search "Breaking Bad" --json | jq '.[0].tvdbId'
```

### Agent Integration
```bash
# Use JSON output for AI agents
MOVIE_NAME="Inception"
TMDB_ID=$(cli-anything-radarr movie search "$MOVIE_NAME" --json | jq -r '.[0].tmdbId')
cli-anything-radarr movie add $TMDB_ID
```

## Troubleshooting

### "Connection refused" error
```bash
# Test connection
cli-anything-sonarr test
cli-anything-radarr test

# Check configuration
cli-anything-sonarr config show
cli-anything-radarr config show

# Verify Sonarr is running on localhost:8989
# Verify Radarr is running on localhost:7878
```

### API Key not working
```bash
# 1. Get correct API key from service
# Sonarr: Settings → General → API Key
# Radarr: Settings → General → API Key

# 2. Update configuration
cli-anything-sonarr config save
cli-anything-radarr config save

# 3. Test connection
cli-anything-sonarr test
cli-anything-radarr test
```

### Module not found error
```bash
# Reinstall packages
pip install -e sonarr/agent-harness/
pip install -e radarr/agent-harness/

# Or upgrade
pip install --upgrade cli-anything-sonarr cli-anything-radarr
```

## Getting Help

```bash
# Show main help
cli-anything-sonarr --help
cli-anything-radarr --help

# Show command help
cli-anything-sonarr series --help
cli-anything-radarr movie --help

# In interactive mode
sonarr> help
radarr> help
```

## Common IDs Reference

### Sonarr (TVDB IDs)
- Breaking Bad: 81189
- The Office: 6091
- Game of Thrones: 121361

### Radarr (TMDB IDs)
- The Matrix: 603
- Inception: 27205
- Interstellar: 157336

## Files & Configuration

- Config location: `~/.config/cli-anything/{sonarr,radarr}/config.json`
- Logs: Check error messages in terminal
- API docs: https://sonarr.tv/ and https://radarr.video/

## Next Steps

1. **For Developers**: See `CONTRIBUTING.md`
2. **For Agents**: See `SONARR_AGENT_SKILLS.md` and `RADARR_AGENT_SKILLS.md`
3. **For Registry**: See `CLI_HUB_SUBMISSION.md`

## Support

- Issues: Check GitHub repository
- Tests: `pytest cli_anything/*/tests/`
- Docs: See README files in each harness

---

**Last Updated**: 2024-06-07
**Status**: Production Ready ✅
