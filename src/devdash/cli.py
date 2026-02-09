"""CLI entry point for DevDash."""

import time
from typing import Optional

import typer
from rich.console import Console
from rich.live import Live
from rich.panel import Panel

from . import __version__
from .dashboard import Dashboard

app = typer.Typer(
    name="devdash",
    help="A beautiful terminal dashboard for developers",
    add_completion=False,
)
console = Console()


def version_callback(value: bool):
    """Handle version flag."""
    if value:
        console.print(f"[bold blue]DevDash[/] version [green]{__version__}[/]")
        raise typer.Exit()


@app.command()
def run(
    watch: bool = typer.Option(
        False, "--watch", "-w",
        help="Refresh dashboard every N seconds"
    ),
    interval: float = typer.Option(
        2.0, "--interval", "-i",
        help="Refresh interval in seconds (with --watch)"
    ),
    system_only: bool = typer.Option(
        False, "--system", "-s",
        help="Show only system information"
    ),
    git_only: bool = typer.Option(
        False, "--git", "-g",
        help="Show only git information"
    ),
    project_only: bool = typer.Option(
        False, "--project", "-p",
        help="Show only project information"
    ),
    version: bool = typer.Option(
        False, "--version", "-v",
        help="Show version information",
        callback=version_callback,
        is_eager=True,
    ),
) -> None:
    """DevDash - Developer Dashboard.
    
    A beautiful terminal dashboard showing git status, system resources,
    and project information. Run without arguments for full dashboard.
    """
    # Determine which sections to show
    sections = []
    if system_only:
        sections = ["system"]
    elif git_only:
        sections = ["git"]
    elif project_only:
        sections = ["project"]
    else:
        sections = ["system", "git", "project"]
    
    dashboard = Dashboard(sections=sections)
    
    if watch:
        try:
            with Live(
                dashboard.render(),
                console=console,
                refresh_per_second=1.0 / interval,
                screen=False
            ) as live:
                while True:
                    time.sleep(interval)
                    dashboard.refresh()
                    live.update(dashboard.render())
        except KeyboardInterrupt:
            console.print("\n[dim]Goodbye! 👋[/]")
    else:
        console.print(dashboard.render())


def main():
    """Entry point for the CLI."""
    app()
