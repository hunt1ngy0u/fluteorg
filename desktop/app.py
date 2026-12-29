"""
fluteorg desktop entry: first run, server startup, window.

Run with:  python -m desktop
End users never run this by hand; the installer's launcher does.
"""

import logging
import os
import subprocess
import sys
from dataclasses import dataclass
from pathlib import Path

import webview
import yaml

from lute.app_factory import create_app, data_initialization
from lute.db import db

from desktop import errors, i18n, instance, logs, paths, settings
from desktop import ui
from desktop.server import LocalServer

log = logging.getLogger("fluteorg")
WINDOW_TITLE = "fluteorg"


@dataclass
class Runtime:  # pylint: disable=too-many-instance-attributes
    "Everything created at startup (the one allowed piece of global state)."

    base: Path
    settings: dict
    lang: str
    flask_app: object
    server: LocalServer
    guard: instance.SingleInstance


def write_lute_config(base):
    "Generate the config for the embedded Lute core. Always rewritten."
    base = Path(base)
    conf = {
        "ENV": "prod",
        "DBNAME": "lute.db",
        "DATAPATH": str(base),
        "BACKUP_PATH": str(paths.backups_dir(base)),
    }
    path = paths.lute_config_file(base)
    with open(path, "w", encoding="utf-8") as f:
        yaml.safe_dump(conf, f)
    return path


def build_flask_app(base, conf, lang):
    "Lute core plus the fluteorg look; no server yet."
    flask_app = create_app(str(write_lute_config(base)))
    with flask_app.app_context():
        data_initialization(db.session)
    ui.install(flask_app, conf, lang)
    return flask_app


def bootstrap(base, guard, on_focus=None):
    """
    First run and normal start are the same path: create folders, settings,
    database and migrations, then start the local server.
    """
    paths.ensure_dirs(base)
    logs.setup_logging(paths.logs_dir(base))
    conf = settings.load_settings(paths.settings_file(base))
    lang = i18n.resolve_language(conf["language"])

    flask_app = build_flask_app(base, conf, lang)
    instance.register_focus_route(flask_app, guard.token, on_focus or (lambda: None))
    server = LocalServer(flask_app)
    port = server.start()
    guard.publish(port)
    log.info("Started on 127.0.0.1 port %s", port)
    return Runtime(Path(base), conf, lang, flask_app, server, guard)


def open_folder(folder):
    "Open a folder in the OS file manager."
    folder = str(folder)
    if sys.platform.startswith("win"):
        os.startfile(folder)  # pylint: disable=no-member
    elif sys.platform == "darwin":
        subprocess.Popen(["open", folder])  # pylint: disable=consider-using-with
    else:
        subprocess.Popen(["xdg-open", folder])  # pylint: disable=consider-using-with


def _run_window(rt):
    "Open the pywebview window and block until it is closed."
    win = rt.settings["window"]
    window = webview.create_window(
        WINDOW_TITLE,
        rt.server.url,
        width=win["width"],
        height=win["height"],
        min_size=(960, 640),
    )

    def focus():
        try:
            window.restore()
            window.show()
        except Exception:  # pylint: disable=broad-exception-caught
            log.warning("Could not focus window", exc_info=True)

    # The focus callback was bound before the window existed.
    rt.guard.focus_window = focus
    icon_file = None
    if sys.platform.startswith("win"):
        for candidate in (
            Path(__file__).resolve().parent.parent / "packaging" / "icons" / "fluteorg.ico",
            Path(__file__).resolve().parent.parent / "icons" / "fluteorg.ico",
        ):
            if candidate.exists():
                icon_file = str(candidate)
                break
    else:
        png = Path(__file__).parent / "ui" / "static" / "icon-512.png"
        if png.exists():
            icon_file = str(png)
    webview.start(icon=icon_file)


def selftest(base):
    "Headless check used by CI and the packaged build: start, GET /, stop."
    import requests  # pylint: disable=import-outside-toplevel

    guard = instance.SingleInstance(base)
    paths.ensure_dirs(base)
    if not guard.acquire():
        return 1
    try:
        rt = bootstrap(base, guard)
        resp = requests.get(rt.server.url, timeout=20)
        css = requests.get(rt.server.url + "fluteorg-static/css/shell.css", timeout=20)
        shell = 'class="fl-shell"' in resp.text
        rt.server.stop()
        db_ok = (Path(base) / "lute.db").exists()
        print(
            f"selftest status={resp.status_code} shell={shell} "
            f"css={css.status_code} db_exists={db_ok}"
        )
        ok = resp.status_code == 200 and shell and css.status_code == 200
        return 0 if ok else 1
    finally:
        guard.release()


def main(argv=None):
    "Program entry. Returns a process exit code."
    argv = sys.argv[1:] if argv is None else argv
    base = paths.data_dir()
    lang = "en"
    guard = None
    try:
        paths.ensure_dirs(base)
        logs.setup_logging(paths.logs_dir(base))
        lang = i18n.resolve_language(
            settings.load_settings(paths.settings_file(base))["language"]
        )
        if "--selftest" in argv:
            return selftest(base)

        guard = instance.SingleInstance(base)
        if not guard.acquire():
            instance.focus_existing(base)
            return 0

        guard.focus_window = lambda: None

        def on_focus():
            guard.focus_window()

        rt = bootstrap(base, guard, on_focus=on_focus)
        try:
            _run_window(rt)
        finally:
            rt.server.stop()
        return 0
    except Exception as exc:  # pylint: disable=broad-exception-caught
        error_id = logs.log_exception(exc)
        errors.show_error(
            i18n.t("error_title", lang),
            i18n.t("error_body", lang, error_id=error_id),
        )
        return 1
    finally:
        if guard:
            guard.release()
