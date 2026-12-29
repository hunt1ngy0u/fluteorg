"""
fluteorg look and feel, layered on top of Lute without editing `lute/`.

* `templates/base.html` shadows Lute's own base template, so every Lute page
  gets the new shell (sidebar and topbar).  Pages that ask for no menu
  (`hide_top_menu`, such as the reader) keep Lute's bare layout for now.
* `/` becomes the new Home page.  Lute's book list moves to `/texts`.
* Static files (tokens, fonts, icons, Chart.js) are served from
  `/fluteorg-static/`, all bundled locally; nothing is loaded from the internet.
"""

from pathlib import Path

from flask import Blueprint, jsonify, render_template, request
from jinja2 import ChoiceLoader, FileSystemLoader

from lute.db import db
from lute.db.demo import Service as DemoService
from lute.utils.formutils import valid_current_language_id

from desktop import i18n, paths
from desktop.ui import dashboard

UI_DIR = Path(__file__).parent

# (key, href, icon, path prefixes that mark it active)
NAV = (
    ("nav_home", "/", "house", None),
    ("nav_texts", "/texts", "book-open-text", ("/texts", "/book")),
    ("nav_vocab", "/term/index", "languages", ("/term",)),
    ("nav_stats", "/stats/", "chart-column", ("/stats",)),
    ("nav_languages", "/language/index", "globe", ("/language",)),
    (
        "nav_settings",
        "/settings/index",
        "settings",
        ("/settings", "/backup", "/ankiexport"),
    ),
)


def _nav_items(path, lang):
    items = []
    for key, href, icon, prefixes in NAV:
        active = path == "/" if prefixes is None else path.startswith(prefixes)
        items.append(
            {
                "label": i18n.t(key, lang),
                "href": href,
                "icon": icon,
                "active": active,
            }
        )
    return items


def _language_name(session):
    lang_id = valid_current_language_id(session)
    if not lang_id:
        return None
    from sqlalchemy import text  # pylint: disable=import-outside-toplevel

    return session.execute(
        text("SELECT LgName FROM languages WHERE LgID = :i"), {"i": int(lang_id)}
    ).scalar()


def install(flask_app, settings, lang):
    "Attach templates, static files, context and the Home route."
    flask_app.jinja_loader = ChoiceLoader(
        [FileSystemLoader(str(UI_DIR / "templates")), flask_app.jinja_loader]
    )
    flask_app.register_blueprint(
        Blueprint(
            "fluteorg_ui",
            __name__,
            static_folder=str(UI_DIR / "static"),
            static_url_path="/fluteorg-static",
        )
    )

    @flask_app.context_processor
    def _shell_context():
        items = _nav_items(request.path, lang)
        active = next((i["label"] for i in items if i["active"]), "fluteorg")
        return {
            "fl_t": lambda key, **kw: i18n.t(key, lang, **kw),
            "fl_lang": lang,
            "fl_theme": settings.get("theme", "system"),
            "fl_nav": items,
            "fl_page_title": active,
        }

    @flask_app.before_request
    def _home_and_texts():
        if request.method != "GET":
            return None
        if request.path == "/texts":
            # Lute's own home page, now "My texts".
            return flask_app.view_functions["index"]()
        if request.path != "/":
            return None
        # Run Lute's home logic first: it triggers the automatic backup by
        # redirecting.  If it does, honor that; otherwise show our Home.
        lute_home = flask_app.view_functions["index"]()
        if getattr(lute_home, "status_code", 200) in (301, 302, 303, 307, 308):
            return lute_home
        demo = DemoService(db.session)
        data = dashboard.build(
            db.session,
            tutorial_book_id=demo.tutorial_book_id(),
            language_name=_language_name(db.session),
        )
        return render_template("dashboard.html", fl_native=True, **data)

    @flask_app.route("/fluteorg/open-logs", methods=["POST"])
    def _open_logs():
        from desktop.app import open_folder  # pylint: disable=import-outside-toplevel

        open_folder(paths.logs_dir(paths.data_dir()))
        return jsonify({"ok": True})
