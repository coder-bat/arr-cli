"""Main CLI entry point for Sonarr."""
import click
import json
import sys
from typing import Optional
from .core.client import SonarrAPIClient
from .core.config import SonarrConfig
from .core.repl import SonarrREPL


def get_client(host: Optional[str] = None, port: Optional[int] = None, api_key: Optional[str] = None) -> SonarrAPIClient:
    """Get configured Sonarr API client."""
    host = host or SonarrConfig.get_host()
    port = port or SonarrConfig.get_port()
    api_key = api_key or SonarrConfig.get_api_key()
    use_ssl = SonarrConfig.get_use_ssl()
    return SonarrAPIClient(host=host, port=port, api_key=api_key, use_ssl=use_ssl)


@click.group()
@click.pass_context
def cli(ctx):
    """Sonarr CLI - Manage TV series from the command line."""
    ctx.ensure_object(dict)


@cli.group()
def config():
    """Manage configuration."""
    pass


@config.command()
@click.option("--host", prompt="Sonarr host", default="localhost")
@click.option("--port", prompt="Sonarr port", type=int, default=8989)
@click.option("--api-key", prompt="API key", hide_input=True)
@click.option("--use-ssl", is_flag=True, default=False)
def save(host, port, api_key, use_ssl):
    """Save Sonarr configuration."""
    SonarrConfig.set_setting("host", host)
    SonarrConfig.set_setting("port", str(port))
    SonarrConfig.set_setting("api_key", api_key)
    SonarrConfig.set_setting("use_ssl", str(use_ssl))
    click.echo("Configuration saved successfully!")


@config.command()
def show():
    """Show current configuration."""
    host = SonarrConfig.get_host()
    port = SonarrConfig.get_port()
    use_ssl = SonarrConfig.get_use_ssl()
    click.echo(f"Host: {host}")
    click.echo(f"Port: {port}")
    click.echo(f"Use SSL: {use_ssl}")


@cli.group()
def series():
    """Manage series."""
    pass


@series.command("list")
@click.option("--json", "output_json", is_flag=True, help="Output as JSON")
def list_series(output_json):
    """List all series."""
    try:
        client = get_client()
        series_list = client.get_series()
        
        if output_json:
            click.echo(json.dumps(series_list, indent=2))
        else:
            if not series_list:
                click.echo("No series found.")
                return
            
            for s in series_list:
                title = s.get("title", "Unknown")
                tvdb_id = s.get("tvdbId", "N/A")
                status = s.get("status", "Unknown")
                click.echo(f"• {title} (ID: {s.get('id')}, TVDB: {tvdb_id}, Status: {status})")
    except Exception as e:
        click.secho(f"Error: {str(e)}", fg="red")


@series.command("search")
@click.argument("term")
@click.option("--json", "output_json", is_flag=True, help="Output as JSON")
def search_series(term, output_json):
    """Search for a series."""
    try:
        client = get_client()
        results = client.search_series(term)
        
        if output_json:
            click.echo(json.dumps(results, indent=2))
        else:
            if not results:
                click.echo("No results found.")
                return
            
            for r in results:
                title = r.get("title", "Unknown")
                tvdb_id = r.get("tvdbId", "N/A")
                year = r.get("year", "Unknown")
                click.echo(f"• {title} ({year}) - TVDB ID: {tvdb_id}")
    except Exception as e:
        click.secho(f"Error: {str(e)}", fg="red")


@series.command("add")
@click.argument("tvdb_id", type=int)
@click.option("--quality-profile", type=int, default=1, help="Quality profile ID")
@click.option("--root-folder", default="/tv", help="Root folder path")
@click.option(
    "--monitor",
    default="all",
    type=click.Choice(["all", "future", "missing", "existing", "none"]),
    help="addOptions.monitor value",
)
@click.option(
    "--no-search/--search",
    default=True,
    help="Whether to search for missing episodes after add",
)
@click.option("--json", "output_json", is_flag=True, help="Output as JSON")
def add_series(tvdb_id, quality_profile, root_folder, monitor, no_search, output_json):
    """Add a series."""
    try:
        client = get_client()
        result = client.add_series(
            tvdb_id,
            quality_profile_id=quality_profile,
            root_folder_path=root_folder,
            monitor=monitor,
            search_for_missing=not no_search,
        )

        if output_json:
            click.echo(json.dumps(result, indent=2))
        else:
            title = result.get("title", "Unknown")
            click.secho(f"Series '{title}' added successfully!", fg="green")
    except Exception as e:
        click.secho(f"Error: {str(e)}", fg="red")


@cli.group()
def episode():
    """Manage episodes."""
    pass


@episode.command("search")
@click.argument("episode_id", type=int)
@click.option("--json", "output_json", is_flag=True, help="Output as JSON")
def search_episode(episode_id, output_json):
    """Search for an episode."""
    try:
        client = get_client()
        result = client.search_episode(episode_id)
        
        if output_json:
            click.echo(json.dumps(result, indent=2))
        else:
            click.secho("Episode search triggered!", fg="green")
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
                    item.get("series", {}).get("title")
                    or item.get("title")
                    or "Unknown"
                )
                ep_info = item.get("episode") or {}
                # The /queue endpoint returns seasonNumber/episodeNumber as
                # strings in Sonarr v3; the previous format string (:02d)
                # blew up on those. Coerce to int when possible, fall back
                # to "?" so the line still prints something useful.
                raw_season = ep_info.get("seasonNumber", "?")
                raw_episode = ep_info.get("episodeNumber", "?")
                try:
                    season = f"{int(raw_season):02d}"
                except (TypeError, ValueError):
                    season = str(raw_season)
                try:
                    episode = f"{int(raw_episode):02d}"
                except (TypeError, ValueError):
                    episode = str(raw_episode)
                progress = item.get("status", "Unknown")
                if ep_info:
                    click.echo(f"• {title} S{season}E{episode} - {progress}")
                else:
                    # Queue entries are release records, not yet tied to
                    # an episode. Show the release title and size instead.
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
            click.echo(f"Sonarr Version: {version}")
            click.echo(f"OS: {os_version}")
    except Exception as e:
        click.secho(f"Error: {str(e)}", fg="red")


@cli.command()
def test():
    """Test connection to Sonarr."""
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
            repl = SonarrREPL(client)
            repl.run()
        except Exception as e:
            click.secho(f"Error: {str(e)}", fg="red")
    else:
        cli(obj={})


if __name__ == "__main__":
    main()
