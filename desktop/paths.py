"""
The only place that decides where user data lives (CLAUDE.md rule 5).

Locations follow PRD section 8.  The folder name is a single constant so
it can be changed in one spot (see docs/adr/0002-data-folder-name.md).
"""

import os
import sys
from pathlib import Path

APP_DIR_NAME_WIN_MAC = "Fluteorg"
APP_DIR_NAME_LINUX = "fluteorg"


def data_dir(platform=None, environ=None, home=None):
    """Return the per-user data directory for the current OS (not created)."""
    platform = platform or sys.platform
    environ = os.environ if environ is None else environ
    home = Path(home) if home else Path.home()

    if platform.startswith("win"):
        base = environ.get("APPDATA") or str(home / "AppData" / "Roaming")
        return Path(base) / APP_DIR_NAME_WIN_MAC
    if platform == "darwin":
        return home / "Library" / "Application Support" / APP_DIR_NAME_WIN_MAC
    base = environ.get("XDG_DATA_HOME") or str(home / ".local" / "share")
    return Path(base) / APP_DIR_NAME_LINUX


def logs_dir(base):
    "Log folder inside the data directory."
    return Path(base) / "logs"


def backups_dir(base):
    "Backup folder inside the data directory."
    return Path(base) / "backups"


def settings_file(base):
    "Desktop settings file (auto-generated, never required to edit)."
    return Path(base) / "config.json"


def lute_config_file(base):
    "Generated config for the embedded Lute core (auto-generated)."
    return Path(base) / "lute_config.yml"


def instance_file(base):
    "Info about the running instance (port and focus token)."
    return Path(base) / "instance.json"


def lock_file(base):
    "Lock file used to allow only one running instance."
    return Path(base) / "instance.lock"


def ensure_dirs(base):
    "Create the data directory and its standard subfolders."
    for path in (Path(base), logs_dir(base), backups_dir(base)):
        path.mkdir(parents=True, exist_ok=True)
