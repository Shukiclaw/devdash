# DevDash 🚀

A beautiful terminal dashboard for developers. Get instant visibility into your git repos, system resources, and project health - all in one gorgeous terminal UI.

![License](https://img.shields.io/badge/license-MIT-blue.svg)
![Python](https://img.shields.io/badge/python-3.9+-blue.svg)

## ✨ Features

- 📊 **System Monitor** - CPU, memory, disk usage with visual progress bars
- 🌿 **Git Status** - Current branch, uncommitted changes, recent commits
- 📁 **Project Overview** - File stats, language detection, repo health
- ⏱️ **Live Mode** - Auto-refresh dashboard with `--watch`
- 🎨 **Beautiful UI** - Powered by Rich for stunning terminal output

## 📦 Installation

### From PyPI (when published)
```bash
pip install devdash
```

### From Source
```bash
git clone https://github.com/shukidev/devdash.git
cd devdash
make install
# or: pip install -e .
```

## 🚀 Usage

### Full Dashboard
```bash
devdash
```

### Show Specific Sections
```bash
devdash --system    # System info only
devdash --git       # Git info only  
devdash --project   # Project info only
```

### Live Mode (Auto-refresh)
```bash
devdash --watch              # Refresh every 2 seconds
devdash --watch --interval 5 # Refresh every 5 seconds
```

### Other Options
```bash
devdash --version   # Show version
devdash --help      # Show help
```

## 📸 Screenshot

```
╭────────────────────────────────── DevDash ───────────────────────────────────╮
│                                                                              │
│  ╭────────────────────────────────────────────────────────────────────────╮  │
│  │ 📅 2026-02-09 20:56:58  ⏱️ Session: 0s                                 │  │
│  ╰────────────────────────────────────────────────────────────────────────╯  │
│  ╭──────────────────────────────── System ────────────────────────────────╮  │
│  │                                                                        │  │
│  │   CPU             66.7% (2 cores)           ██████████░░░░░            │  │
│  │   Load            1.85 1.59 1.07                                       │  │
│  │   Memory          1.5 / 3.7 GB (40.8%)      ██████░░░░░░░░░            │  │
│  │   Disk            22.5 / 37.2 GB (63.2%)    █████████░░░░░░            │  │
│  │  Hostname: ubuntu-4gb-nbg1-1                                           │  │
│  │  Platform: Linux 6.8.0-90-generic                                      │  │
│  ╰────────────────────────────────────────────────────────────────────────╯  │
│  ╭────────────────────────── Git: night-project ──────────────────────────╮  │
│  │                                                                        │  │
│  │ Branch: main                                                           │  │
│  │  ✏   Modified      [3]  pyproject.toml, src/devdash/cli.py, ...        │  │
│  │  ?   Untracked     [6]  src/devdash/__pycache__/__init__.cpython...    │  │
│  │                             Recent Commits                             │  │
│  │  Hash      Time          Author           Message                      │  │
│  │  69fe6f0   1m ago        Shuki            Initial commit: DevDash...   │  │
│  ╰────────────────────────────────────────────────────────────────────────╯  │
│  ╭──────────────────────── Project: night-project ────────────────────────╮  │
│  │                                                                        │  │
│  │ 📁 Files: 9  |  📄 Lines: 863  |  🗂️ Languages: 3                      │  │
│  │   Language    Files    Distribution                                    │  │
│  │   Python          6    ███████████░░░░ 75%                             │  │
│  │   TOML            1    █░░░░░░░░░░░░░░ 12%                             │  │
│  │   Markdown        1    █░░░░░░░░░░░░░░ 12%                             │  │
│  ╰────────────────────────────────────────────────────────────────────────╯  │
╰──────────────────────────── Developer Dashboard ─────────────────────────────╯
```

## 🛠️ Development

```bash
# Setup
git clone https://github.com/shukidev/devdash.git
cd devdash
make dev

# Activate virtual environment
source .venv/bin/activate

# Run locally
make run

# Or directly
python -m devdash
```

## 📝 License

MIT License - see [LICENSE](LICENSE) file.

## 🙏 Acknowledgments

- [Rich](https://github.com/Textualize/rich) - Beautiful terminal output
- [Typer](https://github.com/tiangolo/typer) - CLI framework
- [GitPython](https://github.com/gitpython-developers/GitPython) - Git operations
- [psutil](https://github.com/giampaolo/psutil) - System monitoring
