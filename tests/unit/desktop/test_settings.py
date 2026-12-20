"Tests for desktop.settings."

import json

from desktop import settings


def test_missing_file_is_created_with_defaults(tmp_path):
    "Missing file is created with defaults."
    path = tmp_path / "config.json"
    got = settings.load_settings(path)
    assert got == settings.DEFAULTS
    assert json.loads(path.read_text()) == settings.DEFAULTS


def test_corrupt_file_is_regenerated_and_logged(tmp_path, caplog):
    "Corrupt file is regenerated and logged."
    path = tmp_path / "config.json"
    path.write_text("{not json")
    got = settings.load_settings(path)
    assert got == settings.DEFAULTS
    assert "corrupt" in caplog.text
    assert json.loads(path.read_text()) == settings.DEFAULTS


def test_invalid_values_fall_back_per_key(tmp_path):
    "Invalid values fall back per key."
    path = tmp_path / "config.json"
    path.write_text(
        json.dumps({"language": "xx", "theme": "dark", "reader_font_rem": 99})
    )
    got = settings.load_settings(path)
    assert got["language"] == "auto"
    assert got["theme"] == "dark"
    assert got["reader_font_rem"] == 1.75


def test_non_dict_json_gives_defaults(tmp_path):
    "Non dict json gives defaults."
    path = tmp_path / "config.json"
    path.write_text("[1, 2]")
    assert settings.load_settings(path) == settings.DEFAULTS
