"Rules for the fluteorg stylesheets (PRD section 8, ADR 0004)."

import re
from pathlib import Path

import pytest

UI = Path("desktop/ui")
COMPONENT_CSS = ["static/css/shell.css", "static/css/lute-redesign.css", "css/app.css"]
LITERAL_COLOR = re.compile(r"#[0-9a-fA-F]{3,8}\b|\b(?:rgb|hsl)a?\(")


@pytest.mark.parametrize("name", COMPONENT_CSS)
def test_colors_come_from_tokens(name):
    "Only tokens.css may contain literal colors."
    css = (UI / name).read_text(encoding="utf-8")
    css = re.sub(r"/\*.*?\*/", "", css, flags=re.S)
    assert LITERAL_COLOR.findall(css) == []


def test_content_column_is_768px():
    "PRD section 8: reading column is at most 768px."
    css = (UI / "static/css/shell.css").read_text(encoding="utf-8")
    rule = re.search(r"\n\.fl-content \{(.*?)\n\}", css, re.S).group(1)
    assert "max-width: 768px" in rule


def test_templates_use_prefixed_daisyui_classes():
    "Lute already styles .btn and .menu, so ours must be prefixed."
    for template in (UI / "templates").glob("*.html"):
        html = template.read_text(encoding="utf-8")
        for classes in re.findall(r'class="([^"]*)"', html):
            assert not {"btn", "menu", "card", "progress"} & set(classes.split())


def test_tokens_do_not_shadow_daisyui_variables():
    "daisyUI reads --border as a width; a color there removes every border."
    css = (UI / "static/css/tokens.css").read_text(encoding="utf-8")
    assert not re.search(r"(?<![\w-])--(border|depth|noise)\s*:", css)
