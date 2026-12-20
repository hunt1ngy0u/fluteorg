"Tests for desktop.instance."

from flask import Flask

from desktop import instance
from desktop.server import LocalServer


def test_second_instance_is_refused_until_release(tmp_path):
    "Second instance is refused until release."
    first, second = instance.SingleInstance(tmp_path), instance.SingleInstance(tmp_path)
    assert first.acquire()
    assert not second.acquire()
    first.release()
    assert second.acquire()
    second.release()


def test_focus_existing_reaches_running_instance(tmp_path):
    "Focus existing reaches running instance."
    called = []
    guard = instance.SingleInstance(tmp_path)
    app = Flask(__name__)
    instance.register_focus_route(app, guard.token, lambda: called.append(1))
    server = LocalServer(app)
    guard.publish(server.start())
    try:
        assert instance.focus_existing(tmp_path) is True
        assert called == [1]
    finally:
        server.stop()


def test_focus_rejects_wrong_token(tmp_path):
    "Focus rejects wrong token."
    guard = instance.SingleInstance(tmp_path)
    app = Flask(__name__)
    instance.register_focus_route(app, guard.token, lambda: None)
    resp = app.test_client().post(
        instance.FOCUS_PATH, headers={instance.TOKEN_HEADER: "x"}
    )
    assert resp.status_code == 403


def test_focus_existing_without_instance_returns_false(tmp_path):
    "Focus existing without instance returns false."
    assert instance.focus_existing(tmp_path) is False
