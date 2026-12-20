"The fluteorg look: shell, Home page, and legacy Lute pages inside it."

import re
from datetime import date, timedelta

import pytest
from sqlalchemy import text

from desktop import app, paths, settings
from desktop.ui import dashboard
from lute.db import db


@pytest.fixture(name="flask_app")
def _flask_app(tmp_path):
    base = tmp_path / "Fluteorg"
    paths.ensure_dirs(base)
    conf = settings.load_settings(paths.settings_file(base))
    return app.build_flask_app(base, conf, "en")


def test_pages_render_inside_shell(flask_app):
    "Home and the old Lute pages all get the sidebar and topbar."
    client = flask_app.test_client()
    for url in (
        "/",
        "/texts",
        "/term/index",
        "/language/index",
        "/stats/",
        "/settings/index",
    ):
        resp = client.get(url)
        assert resp.status_code == 200, url
        assert b'class="fl-shell"' in resp.data, url


def test_active_nav_item_is_marked(flask_app):
    "The current section is announced with aria-current."
    html = flask_app.test_client().get("/texts").data.decode()
    current = re.findall(
        r'aria-current="page"[^>]*>\s*<span[^>]*></span><span[^>]*>([^<]+)', html
    )
    assert current == ["My texts"]


def test_home_has_no_internet_references(flask_app):
    "Nothing on Home is loaded from outside this computer (CLAUDE.md section 6)."
    html = flask_app.test_client().get("/").data.decode()
    urls = re.findall(r'(?:src|href)="(https?://[^"]+)"', html)
    assert [u for u in urls if not u.startswith("http://127.0.0.1")] == []


def test_reader_keeps_bare_layout(flask_app):
    "The reader asks for no menu, so it must not get the shell yet."
    with flask_app.app_context():
        book_id = db.session.execute(text("select BkID from books limit 1")).scalar()
    resp = flask_app.test_client().get(f"/read/{book_id}")
    assert resp.status_code == 200
    assert b'class="fl-shell"' not in resp.data


def test_lute_home_logic_still_runs_for_backups(flask_app):
    "Home calls Lute's index first so automatic backups keep working."
    called = []
    original = flask_app.view_functions["index"]

    def spy():
        called.append(1)
        return original()

    flask_app.view_functions["index"] = spy
    flask_app.test_client().get("/")
    assert called == [1]


def test_status_counts_group_statuses(flask_app):
    "Learning is 1-2, review 3-4, known 5, mastered 99; others are ignored."
    with flask_app.app_context():
        s = db.session
        s.execute(text("delete from words"))
        lang = s.execute(text("select LgID from languages limit 1")).scalar()
        for i, status in enumerate([1, 2, 2, 3, 4, 5, 99, 99, 98, 0]):
            s.execute(
                text(
                    "insert into words (WoLgID, WoText, WoTextLC, WoStatus,"
                    " WoCreated, WoStatusChanged)"
                    " values (:l, :t, :t, :s, datetime('now'), datetime('now'))"
                ),
                {"l": lang, "t": f"w{i}", "s": status},
            )
        s.commit()
        assert dashboard.status_counts(s) == {
            "learning": 3,
            "review": 2,
            "known": 1,
            "mastered": 2,
        }


def test_words_read_per_day_fills_zero_days(flask_app):
    "14 entries, oldest first, with zeros where nothing was read."
    with flask_app.app_context():
        s = db.session
        s.execute(text("delete from wordsread"))
        lang = s.execute(text("select LgID from languages limit 1")).scalar()
        tx = s.execute(text("select TxID from texts limit 1")).scalar()
        today = date.today()
        s.execute(
            text(
                "insert into wordsread (WrLgID, WrTxID, WrReadDate, WrWordCount)"
                " values (:l, :t, :d, 50), (:l, :t, :d, 25)"
            ),
            {"l": lang, "t": tx, "d": f"{today.isoformat()} 09:00:00"},
        )
        s.commit()
        data = dashboard.words_read_per_day(s, days=14, today=today)
        assert len(data) == 14
        assert data[0][0] == (today - timedelta(days=13)).isoformat()
        assert data[-1] == (today.isoformat(), 75)
        assert sum(v for _, v in data[:-1]) == 0


def test_empty_states(flask_app):
    "No languages, then no books, each shows its own call to action."
    with flask_app.app_context():
        s = db.session
        for table in ("wordsread", "words", "texts", "books"):
            s.execute(text(f"delete from {table}"))
        s.commit()
    html = flask_app.test_client().get("/").data.decode()
    assert "Add your first text" in html

    with flask_app.app_context():
        db.session.execute(text("delete from languages"))
        db.session.commit()
    html = flask_app.test_client().get("/").data.decode()
    assert "Choose a language to study" in html
