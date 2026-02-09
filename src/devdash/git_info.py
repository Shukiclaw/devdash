"""Git repository information gathering and display."""

import os
from datetime import datetime
from typing import List, Optional

from git import GitCommandError, InvalidGitRepositoryError, Repo
from rich.console import Group
from rich.panel import Panel
from rich.table import Table
from rich.text import Text


class GitInfo:
    """Collects and displays git repository information."""
    
    def __init__(self):
        self.repo: Optional[Repo] = None
        self.is_git_repo = False
        self._find_repo()
    
    def _find_repo(self) -> None:
        """Try to find a git repository starting from current directory."""
        try:
            current_dir = os.getcwd()
            self.repo = Repo(current_dir, search_parent_directories=True)
            self.is_git_repo = True
        except (InvalidGitRepositoryError, GitCommandError):
            self.is_git_repo = False
    
    def refresh(self) -> None:
        """Refresh git information."""
        if self.is_git_repo and self.repo:
            # Force refresh by re-reading from disk
            self.repo.git.status()
    
    def render(self) -> Panel:
        """Render git information panel."""
        if not self.is_git_repo or not self.repo:
            return Panel(
                "[dim]Not a git repository[/]\n"
                "[dim]Navigate to a git repository to see git information[/]",
                title="[bold yellow]Git[/]",
                border_style="yellow",
                padding=(1, 1),
            )
        
        try:
            content = Group(
                self._render_branch_info(),
                self._render_status(),
                self._render_recent_commits(),
            )
            
            return Panel(
                content,
                title=f"[bold yellow]Git: {self._get_repo_name()}[/]",
                border_style="yellow",
                padding=(1, 1),
            )
        except Exception as e:
            return Panel(
                f"[red]Error reading git repository: {e}[/]",
                title="[bold yellow]Git[/]",
                border_style="red",
            )
    
    def _get_repo_name(self) -> str:
        """Get the repository name."""
        if self.repo:
            try:
                return os.path.basename(self.repo.working_dir)
            except:
                pass
        return "Unknown"
    
    def _render_branch_info(self) -> Text:
        """Render current branch and remote info."""
        try:
            head = self.repo.head
            branch_name = head.ref.name if head.is_valid() else "HEAD detached"
            
            text = Text()
            text.append("Branch: ", style="dim")
            text.append(f"{branch_name}", style="bold green")
            
            # Check for upstream
            try:
                active_branch = self.repo.active_branch
                if active_branch.tracking_branch():
                    remote = active_branch.tracking_branch()
                    text.append(f" → {remote.remote_name}/{remote.name}", style="dim")
            except:
                pass
            
            return text
        except:
            return Text("Branch: Unknown", style="dim")
    
    def _render_status(self) -> Table:
        """Render git status summary."""
        table = Table(show_header=False, box=None, padding=(0, 1))
        table.add_column("Icon", width=2)
        table.add_column("Status", width=12)
        table.add_column("Count", justify="right")
        table.add_column("Files")
        
        try:
            # Get status
            changed = []
            staged = []
            untracked = []
            
            for item in self.repo.index.diff(None):
                changed.append(item.a_path)
            
            for item in self.repo.index.diff('HEAD'):
                staged.append(item.a_path)
            
            untracked = self.repo.untracked_files
            
            # Add rows
            if staged:
                files_str = ", ".join(staged[:3]) + ("..." if len(staged) > 3 else "")
                table.add_row("✓", "[green]Staged[/]", f"[{len(staged)}]", files_str)
            
            if changed:
                files_str = ", ".join(changed[:3]) + ("..." if len(changed) > 3 else "")
                table.add_row("✏", "[yellow]Modified[/]", f"[{len(changed)}]", files_str)
            
            if untracked:
                files_str = ", ".join(untracked[:3]) + ("..." if len(untracked) > 3 else "")
                table.add_row("?", "[red]Untracked[/]", f"[{len(untracked)}]", files_str)
            
            if not any([staged, changed, untracked]):
                table.add_row("✨", "[green]Working tree clean[/]", "", "")
        
        except Exception as e:
            table.add_row("", f"[red]Error: {e}[/]", "", "")
        
        return table
    
    def _render_recent_commits(self) -> Table:
        """Render recent commits table."""
        table = Table(
            title="Recent Commits",
            title_style="bold",
            show_header=True,
            header_style="bold",
            box=None,
            padding=(0, 1),
        )
        table.add_column("Hash", width=8, style="dim")
        table.add_column("Time", width=12, style="cyan")
        table.add_column("Author", width=15, style="magenta")
        table.add_column("Message", style="white")
        
        try:
            commits = list(self.repo.iter_commits('HEAD', max_count=5))
            for commit in commits:
                # Format time
                commit_time = datetime.fromtimestamp(commit.committed_date)
                time_str = self._format_relative_time(commit_time)
                
                # Short hash
                hash_str = commit.hexsha[:7]
                
                # Short message
                message = commit.message.split('\n')[0][:40]
                if len(commit.message.split('\n')[0]) > 40:
                    message += "..."
                
                # Author
                author = commit.author.name[:15]
                
                table.add_row(hash_str, time_str, author, message)
        
        except Exception as e:
            table.add_row("", "", "", f"[red]Error: {e}[/]")
        
        return table
    
    @staticmethod
    def _format_relative_time(dt: datetime) -> str:
        """Format datetime as relative time string."""
        now = datetime.now()
        diff = now - dt
        
        if diff.days > 0:
            return f"{diff.days}d ago"
        elif diff.seconds >= 3600:
            return f"{diff.seconds // 3600}h ago"
        elif diff.seconds >= 60:
            return f"{diff.seconds // 60}m ago"
        else:
            return "just now"
