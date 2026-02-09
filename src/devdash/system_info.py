"""System information gathering and display."""

import platform
import socket
from datetime import timedelta

import psutil
from rich.console import Group
from rich.panel import Panel
from rich.progress import BarColumn, Progress, TextColumn
from rich.table import Table
from rich.text import Text


class SystemInfo:
    """Collects and displays system information."""
    
    def __init__(self):
        self.refresh()
    
    def refresh(self) -> None:
        """Refresh system metrics."""
        self.cpu_percent = psutil.cpu_percent(interval=0.1)
        self.cpu_count = psutil.cpu_count()
        self.memory = psutil.virtual_memory()
        self.disk = psutil.disk_usage('/')
        self.boot_time = psutil.boot_time()
        self.load_avg = psutil.getloadavg() if hasattr(psutil, 'getloadavg') else (0, 0, 0)
    
    def render(self) -> Panel:
        """Render system information panel."""
        table = Table(show_header=False, box=None, padding=(0, 2))
        table.add_column("Label", style="cyan", width=12)
        table.add_column("Value", style="white")
        table.add_column("Bar", width=20)
        
        # CPU Info
        cpu_bar = self._create_bar(self.cpu_percent / 100, "green" if self.cpu_percent < 70 else "yellow" if self.cpu_percent < 90 else "red")
        table.add_row(
            "CPU",
            f"{self.cpu_percent:.1f}% ({self.cpu_count} cores)",
            cpu_bar
        )
        
        # Load Average
        table.add_row(
            "Load",
            f"{self.load_avg[0]:.2f} {self.load_avg[1]:.2f} {self.load_avg[2]:.2f}",
            ""
        )
        
        # Memory Info
        mem_used_gb = self.memory.used / (1024**3)
        mem_total_gb = self.memory.total / (1024**3)
        mem_percent = self.memory.percent / 100
        mem_bar = self._create_bar(mem_percent, "green" if self.memory.percent < 70 else "yellow" if self.memory.percent < 90 else "red")
        table.add_row(
            "Memory",
            f"{mem_used_gb:.1f} / {mem_total_gb:.1f} GB ({self.memory.percent}%)",
            mem_bar
        )
        
        # Disk Info
        disk_used_gb = self.disk.used / (1024**3)
        disk_total_gb = self.disk.total / (1024**3)
        disk_percent = self.disk.percent / 100
        disk_bar = self._create_bar(disk_percent, "green" if self.disk.percent < 70 else "yellow" if self.disk.percent < 90 else "red")
        table.add_row(
            "Disk",
            f"{disk_used_gb:.1f} / {disk_total_gb:.1f} GB ({self.disk.percent}%)",
            disk_bar
        )
        
        # System Details
        hostname = socket.gethostname()
        system = f"{platform.system()} {platform.release()}"
        
        details = Table(show_header=False, box=None)
        details.add_column(style="dim")
        details.add_row(f"Hostname: {hostname}")
        details.add_row(f"Platform: {system}")
        
        content = Group(table, details)
        
        return Panel(
            content,
            title="[bold cyan]System[/]",
            border_style="cyan",
            padding=(1, 1),
        )
    
    def _create_bar(self, ratio: float, color: str) -> str:
        """Create a simple ASCII progress bar."""
        width = 15
        filled = int(width * ratio)
        empty = width - filled
        bar = "█" * filled + "░" * empty
        return f"[{color}]{bar}[/{color}]"
