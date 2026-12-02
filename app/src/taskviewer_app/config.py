"""App user config (`app.toml`)."""

import os
import sys
import tomllib
from pathlib import Path


def path() -> Path:
    if sys.platform == "win32":
        base = Path(os.environ.get("APPDATA", Path.home()))
    else:
        base = Path(os.environ.get("XDG_CONFIG_HOME") or Path.home() / ".config")
    return base / "taskviewer" / "app.toml"


def consolidate_at(p: Path | None = None) -> int:
    """Tree size (non-root Tasks) above which the App warns to consolidate; default 8."""
    p = p or path()
    try:
        return int(tomllib.loads(p.read_text()).get("consolidate_at", 8))
    except (OSError, ValueError, tomllib.TOMLDecodeError):
        return 8
