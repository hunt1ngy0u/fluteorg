"""
Desktop settings stored in config.json.

Never crashes: a missing or corrupt file is regenerated with defaults.
"""

import json
import logging
import os
import copy

log = logging.getLogger(__name__)

DEFAULTS = {
    "language": "auto",  # auto | id | en
    "theme": "system",  # system | light | dark
    "reader_font_rem": 1.125,
    "window": {"width": 1200, "height": 800},
}

_CHOICES = {
    "language": {"auto", "id", "en"},
    "theme": {"system", "light", "dark"},
}


def _clean(raw):
    "Merge raw (untrusted) data onto defaults, dropping invalid values."
    out = copy.deepcopy(DEFAULTS)
    if not isinstance(raw, dict):
        return out
    for key, allowed in _CHOICES.items():
        if raw.get(key) in allowed:
            out[key] = raw[key]
    font = raw.get("reader_font_rem")
    if isinstance(font, (int, float)) and not isinstance(font, bool):
        out["reader_font_rem"] = min(1.75, max(1.0, float(font)))
    win = raw.get("window")
    if isinstance(win, dict):
        for dim in ("width", "height"):
            val = win.get(dim)
            if isinstance(val, int) and not isinstance(val, bool) and val >= 400:
                out["window"][dim] = val
    return out


def save_settings(path, settings):
    "Write settings atomically."
    tmp = f"{path}.tmp"
    with open(tmp, "w", encoding="utf-8") as f:
        json.dump(settings, f, indent=2)
    os.replace(tmp, path)


def load_settings(path):
    "Load settings, regenerating the file if missing or corrupt."
    path = str(path)
    try:
        with open(path, "r", encoding="utf-8") as f:
            raw = json.load(f)
        return _clean(raw)
    except FileNotFoundError:
        pass
    except (ValueError, OSError):
        log.warning("config.json is corrupt, regenerating with defaults.")
    settings = copy.deepcopy(DEFAULTS)
    try:
        save_settings(path, settings)
    except OSError:
        log.warning("Could not write config.json, using defaults in memory.")
    return settings
