"""
Local web server: 127.0.0.1 only, free port chosen by the OS.

Binding port 0 avoids the race of "find a free port, then bind it".
"""

import threading

from waitress.server import create_server

HOST = "127.0.0.1"


class LocalServer:
    "Runs a WSGI app on a background thread."

    def __init__(self, wsgi_app):
        self._server = create_server(wsgi_app, host=HOST, port=0, ident="fluteorg")
        self._thread = threading.Thread(
            target=self._server.run, name="fluteorg-server", daemon=True
        )

    @property
    def port(self):
        "The port the OS gave us."
        return int(self._server.effective_port)

    @property
    def url(self):
        "Base URL of the running server."
        return f"http://{HOST}:{self.port}/"

    def start(self):
        "Start serving."
        self._thread.start()
        return self.port

    def stop(self):
        "Stop serving."
        self._server.close()
