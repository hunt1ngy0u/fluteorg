"Tests for desktop.paths."

from pathlib import Path

from desktop import paths


def test_windows_uses_appdata():
    "Windows uses appdata."
    got = paths.data_dir("win32", {"APPDATA": r"C:\Users\a\AppData\Roaming"}, "/h")
    assert got.name == "Fluteorg"
    assert "AppData" in str(got)


def test_windows_falls_back_to_home():
    "Windows falls back to home."
    got = paths.data_dir("win32", {}, "/h")
    assert got == Path("/h/AppData/Roaming/Fluteorg")


def test_macos():
    "Macos."
    assert paths.data_dir("darwin", {}, "/h") == Path(
        "/h/Library/Application Support/Fluteorg"
    )


def test_linux_default_and_xdg():
    "Linux default and xdg."
    assert paths.data_dir("linux", {}, "/h") == Path("/h/.local/share/fluteorg")
    assert paths.data_dir("linux", {"XDG_DATA_HOME": "/x"}, "/h") == Path("/x/fluteorg")


def test_ensure_dirs_creates_subfolders(tmp_path):
    "Ensure dirs creates subfolders."
    base = tmp_path / "new" / "data"
    paths.ensure_dirs(base)
    assert (base / "logs").is_dir()
    assert (base / "backups").is_dir()
