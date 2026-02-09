"""Tests for DevDash."""

import pytest
from devdash import __version__
from devdash.dashboard import Dashboard
from devdash.system_info import SystemInfo
from devdash.project_info import ProjectInfo


def test_version():
    """Test version is defined."""
    assert __version__ == "0.1.0"


def test_dashboard_creation():
    """Test dashboard can be created."""
    dashboard = Dashboard()
    assert dashboard is not None
    assert dashboard.sections == ["system", "git", "project"]


def test_dashboard_custom_sections():
    """Test dashboard with custom sections."""
    dashboard = Dashboard(sections=["system"])
    assert dashboard.sections == ["system"]


def test_system_info_creation():
    """Test system info can be created."""
    info = SystemInfo()
    assert info is not None
    assert hasattr(info, 'cpu_percent')
    assert hasattr(info, 'memory')


def test_system_info_refresh():
    """Test system info can be refreshed."""
    info = SystemInfo()
    initial_cpu = info.cpu_percent
    info.refresh()
    # CPU percentage should be updated
    assert hasattr(info, 'cpu_percent')


def test_project_info_creation():
    """Test project info can be created."""
    info = ProjectInfo()
    assert info is not None
    assert hasattr(info, 'files')
    assert hasattr(info, 'languages')


def test_dashboard_render():
    """Test dashboard renders without errors."""
    dashboard = Dashboard()
    panel = dashboard.render()
    assert panel is not None
