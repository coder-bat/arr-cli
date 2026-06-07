# Contributing to Sonarr & Radarr CLI

This guide will help you get started with developing the Sonarr and Radarr CLI harnesses.

## Project Structure

```
arr-cli/
├── sonarr/
│   ├── README.md
│   └── agent-harness/
│       ├── setup.py
│       ├── MANIFEST.in
│       └── cli_anything/sonarr/
│           ├── sonarr_cli.py
│           ├── core/
│           │   ├── client.py
│           │   ├── config.py
│           │   └── repl.py
│           ├── skills/
│           │   └── SONARR_AGENT_SKILLS.md
│           └── tests/
│               └── test_core.py
└── radarr/
    ├── README.md
    └── agent-harness/
        ├── setup.py
        ├── MANIFEST.in
        └── cli_anything/radarr/
            ├── radarr_cli.py
            ├── core/
            │   ├── client.py
            │   ├── config.py
            │   └── repl.py
            ├── skills/
            │   └── RADARR_AGENT_SKILLS.md
            └── tests/
                └── test_core.py
```

## Development Setup

### 1. Install in Development Mode

```bash
# Sonarr
cd sonarr/agent-harness
pip install -e .

# Radarr
cd radarr/agent-harness
pip install -e .
```

### 2. Install Test Dependencies

```bash
pip install pytest pytest-cov
```

### 3. Run Tests

```bash
# Sonarr tests
cd sonarr/agent-harness
pytest cli_anything/sonarr/tests/ -v

# Radarr tests
cd radarr/agent-harness
pytest cli_anything/radarr/tests/ -v
```

## Architecture

### API Clients

Located in `core/client.py`, these wrap the Sonarr/Radarr REST APIs:

- `SonarrAPIClient` / `RadarrAPIClient` - Main HTTP client
- Methods for series/movie management, queue operations, status checks

### Configuration Management

Located in `core/config.py`, handles:

- Loading/saving configuration
- Environment variable overrides
- Config file storage

### Interactive REPL

Located in `core/repl.py`, provides:

- Interactive command shell
- Auto-completion
- Formatted output

### CLI Entry Points

Located in `sonarr_cli.py` / `radarr_cli.py`:

- Click-based command groups
- JSON output support
- REPL mode when no arguments provided

## Adding New Features

### Adding a New Command

1. Add API method to `core/client.py`:

```python
def get_custom_data(self) -> Dict[str, Any]:
    """Get custom data from API."""
    return self._request("GET", "custom/endpoint")
```

2. Add Click command to `sonarr_cli.py`:

```python
@cli.group()
def custom():
    """Custom commands."""
    pass

@custom.command()
@click.option("--json", "output_json", is_flag=True)
def list(output_json):
    """List custom data."""
    client = get_client()
    data = client.get_custom_data()
    # Process and output
```

3. Add REPL support in `core/repl.py`:

```python
def handle_custom_list(self, args):
    """Handle custom list command."""
    # Implementation
```

### Adding Tests

Create tests in `tests/test_core.py`:

```python
@patch("requests.Session.request")
def test_custom_operation(self, mock_request):
    """Test custom operation."""
    mock_response = Mock()
    mock_response.json.return_value = {"status": "ok"}
    mock_response.raise_for_status.return_value = None
    mock_request.return_value = mock_response
    
    client = SonarrAPIClient(host="localhost", api_key="test")
    result = client.get_custom_data()
    assert result["status"] == "ok"
```

## Coding Standards

- Follow PEP 8
- Use type hints
- Document functions with docstrings
- Keep functions focused and small
- Write tests for new functionality

## Testing

```bash
# Run all tests
pytest

# Run with coverage
pytest --cov=cli_anything

# Run specific test file
pytest cli_anything/sonarr/tests/test_core.py -v
```

## Git Workflow

1. Fork the repository
2. Create a feature branch: `git checkout -b feature/my-feature`
3. Make changes and commit: `git commit -am 'Add my feature'`
4. Push to branch: `git push origin feature/my-feature`
5. Create Pull Request with description

## CLI-Hub Registry

These harnesses are designed for the [CLI-Hub Registry](https://github.com/HKUDS/CLI-Anything/tree/main/cli-hub).

### Submission Requirements

- ✅ Complete agent skills documentation
- ✅ Unit tests with >80% coverage
- ✅ README and setup.py properly configured
- ✅ Tested with actual service instances
- ✅ JSON output support for agent integration

### Submitting to Registry

1. Ensure all tests pass
2. Update version in `setup.py`
3. Submit PR to [CLI-Anything repository](https://github.com/HKUDS/CLI-Anything)
4. Include link to this repository in PR description

## Resources

- [CLI-Anything Documentation](https://github.com/HKUDS/CLI-Anything)
- [Sonarr API](https://sonarr.tv/)
- [Radarr API](https://radarr.video/)
- [Click Documentation](https://click.palletsprojects.com/)
- [Prompt Toolkit](https://python-prompt-toolkit.readthedocs.io/)

## Support

For issues or questions:

1. Check existing GitHub issues
2. Review API documentation
3. Run tests to diagnose problems
4. Open a new issue with detailed description

## License

See LICENSE file in repository root.
