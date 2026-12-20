"Tests for desktop.i18n."

from desktop import i18n


def test_both_languages_have_same_keys():
    "Both languages have same keys."
    assert set(i18n.STRINGS["id"]) == set(i18n.STRINGS["en"])


def test_system_language_detection():
    "System language detection."
    assert i18n.system_language({"LANG": "id_ID.UTF-8"}) == "id"
    assert i18n.system_language({"LANG": "en_US.UTF-8"}) == "en"


def test_explicit_setting_wins():
    "Explicit setting wins."
    assert i18n.resolve_language("id", {"LANG": "en_US"}) == "id"
    assert i18n.resolve_language("auto", {"LANG": "id_ID"}) == "id"


def test_error_text_has_code_and_no_traceback_words():
    "Error text has code and no traceback words."
    for lang in ("id", "en"):
        text = i18n.t("error_body", lang, error_id="ABCD1234")
        assert "ABCD1234" in text
        assert "Traceback" not in text
