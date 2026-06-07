"""Interactive REPL for Sonarr CLI."""
import click
from prompt_toolkit import PromptSession
from prompt_toolkit.completion import WordCompleter
from prompt_toolkit.styles import Style
from .client import SonarrAPIClient
from .config import SonarrConfig
import shlex
import json


class SonarrREPL:
    """Interactive REPL for Sonarr."""

    def __init__(self, client: SonarrAPIClient):
        """Initialize REPL with API client."""
        self.client = client
        self.session = PromptSession()
        self.style = Style.from_dict({
            'prompt': 'ansi_green bold',
        })

    def get_completer(self):
        """Get word completer for commands."""
        commands = [
            'help', 'exit', 'quit',
            'series list', 'series search', 'series add', 'series info',
            'episode list', 'episode search',
            'queue list', 'queue clear',
            'profile list',
            'history list',
            'status', 'test',
            'config show',
        ]
        return WordCompleter(commands, meta_dict={
            'series list': 'List all series',
            'series search': 'Search for series',
            'series add': 'Add a series',
            'episode search': 'Search for episode',
            'queue list': 'Show download queue',
            'status': 'Show system status',
            'test': 'Test connection',
        })

    def handle_series_list(self, args):
        """Handle series list command."""
        json_output = '--json' in args
        try:
            series_list = self.client.get_series()
            if json_output:
                click.echo(json.dumps(series_list, indent=2))
            else:
                if not series_list:
                    click.echo("No series found.")
                else:
                    for s in series_list:
                        title = s.get("title", "Unknown")
                        status = s.get("status", "Unknown")
                        click.echo(f"  • {title} ({status})")
        except Exception as e:
            click.secho(f"Error: {str(e)}", fg="red")

    def handle_series_search(self, args):
        """Handle series search command."""
        if len(args) < 2:
            click.secho("Usage: series search <term>", fg="yellow")
            return
        term = ' '.join(args[1:]).strip('"\'')
        json_output = '--json' in args
        try:
            results = self.client.search_series(term)
            if json_output:
                click.echo(json.dumps(results, indent=2))
            else:
                if not results:
                    click.echo(f"No results for '{term}'")
                else:
                    for r in results:
                        title = r.get("title", "Unknown")
                        year = r.get("year", "")
                        tvdb_id = r.get("tvdbId", "N/A")
                        click.echo(f"  • {title} ({year}) - TVDB: {tvdb_id}")
        except Exception as e:
            click.secho(f"Error: {str(e)}", fg="red")

    def handle_queue_list(self, args):
        """Handle queue list command."""
        json_output = '--json' in args
        try:
            items = self.client.get_queue()
            if json_output:
                click.echo(json.dumps(items, indent=2))
            else:
                if not items:
                    click.echo("Queue is empty.")
                else:
                    for item in items:
                        title = item.get("series", {}).get("title", "Unknown")
                        status = item.get("status", "Unknown")
                        click.echo(f"  • {title} - {status}")
        except Exception as e:
            click.secho(f"Error: {str(e)}", fg="red")

    def handle_status(self, args):
        """Handle status command."""
        json_output = '--json' in args
        try:
            status_info = self.client.get_system_status()
            if json_output:
                click.echo(json.dumps(status_info, indent=2))
            else:
                version = status_info.get("version", "Unknown")
                os_version = status_info.get("osVersion", "Unknown")
                click.echo(f"  Version: {version}")
                click.echo(f"  OS: {os_version}")
        except Exception as e:
            click.secho(f"Error: {str(e)}", fg="red")

    def handle_help(self):
        """Show help message."""
        help_text = """
Available Commands:
  series list               - List all series
  series search <term>      - Search for a series
  series add <tvdb_id>      - Add a series
  episode search <id>       - Search for episode
  queue list                - Show download queue
  profile list              - List quality profiles
  history list              - Show history
  status                    - Show system status
  test                      - Test connection
  config show               - Show configuration
  help                      - Show this help
  exit/quit                 - Exit REPL
        """
        click.echo(help_text)

    def run(self):
        """Run the interactive REPL."""
        click.secho("Sonarr CLI - Interactive Mode (type 'help' for commands)", fg="green")
        
        while True:
            try:
                cmd = self.session.prompt(
                    "sonarr> ",
                    completer=self.get_completer(),
                    style=self.style
                ).strip()
                
                if not cmd:
                    continue
                
                if cmd in ('exit', 'quit'):
                    click.echo("Goodbye!")
                    break
                
                if cmd == 'help':
                    self.handle_help()
                    continue
                
                if cmd == 'test':
                    if self.client.test_connection():
                        click.secho("✓ Connected to Sonarr", fg="green")
                    else:
                        click.secho("✗ Connection failed", fg="red")
                    continue
                
                args = shlex.split(cmd)
                if not args:
                    continue
                
                if args[0] == 'series':
                    if len(args) > 1:
                        if args[1] == 'list':
                            self.handle_series_list(args)
                        elif args[1] == 'search':
                            self.handle_series_search(args)
                    else:
                        click.secho("Usage: series <list|search|add>", fg="yellow")
                
                elif args[0] == 'queue':
                    if len(args) > 1 and args[1] == 'list':
                        self.handle_queue_list(args)
                    else:
                        click.secho("Usage: queue list", fg="yellow")
                
                elif args[0] == 'status':
                    self.handle_status(args)
                
                else:
                    click.secho(f"Unknown command: {args[0]} (type 'help' for available commands)", fg="yellow")
            
            except KeyboardInterrupt:
                click.echo("\nUse 'exit' or 'quit' to exit")
            except Exception as e:
                click.secho(f"Error: {str(e)}", fg="red")
