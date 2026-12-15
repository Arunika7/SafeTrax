"""YAML configuration loader for SafeTrax."""

from pathlib import Path
from typing import Any
import yaml


PROJECT_ROOT = Path(__file__).resolve().parents[2]


def load_config(config_path: str | Path = "configs/paths.yaml") -> dict[str, Any]:
    """Load a YAML configuration file relative to the project root or absolute path."""
    path = Path(config_path)
    if not path.is_absolute():
        path = PROJECT_ROOT / path
    if not path.exists():
        raise FileNotFoundError(f"Configuration file not found: {path}")
    with path.open("r", encoding="utf-8") as f:
        return yaml.safe_load(f) or {}


def resolve_project_path(relative_or_abs: str | Path) -> Path:
    """Resolve a path relative to the SafeTrax project root."""
    path = Path(relative_or_abs)
    return path if path.is_absolute() else PROJECT_ROOT / path
