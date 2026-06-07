"""Main CLI entry point for Radarr."""
import click
import json
import sys
from typing import Optional
from .core.client import RadarrAPIClient
from .core.config import RadarrConfig
from .core.repl import RadarrREPL


def get_client(host: Optional[str] = None, port: Optional[int] = None, api_key: Optional[str] = None) -> RadarrAPIClient:
    """Get configured Radarr API client."""
    host = host or RadarrConfig.get_host()
    port = port or RadarrConfig.get_port()
    api_key = api_key or RadarrConfig.get_api_key()
    use_ssl = RadarrConfig.get_use_ssl()
    return RadarrAPIClient(host=host, port=port, api_key=api_key, use_ssl=use_ssl)


@click.group()
@click.pass_context
def cli(ctx):
    """Radarr CLI - Manage movies from the command line."""
    ctx.ensure_object(dict)


@cli.group()
def config():
    """Manage configuration."""
    pass


@config.command()
@click.option("--host", prompt="Radarr host", default="localhost")
@click.option("--port", prompt="Radarr port", type=int, default=7878)
@click.option("--api-key", prompt="API key", hide_input=True)
@click.option("--use-ssl", is_flag=True, default=False)
def save(host, port, api_key, use_ssl):
    """Save Radarr configuration."""
    RadarrConfig.set_setting("host", host)
    RadarrConfig.set_setting("port", str(port))
    RadarrConfig.set_setting("api_key", api_key)
    RadarrConfig.set_setting("use_ssl", str(use_ssl))
    click.echo("Configuration saved successfully!")


@config.command()
def show():
    """Show current configuration."""
    host = RadarrConfig.get_host()
    port = RadarrConfig.get_port()
    use_ssl = RadarrConfig.get_use_ssl()
    click.echo(f"Host: {host}")
    click.echo(f"Port: {port}")
    click.echo(f"Use SSL: {use_ssl}")


@cli.group()
def movie():
    """Manage movies."""
    pass


@movie.command("list")
@click.option("--json", "output_json", is_flag=True, help="Output as JSON")
def list_movies(output_json):
    """List all movies."""
    try:
        client = get_client()
        movies = client.get_movies()
        
        if output_json:
            click.echo(json.dumps(movies, indent=2))
        else:
            if not movies:
                click.echo("No movies found.")
                return
            
            for m in movies:
                title = m.get("title", "Unknown")
                tmdb_id = m.get("tmdbId", "N/A")
                year = m.get("year", "N/A")
                status = m.get("status", "Unknown")
                click.echo(f"• {title} ({year}) - ID: {m.get('id')}, TMDB: {tmdb_id}, Status: {status}")
    except Exception as e:
        click.secho(f"Error: {str(e)}", fg="red")


@movie.command("search")
@click.argument("term")
@click.option("--json", "output_json", is_flag=True, help="Output as JSON")
def search_movie(term, output_json):
    """Search for a movie."""
    try:
        client = get_client()
        results = client.search_movie(term)
        
        if output_json:
            click.echo(json.dumps(results, indent=2))
        else:
            if not results:
                click.echo("No results found.")
                return
            
            for r in results:
                title = r.get("title", "Unknown")
                tmdb_id = r.get("tmdbId", "N/A")
                year = r.get("year", "Unknown")
                click.echo(f"• {title} ({year}) - TMDB ID: {tmdb_id}")
    except Exception as e:
        click.secho(f"Error: {str(e)}", fg="red")


@movie.command("add")
@click.argument("tmdb_id", type=int)
@click.option("--quality-profile", type=int, default=1, help="Quality profile ID")
@click.option("--root-folder", default="/movies", help="Root folder path")
@click.option(
    "--no-search/--search",
    default=True,
    help="Whether to search for the movie after add",
)
@click.option("--json", "output_json", is_flag=True, help="Output as JSON")
def add_movie(tmdb_id, quality_profile, root_folder, no_search, output_json):
    """Add a movie."""
    try:
        client = get_client()
        result = client.add_movie(
            tmdb_id,
            quality_profile_id=quality_profile,
            root_folder_path=root_folder,
            search_for_movie=not no_search,
        )
        
        if output_json:
            click.echo(json.dumps(result, indent=2))
        else:
            title = result.get("title", "Unknown")
            click.secho(f"Movie '{title}' added successfully!", fg="green")
    except Exception as e:
        click.secho(f"Error: {str(e)}", fg="red")


@cli.group()
def queue():
    """Manage download queue."""
    pass


@queue.command("list")
@click.option("--json", "output_json", is_flag=True, help="Output as JSON")
def list_queue(output_json):
    """List download queue."""
    try:
        client = get_client()
        items = client.get_queue()
        
        if output_json:
            click.echo(json.dumps(items, indent=2))
        else:
            if not items:
                click.echo("Queue is empty.")
                return
            
            for item in items:
                title = (
                    item.get("movie", {}).get("title")
                    or item.get("title")
                    or "Unknown"
                )
                progress = item.get("status", "Unknown")
                # Queue entries are download-client records; show size if
                # the movie link isn't there yet.
                if item.get("movie"):
                    click.echo(f"• {title} - {progress}")
                else:
                    size_gb = (item.get("size", 0) or 0) / (1024 ** 3)
                    click.echo(f"• {title} ({size_gb:.1f} GB) - {progress}")
    except Exception as e:
        click.secho(f"Error: {str(e)}", fg="red")


@cli.group()
def status():
    """System status."""
    pass


@status.command("show")
@click.option("--json", "output_json", is_flag=True, help="Output as JSON")
def show_status(output_json):
    """Show system status."""
    try:
        client = get_client()
        status_info = client.get_system_status()
        
        if output_json:
            click.echo(json.dumps(status_info, indent=2))
        else:
            version = status_info.get("version", "Unknown")
            os_version = status_info.get("osVersion", "Unknown")
            click.echo(f"Radarr Version: {version}")
            click.echo(f"OS: {os_version}")
    except Exception as e:
        click.secho(f"Error: {str(e)}", fg="red")


@cli.command()
def test():
    """Test connection to Radarr."""
    try:
        client = get_client()
        if client.test_connection():
            click.secho("✓ Connection successful!", fg="green")
        else:
            click.secho("✗ Connection failed!", fg="red")
    except Exception as e:
        click.secho(f"✗ Connection failed: {str(e)}", fg="red")


def main():
    """Entry point."""
    # If no arguments provided, start interactive REPL mode
    if len(sys.argv) == 1:
        try:
            client = get_client()
            repl = RadarrREPL(client)
            repl.run()
        except Exception as e:
            click.secho(f"Error: {str(e)}", fg="red")
    else:
        cli(obj={})


if __name__ == "__main__":
    main()
