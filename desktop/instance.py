"""
Single-instance guard (F-INS-07).

A lock file in the data folder allows only one running instance.  The
running instance writes its port and a random token to instance.json so a
second launch can ask it to focus its window.
"""

import hmac
import json
import os
import secrets
import sys

import requests

from desktop import paths

FOCUS_PATH = "/__fluteorg/focus"
TOKEN_HEADER = "X-Fluteorg-Token"


class SingleInstance:
    "Holds an exclusive lock for the lifetime of the process."

    def __init__(self, base):
        self.base = base
        self.token = secrets.token_hex(16)
        self._fh = None

    def acquire(self):
        "Return True if we are the only instance."
        # pylint: disable-next=consider-using-with
        fh = open(paths.lock_file(self.base), "a+b")
        try:
            if sys.platform.startswith("win"):
                import msvcrt  # pylint: disable=import-outside-toplevel,import-error

                fh.seek(0)
                msvcrt.locking(fh.fileno(), msvcrt.LK_NBLCK, 1)
            else:
                import fcntl  # pylint: disable=import-outside-toplevel

                fcntl.flock(fh.fileno(), fcntl.LOCK_EX | fcntl.LOCK_NB)
        except OSError:
            fh.close()
            return False
        self._fh = fh
        return True

    def publish(self, port):
        "Record port and token for a second launch to use."
        info = {"port": port, "token": self.token, "pid": os.getpid()}
        path = paths.instance_file(self.base)
        tmp = f"{path}.tmp"
        with open(tmp, "w", encoding="utf-8") as f:
            json.dump(info, f)
        os.replace(tmp, path)

    def release(self):
        "Release lock and remove instance info."
        try:
            os.remove(paths.instance_file(self.base))
        except OSError:
            pass
        if self._fh:
            self._fh.close()
            self._fh = None


def focus_existing(base):
    "Ask the running instance to focus its window. Returns True on success."
    try:
        with open(paths.instance_file(base), "r", encoding="utf-8") as f:
            info = json.load(f)
        resp = requests.post(
            f"http://127.0.0.1:{int(info['port'])}{FOCUS_PATH}",
            headers={TOKEN_HEADER: str(info["token"])},
            timeout=2,
        )
        return resp.status_code == 204
    except (OSError, ValueError, KeyError, requests.RequestException):
        return False


def register_focus_route(flask_app, token, on_focus):
    "Add the focus endpoint to the Flask app (token protected)."

    @flask_app.route(FOCUS_PATH, methods=["POST"], endpoint="fluteorg_focus")
    def _focus():
        from flask import request  # pylint: disable=import-outside-toplevel

        sent = request.headers.get(TOKEN_HEADER, "")
        if not hmac.compare_digest(sent, token):
            return ("", 403)
        on_focus()
        return ("", 204)
