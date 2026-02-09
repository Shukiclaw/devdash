"""Main dashboard orchestrator."""

from datetime import datetime
from typing import List

from rich.box import ROUNDED
from rich.console import Console, Group
from rich.layout import Layout
from rich.panel import Panel
from rich.table import Table
from rich.text import Text

from .git_info import GitInfo
from .project_info import ProjectInfo
from .system_info import SystemInfo


class Dashboard:
    """Main dashboard that combines all information panels."""
    
    def __init__(self, sections: List[str] = None):
        self.sections = sections or ["system", "git", "project"]
        self.system_info = SystemInfo()
        self.git_info = GitInfo()
        self.project_info = ProjectInfo()
        self.start_time = datetime.now()
    
    def refresh(self) -> None:
        """Refresh all data sources."""
        self.system_info.refresh()
        self.git_info.refresh()
        self.project_info.refresh()
    
    def render(self) -> Panel:
        """Render the complete dashboard."""
        layout = Layout()
        
        # Header
        header = self._render_header()
        
        # Main content
        panels = []
        
        if "system" in self.sections:
            panels.append(self.system_info.render())
        
        if "git" in self.sections:
            panels.append(self.git_info.render())
        
        if "project" in self.sections:
            panels.append(self.project_info.render())
        
        # Footer
        footer = self._render_footer()
        
        # Combine all panels
        content = Group(
            header,
            *panels,
            footer,
        )
        
        return Panel(
            content,
            title="[bold blue]DevDash[/]",
            subtitle="[dim]Developer Dashboard[/]",
            border_style="blue",
            padding=(1, 2),
        )
    
    def _render_header(self) -> Panel:
        """Render dashboard header with timestamp."""
        now = datetime.now()
        session_duration = now - self.start_time
        
        text = Text()
        text.append(f"📅 {now.strftime('%Y-%m-%d %H:%M:%S')}  ", style="dim")
        text.append(f"⏱️ Session: {self._format_duration(session_duration)}  ", style="dim")
        
        return Panel(
            text,
            box=ROUNDED,
            border_style="dim",
            padding=(0, 1),
        )
    
    def _render_footer(self) -> Panel:
        """Render dashboard footer with hints."""
        hints = [
            "[dim]Press Ctrl+C to exit[/]",
            "[dim]--watch for live updates[/]",
            "[dim]--system/--git/--project for sections[/]",
        ]
        return Panel(
            " | ".join(hints),
            box=ROUNDED,
            border_style="dim blue",
            padding=(0, 1),
        )
    
    @staticmethod
    def _format_duration(duration) -> str:
        """Format timedelta as human-readable string."""
        total_seconds = int(duration.total_seconds())
        hours = total_seconds // 3600
        minutes = (total_seconds % 3600) // 60
        seconds = total_seconds % 60
        
        if hours > 0:
            return f"{hours}h {minutes}m"
        elif minutes > 0:
            return f"{minutes}m {seconds}s"
        else:
            return f"{seconds}s"
