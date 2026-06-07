"""Interactive REPL for Radarr CLI."""
import click
from prompt_toolkit import PromptSession
from prompt_toolkit.completion import WordCompleter
from prompt_toolkit.styles import Style
from .client import RadarrAPIClient
from .config import RadarrConfig
import shlex
import json


class RadarrREPL:
    """Interactive REPL for Radarr."""

    def __init__(self, client: RadarrAPIClient):
        """Initialize REPL with API client."""
        self.client = client
        self.session = PromptSession()
        self.style = Style.from_dict({
            'prompt': 'ansi_cyan bold',
        })

    def get_completer(self):
        """Get word completer for commands."""
        commands = [
            'help', 'exit', 'quit',
            'movie list', 'movie search', 'movie add', 'movie info',
            'queue list', 'queue clear',
            'profile list',
            'history list',
            'status', 'test',
            'config show',
        ]
        return WordCompleter(commands, meta_dict={
            'movie list': 'List all movies',
            'movie search': 'Search for movie',
            'movie add': 'Add a movie',
            'queue list': 'Show download queue',
            'status': 'Show system status',
            'test': 'Test connection',
        })

    def handle_movie_list(self, args):
        """Handle movie list command."""
        json_output = '--json' in args
        try:
            movies = self.client.get_movies()
            if json_output:
                click.echo(json.dumps(movies, indent=2))
            else:
                if not movies:
                    click.echo("No movies found.")
                else:
                    for m in movies:
                        title = m.get("title", "Unknown")
                        year = m.get("year", "")
                        status = m.get("status", "Unknown")
                        click.echo(f"  • {title} ({year}) - {status}")
        except Exception as e:
            click.secho(f"Error: {str(e)}", fg="red")

    def handle_movie_search(self, args):
        """Handle movie search command."""
        if len(args) < 2:
            click.secho("Usage: movie search <term>", fg="yellow")
            return
        term = ' '.join(args[1:]).strip('"\'')
        json_output = '--json' in args
        try:
            results = self.client.search_movie(term)
            if json_output:
                click.echo(json.dumps(results, indent=2))
            else:
                if not results:
                    click.echo(f"No results for '{term}'")
                else:
                    for r in results:
                        title = r.get("title", "Unknown")
                        year = r.get("year", "")
                        tmdb_id = r.get("tmdbId", "N/A")
                        click.echo(f"  • {title} ({year}) - TMDB: {tmdb_id}")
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
                        title = item.get("movie", {}).get("title", "Unknown")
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
  movie list                - List all movies
  movie search <term>       - Search for a movie
  movie add <tmdb_id>       - Add a movie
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
        click.secho("Radarr CLI - Interactive Mode (type 'help' for commands)", fg="cyan")
        
        while True:
            try:
                cmd = self.session.prompt(
                    "radarr> ",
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
                        click.secho("✓ Connected to Radarr", fg="cyan")
                    else:
                        click.secho("✗ Connection failed", fg="red")
                    continue
                
                args = shlex.split(cmd)
                if not args:
                    continue
                
                if args[0] == 'movie':
                    if len(args) > 1:
                        if args[1] == 'list':
                            self.handle_movie_list(args)
                        elif args[1] == 'search':
                            self.handle_movie_search(args)
                    else:
                        click.secho("Usage: movie <list|search|add>", fg="yellow")
                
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
