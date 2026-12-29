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
        "help_desc": "View application logs for troubleshooting.",
        "already_running": "fluteorg is already open.",
        "skip": "Skip to content",
        "toggle_theme": "Switch light/dark theme",
        "toggle_sidebar": "Collapse or expand the menu",
        "nav_home": "Home",
        "nav_texts": "My texts",
        "nav_vocab": "Vocabulary",
        "nav_stats": "Statistics",
        "nav_languages": "Languages",
        "nav_settings": "Settings",
        "home_welcome": "Welcome back",
        "home_studying": "Studying {language}",
        "continue_title": "Continue reading",
        "continue_btn": "Continue",
        "tutorial_title": "Start with the tutorial",
        "tutorial_body": "A short text that shows you how fluteorg works.",
        "tutorial_btn": "Open the tutorial",
        "page_of": "Page {cur} of {total}",
        "status_learning": "Learning",
        "status_review": "Almost known",
        "status_known": "Known",
        "status_mastered": "Mastered",
        "words_count": "{n} words",
        "activity_title": "Words read, last 14 days",
        "activity_empty": "Read a page and your progress will show up here.",
        "activity_summary": "{n} words read in the last 14 days.",
        "recent_title": "Recent texts",
        "view_all": "View all",
        "add_text": "Add text",
        "empty_title": "Add your first text",
        "empty_body": (
            "Paste something you want to read. Click any word "
            "you do not know to see what it means."
        ),
        "empty_lang_title": "Choose a language to study",
        "empty_lang_body": (
            "Pick the language of the texts you "
            "want to read. You can add more later."
        ),
        "add_language": "Add a language",
        "pages_count": "{n} pages",
        "page_one": "1 page",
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
        "help_desc": "Lihat log aplikasi untuk pemecahan masalah.",
        "already_running": "fluteorg sudah terbuka.",
        "skip": "Lewati ke konten",
        "toggle_theme": "Ganti tema terang/gelap",
        "toggle_sidebar": "Ciutkan atau lebarkan menu",
        "nav_home": "Beranda",
        "nav_texts": "Teks saya",
        "nav_vocab": "Kosakata",
        "nav_stats": "Statistik",
        "nav_languages": "Bahasa",
        "nav_settings": "Pengaturan",
        "home_welcome": "Selamat datang kembali",
        "home_studying": "Belajar {language}",
        "continue_title": "Lanjutkan membaca",
        "continue_btn": "Lanjutkan",
        "tutorial_title": "Mulai dengan tutorial",
        "tutorial_body": "Teks singkat yang menunjukkan cara kerja fluteorg.",
        "tutorial_btn": "Buka tutorial",
        "page_of": "Halaman {cur} dari {total}",
        "status_learning": "Belajar",
        "status_review": "Hampir hafal",
        "status_known": "Dikenal",
        "status_mastered": "Dikuasai",
        "words_count": "{n} kata",
        "activity_title": "Kata dibaca, 14 hari terakhir",
        "activity_empty": "Baca satu halaman dan progresmu akan tampil di sini.",
        "activity_summary": "{n} kata dibaca dalam 14 hari terakhir.",
        "recent_title": "Teks terbaru",
        "view_all": "Lihat semua",
        "add_text": "Tambah teks",
        "empty_title": "Tambah teks pertamamu",
        "empty_body": (
            "Tempel teks yang ingin kamu baca. Klik "
            "kata yang belum kamu kenal untuk melihat artinya."
        ),
        "empty_lang_title": "Pilih bahasa yang ingin dipelajari",
        "empty_lang_body": (
            "Pilih bahasa dari teks yang ingin kamu "
            "baca. Kamu bisa menambah bahasa lain nanti."
        ),
        "add_language": "Tambah bahasa",
        "pages_count": "{n} halaman",
        "page_one": "1 halaman",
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
