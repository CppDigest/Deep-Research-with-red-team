"""Repository root resolution (works regardless of package nesting depth)."""

from pathlib import Path


def get_project_root() -> Path:
    """Directory containing ``pyproject.toml`` (repository root)."""
    here = Path(__file__).resolve()
    for parent in here.parents:
        if (parent / "pyproject.toml").is_file():
            return parent
    raise RuntimeError("Could not locate project root (pyproject.toml not found)")
