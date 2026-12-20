"""
Translation layer for desktop-shell strings (Bahasa Indonesia, English).

Every key must exist in both languages (checked by tests).
"""

import locale
import os

STRINGS = {
    "en": {
        "app_name": "fluteorg",
        "error_title": "fluteorg could not start",
        "error_body": (
            "Something went wrong while opening the app. Your data is safe.\n\n"
            "Please try opening the app again. If the problem continues, "
            "send this error code to the developer:\n\n{error_id}"
        ),
        "menu_help": "Help",
        "menu_open_logs": "Open log folder",
        "already_running": "fluteorg is already open.",
    },
    "id": {
        "app_name": "fluteorg",
        "error_title": "fluteorg tidak bisa dibuka",
        "error_body": (
            "Terjadi masalah saat membuka aplikasi. Data Anda aman.\n\n"
            "Coba buka aplikasi sekali lagi. Jika masalah berlanjut, "
            "kirimkan kode error ini ke pengembang:\n\n{error_id}"
        ),
        "menu_help": "Bantuan",
        "menu_open_logs": "Buka folder log",
        "already_running": "fluteorg sudah terbuka.",
    },
}


def system_language(environ=None):
    "Return 'id' or 'en' from the system locale (default 'en')."
    environ = os.environ if environ is None else environ
    for var in ("LC_ALL", "LC_MESSAGES", "LANG", "LANGUAGE"):
        val = environ.get(var)
        if val:
            return "id" if val.lower().startswith(("id", "in_")) else "en"
    try:
        loc = locale.getlocale()[0] or ""
    except (ValueError, TypeError):
        loc = ""
    return "id" if loc.lower().startswith(("id", "indonesian")) else "en"


def resolve_language(setting, environ=None):
    "Turn the 'language' setting (auto/id/en) into 'id' or 'en'."
    if setting in STRINGS:
        return setting
    return system_language(environ)


def t(key, lang="en", **kwargs):
    "Translate a key, falling back to English."
    table = STRINGS.get(lang, STRINGS["en"])
    text = table.get(key, STRINGS["en"][key])
    return text.format(**kwargs) if kwargs else text
