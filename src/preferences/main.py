"""
Load pipeline preferences from preferences.yml at the project root.

Usage:
    from preferences.main import load_preferences
    prefs = load_preferences()
    max_pages = prefs["cv"]["max_pages"]
"""

from __future__ import annotations

from pathlib import Path

import yaml

_PREFERENCES_PATH = Path(__file__).resolve().parents[2] / "preferences.yml"


def load_preferences(path: Path | None = None) -> dict:
    """Return the parsed preferences dict. Accepts an optional override path."""
    p = path or _PREFERENCES_PATH
    with open(p, encoding="utf-8") as f:
        return yaml.safe_load(f)
