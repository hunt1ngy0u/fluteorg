"Tests for desktop.server."

import requests
from flask import Flask

from desktop.server import LocalServer


def test_server_binds_loopback_on_free_port():
    "Server binds loopback on free port."
    app = Flask(__name__)

    @app.route("/")
    def index():
        return "ok"

    server = LocalServer(app)
    port = server.start()
    try:
        assert port > 0
        assert server.url.startswith("http://127.0.0.1:")
        assert requests.get(server.url, timeout=5).text == "ok"
    finally:
        server.stop()


def test_two_servers_get_different_ports():
    "Two servers get different ports."
    a, b = LocalServer(Flask("a")), LocalServer(Flask("b"))
    try:
        assert a.port != b.port
    finally:
        a.stop()
        b.stop()
