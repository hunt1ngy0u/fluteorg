"First-run path: empty data folder, nothing configured (CLAUDE.md section 5)."

import requests

from desktop import app, instance, paths


def test_first_run_creates_everything_and_serves(tmp_path):
    "First run creates everything and serves."
    base = tmp_path / "Fluteorg"  # does not exist yet
    guard = instance.SingleInstance(base)
    paths.ensure_dirs(base)
    assert guard.acquire()
    rt = None
    try:
        rt = app.bootstrap(base, guard)
        assert (base / "lute.db").exists()
        assert (base / "config.json").exists()
        assert (base / "logs" / "fluteorg.log").exists()
        assert rt.server.url.startswith("http://127.0.0.1:")
        assert requests.get(rt.server.url, timeout=20).status_code == 200
    finally:
        if rt:
            rt.server.stop()
        guard.release()


def test_startup_failure_shows_dialog_without_traceback(tmp_path, monkeypatch):
    "Startup failure shows dialog without traceback."
    shown = []
    monkeypatch.setattr(paths, "data_dir", lambda: tmp_path)
    monkeypatch.setattr(app.errors, "show_error", lambda t, m: shown.append((t, m)))

    def boom(*_a, **_k):
        raise RuntimeError("secret internal detail")

    monkeypatch.setattr(app, "bootstrap", boom)
    assert app.main([]) == 1
    message = shown[0][1]
    assert "secret internal detail" not in message
    assert "Traceback" not in message
    assert "secret internal detail" in (tmp_path / "logs" / "fluteorg.log").read_text()
