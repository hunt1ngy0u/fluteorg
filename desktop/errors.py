"""
Plain-language error dialog. Never shows a traceback.

Tries a native dialog; always falls back to stderr.
"""

import subprocess
import shutil
import sys


def _tk_dialog(title, message):
    # pylint: disable=import-outside-toplevel,import-error
    import tkinter
    from tkinter import messagebox

    root = tkinter.Tk()
    root.withdraw()
    messagebox.showerror(title, message)
    root.destroy()


def _mac_dialog(title, message):
    def esc(text):
        return text.replace("\\", "\\\\").replace('"', '\\"')

    script = (
        f'display dialog "{esc(message)}" with title "{esc(title)}" '
        'buttons {"OK"} with icon stop'
    )
    subprocess.run(["osascript", "-e", script], check=True, timeout=120)


def _linux_dialog(title, message):
    for tool, args in (
        ("zenity", ["--error", "--title", title, "--text", message]),
        ("kdialog", ["--error", message, "--title", title]),
    ):
        if shutil.which(tool):
            subprocess.run([tool, *args], check=True, timeout=120)
            return
    raise RuntimeError("no dialog tool")


def show_error(title, message):
    "Show the dialog; never raise."
    attempts = [_tk_dialog]
    if sys.platform == "darwin":
        attempts.insert(0, _mac_dialog)
    elif sys.platform.startswith("linux"):
        attempts.insert(0, _linux_dialog)
    for attempt in attempts:
        try:
            attempt(title, message)
            return
        except Exception:  # pylint: disable=broad-exception-caught
            continue
    print(f"{title}\n{message}", file=sys.stderr)
