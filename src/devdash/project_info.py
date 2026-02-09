"""Project information gathering and display."""

import os
from collections import Counter
from pathlib import Path
from typing import Dict, List, Set

from rich.console import Group
from rich.panel import Panel
from rich.table import Table
from rich.text import Text
from rich.tree import Tree


class ProjectInfo:
    """Collects and displays project information."""
    
    # Language detection by extension
    LANGUAGE_MAP = {
        '.py': 'Python',
        '.js': 'JavaScript',
        '.ts': 'TypeScript',
        '.jsx': 'React',
        '.tsx': 'React TS',
        '.go': 'Go',
        '.rs': 'Rust',
        '.c': 'C',
        '.cpp': 'C++',
        '.h': 'C/C++',
        '.hpp': 'C++',
        '.java': 'Java',
        '.kt': 'Kotlin',
        '.swift': 'Swift',
        '.rb': 'Ruby',
        '.php': 'PHP',
        '.cs': 'C#',
        '.fs': 'F#',
        '.r': 'R',
        '.m': 'Objective-C',
        '.scala': 'Scala',
        '.clj': 'Clojure',
        '.ex': 'Elixir',
        '.elm': 'Elm',
        '.hs': 'Haskell',
        '.lua': 'Lua',
        '.sh': 'Shell',
        '.bash': 'Bash',
        '.zsh': 'Zsh',
        '.ps1': 'PowerShell',
        '.sql': 'SQL',
        '.html': 'HTML',
        '.htm': 'HTML',
        '.css': 'CSS',
        '.scss': 'SCSS',
        '.sass': 'Sass',
        '.less': 'Less',
        '.json': 'JSON',
        '.xml': 'XML',
        '.yaml': 'YAML',
        '.yml': 'YAML',
        '.toml': 'TOML',
        '.ini': 'INI',
        '.cfg': 'Config',
        '.md': 'Markdown',
        '.rst': 'reST',
        '.txt': 'Text',
        '.dockerfile': 'Dockerfile',
        '.tf': 'Terraform',
        '.proto': 'Protobuf',
    }
    
    # Directories to ignore
    IGNORE_DIRS = {'.git', '.venv', 'venv', 'node_modules', '__pycache__', 
                   '.pytest_cache', '.mypy_cache', 'dist', 'build', '.tox',
                   '.idea', '.vscode', 'target', 'out', 'coverage', '.next'}
    
    def __init__(self):
        self.root_path = Path.cwd()
        self.refresh()
    
    def refresh(self) -> None:
        """Refresh project information."""
        self.files: List[Path] = []
        self.languages: Counter = Counter()
        self.total_lines = 0
        self._scan_project()
    
    def _scan_project(self) -> None:
        """Scan project directory for files."""
        try:
            for item in self.root_path.rglob('*'):
                # Skip ignored directories
                if any(part in self.IGNORE_DIRS for part in item.parts):
                    continue
                
                # Skip hidden files/directories
                if any(part.startswith('.') for part in item.parts[len(self.root_path.parts):]):
                    continue
                
                if item.is_file():
                    self.files.append(item)
                    
                    # Detect language
                    ext = item.suffix.lower()
                    if ext in self.LANGUAGE_MAP:
                        self.languages[self.LANGUAGE_MAP[ext]] += 1
                    elif item.name.lower() == 'dockerfile':
                        self.languages['Dockerfile'] += 1
                    elif item.name.lower() == 'makefile':
                        self.languages['Makefile'] += 1
                    
                    # Count lines for smaller files
                    if item.stat().st_size < 1024 * 1024:  # Skip files > 1MB
                        try:
                            with open(item, 'r', encoding='utf-8', errors='ignore') as f:
                                self.total_lines += sum(1 for _ in f)
                        except:
                            pass
        
        except Exception:
            pass
    
    def render(self) -> Panel:
        """Render project information panel."""
        content = Group(
            self._render_overview(),
            self._render_languages(),
            self._render_structure(),
        )
        
        return Panel(
            content,
            title=f"[bold green]Project: {self.root_path.name}[/]",
            border_style="green",
            padding=(1, 1),
        )
    
    def _render_overview(self) -> Text:
        """Render project overview."""
        text = Text()
        text.append(f"📁 Files: ", style="dim")
        text.append(f"{len(self.files)}", style="bold")
        text.append("  |  📄 Lines: ", style="dim")
        text.append(f"{self.total_lines:,}", style="bold")
        text.append("  |  🗂️ Languages: ", style="dim")
        text.append(f"{len(self.languages)}", style="bold")
        return text
    
    def _render_languages(self) -> Table:
        """Render language breakdown table."""
        table = Table(
            title="Languages",
            title_style="bold",
            show_header=True,
            header_style="bold",
            box=None,
            padding=(0, 2),
        )
        table.add_column("Language", style="cyan")
        table.add_column("Files", justify="right", style="white")
        table.add_column("Distribution", width=20)
        
        if not self.languages:
            table.add_row("[dim]No source files detected[/]", "", "")
            return table
        
        total = sum(self.languages.values())
        
        # Sort by file count
        for lang, count in self.languages.most_common(8):
            percentage = count / total if total > 0 else 0
            bar = self._create_bar(percentage)
            table.add_row(lang, str(count), bar)
        
        return table
    
    def _render_structure(self) -> Table:
        """Render project structure summary."""
        table = Table(
            title="Structure",
            title_style="bold",
            show_header=False,
            box=None,
            padding=(0, 1),
        )
        table.add_column("Type", style="dim", width=12)
        table.add_column("Details")
        
        # Key files
        key_files = self._find_key_files()
        
        if key_files.get('readme'):
            table.add_row("README", f"[green]✓[/] {key_files['readme']}")
        else:
            table.add_row("README", "[dim]Not found[/]")
        
        if key_files.get('gitignore'):
            table.add_row(".gitignore", "[green]✓[/] Present")
        else:
            table.add_row(".gitignore", "[dim]Not found[/]")
        
        if key_files.get('license'):
            table.add_row("License", f"[green]✓[/] {key_files['license']}")
        
        if key_files.get('config'):
            table.add_row("Config", f"[green]✓[/] {key_files['config']}")
        
        # Directory stats
        dir_count = len(set(f.parent for f in self.files))
        table.add_row("Directories", str(dir_count))
        
        return table
    
    def _find_key_files(self) -> Dict[str, str]:
        """Find important project files."""
        key_files = {}
        
        for f in self.files:
            name_lower = f.name.lower()
            
            if name_lower.startswith('readme'):
                key_files['readme'] = f.name
            elif name_lower == '.gitignore':
                key_files['gitignore'] = f.name
            elif 'license' in name_lower or 'licence' in name_lower:
                key_files['license'] = f.name
            elif name_lower in ('package.json', 'pyproject.toml', 'setup.py', 
                               'cargo.toml', 'go.mod', 'requirements.txt',
                               'pom.xml', 'build.gradle', 'composer.json'):
                key_files['config'] = f.name
        
        return key_files
    
    def _create_bar(self, ratio: float, width: int = 15) -> str:
        """Create a simple ASCII progress bar."""
        filled = int(width * ratio)
        empty = width - filled
        bar = "█" * filled + "░" * empty
        pct = int(ratio * 100)
        return f"{bar} {pct}%"
