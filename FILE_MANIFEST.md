# File Manifest - Sonarr & Radarr CLI

## Root Project Files

| File | Purpose |
|------|---------|
| `README.md` | Main project documentation |
| `LICENSE` | MIT License |
| `CONTRIBUTING.md` | Development guide |
| `QUICK_START.md` | 5-minute setup guide |
| `PROJECT_SUMMARY.md` | Comprehensive project overview |
| `CLI_HUB_SUBMISSION.md` | Registry submission information |
| `FILE_MANIFEST.md` | This file |

## Sonarr Harness

### Setup & Configuration
- `sonarr/README.md` - Sonarr-specific documentation
- `sonarr/agent-harness/setup.py` - Package configuration
- `sonarr/agent-harness/MANIFEST.in` - Package manifest

### Source Code
- `sonarr/agent-harness/cli_anything/__init__.py` - Namespace package
- `sonarr/agent-harness/cli_anything/sonarr/__init__.py` - Package init
- `sonarr/agent-harness/cli_anything/sonarr/sonarr_cli.py` - Main CLI entry point
- `sonarr/agent-harness/cli_anything/sonarr/README.md` - Sonarr package README

### Core Modules
- `sonarr/agent-harness/cli_anything/sonarr/core/__init__.py` - Core package init
- `sonarr/agent-harness/cli_anything/sonarr/core/client.py` - REST API wrapper
- `sonarr/agent-harness/cli_anything/sonarr/core/config.py` - Configuration management
- `sonarr/agent-harness/cli_anything/sonarr/core/repl.py` - Interactive REPL

### Skills & Documentation
- `sonarr/agent-harness/cli_anything/sonarr/skills/SONARR_AGENT_SKILLS.md` - Agent integration guide

### Tests
- `sonarr/agent-harness/cli_anything/sonarr/tests/__init__.py` - Tests package init
- `sonarr/agent-harness/cli_anything/sonarr/tests/test_core.py` - Unit tests (6 tests)

### Utilities
- `sonarr/agent-harness/cli_anything/sonarr/utils/__init__.py` - Utils package init

## Radarr Harness

### Setup & Configuration
- `radarr/README.md` - Radarr-specific documentation
- `radarr/agent-harness/setup.py` - Package configuration
- `radarr/agent-harness/MANIFEST.in` - Package manifest

### Source Code
- `radarr/agent-harness/cli_anything/__init__.py` - Namespace package
- `radarr/agent-harness/cli_anything/radarr/__init__.py` - Package init
- `radarr/agent-harness/cli_anything/radarr/radarr_cli.py` - Main CLI entry point
- `radarr/agent-harness/cli_anything/radarr/README.md` - Radarr package README

### Core Modules
- `radarr/agent-harness/cli_anything/radarr/core/__init__.py` - Core package init
- `radarr/agent-harness/cli_anything/radarr/core/client.py` - REST API wrapper
- `radarr/agent-harness/cli_anything/radarr/core/config.py` - Configuration management
- `radarr/agent-harness/cli_anything/radarr/core/repl.py` - Interactive REPL

### Skills & Documentation
- `radarr/agent-harness/cli_anything/radarr/skills/RADARR_AGENT_SKILLS.md` - Agent integration guide

### Tests
- `radarr/agent-harness/cli_anything/radarr/tests/__init__.py` - Tests package init
- `radarr/agent-harness/cli_anything/radarr/tests/test_core.py` - Unit tests (6 tests)

### Utilities
- `radarr/agent-harness/cli_anything/radarr/utils/__init__.py` - Utils package init

## Generated Files (auto-created)

### Sonarr
- `sonarr/agent-harness/.pytest_cache/` - Pytest cache
- `sonarr/agent-harness/cli_anything_sonarr.egg-info/` - Package metadata

### Radarr
- `radarr/agent-harness/.pytest_cache/` - Pytest cache
- `radarr/agent-harness/cli_anything_radarr.egg-info/` - Package metadata

## File Statistics

| Category | Count | Files |
|----------|-------|-------|
| **Python Source** | 22 | `.py` files |
| **Documentation** | 12 | `.md` files |
| **Configuration** | 2 | `setup.py`, `MANIFEST.in` |
| **License** | 1 | `LICENSE` |
| **Test Files** | 2 | `test_core.py` |
| **Total Files** | ~40 | (including generated) |

## Key File Purposes

### Entry Points
- `sonarr_cli.py` - Launches CLI or REPL for Sonarr
- `radarr_cli.py` - Launches CLI or REPL for Radarr

### API Wrappers
- `client.py` - Wraps Sonarr/Radarr REST API v3
- 10+ methods per client for series/movie management

### Configuration
- `config.py` - Manages config files + environment variables
- 6+ methods for config management

### Interactive Shell
- `repl.py` - Provides REPL with auto-completion
- Command parsing and formatted output

### Testing
- `test_core.py` - 6 unit tests per harness
- Mock-based API testing
- Config file I/O testing

## Documentation Files Purposes

| File | Purpose | Audience |
|------|---------|----------|
| `README.md` | Project overview | Everyone |
| `QUICK_START.md` | 5-minute setup | Users |
| `CONTRIBUTING.md` | Development guide | Developers |
| `SONARR_AGENT_SKILLS.md` | Agent integration | AI agents |
| `RADARR_AGENT_SKILLS.md` | Agent integration | AI agents |
| `PROJECT_SUMMARY.md` | Detailed overview | Project managers |
| `CLI_HUB_SUBMISSION.md` | Registry info | Contributors |
| `FILE_MANIFEST.md` | This file | File reference |

## Installation Files

### Required by Setup
- `setup.py` - Package metadata and dependencies
- `MANIFEST.in` - Files to include in distribution
- `__init__.py` files - Package markers

### Generated During Install
- `.egg-info/` - Package metadata
- `dist/` - Distribution files (if built)
- `build/` - Build files (if built)

## Quick File Reference

### To understand the CLI:
1. Start with `README.md`
2. See `QUICK_START.md` for usage
3. Review `sonarr_cli.py` / `radarr_cli.py` for commands

### To develop features:
1. Read `CONTRIBUTING.md`
2. Check `client.py` for API methods
3. Look at `test_core.py` for testing patterns
4. Review `repl.py` for interactive shell

### For agent integration:
1. Read `SONARR_AGENT_SKILLS.md` / `RADARR_AGENT_SKILLS.md`
2. Use `--json` flag for output
3. Parse JSON responses

### For registry submission:
1. Check `CLI_HUB_SUBMISSION.md`
2. Ensure all files are in place
3. Follow PR instructions

## Version History

- **v1.0.0** (2024-06-07)
  - Initial release
  - Both Sonarr and Radarr CLIs
  - REPL interactive mode
  - Complete documentation
  - 12/12 tests passing
  - Production ready

---

**Last Updated**: 2024-06-07  
**Total Files**: ~40 (including generated)  
**Status**: Production Ready ✅
