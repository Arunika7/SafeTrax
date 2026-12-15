"""Smoke tests for SafeTrax config and seed utilities."""

from src.utils.config import load_config, resolve_project_path
from src.utils.seed import set_global_seed


def test_load_paths_config():
    cfg = load_config("configs/paths.yaml")
    assert cfg["project"]["name"] == "SafeTrax"
    assert cfg["project"]["classes"] == ["pothole", "road_crack", "waterlogging"]
    assert "yolo_weights" in cfg["paths"]


def test_resolve_project_path():
    p = resolve_project_path("configs/paths.yaml")
    assert p.exists()


def test_set_global_seed():
    set_global_seed(42)
