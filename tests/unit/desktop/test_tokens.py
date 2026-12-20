"Design tokens must meet WCAG AA contrast (docs/DESIGN.md section 3.2)."

import re
from pathlib import Path

import pytest

TOKENS = Path("desktop/ui/static/css/tokens.css").read_text(encoding="utf-8")


def _block(selector):
    start = TOKENS.index(selector + " {")
    body = TOKENS[start : TOKENS.index("\n}", start)]
    return dict(re.findall(r"(--[\w-]+):\s*(#[0-9a-fA-F]{6})", body))


LIGHT = _block(":root")
DARK = {**LIGHT, **_block(':root[data-theme="dark"]')}
THEMES = {"light": LIGHT, "dark": DARK}


def _lum(hex_color):
    rgb = [int(hex_color[i : i + 2], 16) / 255 for i in (1, 3, 5)]
    lin = [c / 12.92 if c <= 0.03928 else ((c + 0.055) / 1.055) ** 2.4 for c in rgb]
    return 0.2126 * lin[0] + 0.7152 * lin[1] + 0.0722 * lin[2]


def contrast(fg, bg):
    "WCAG contrast ratio."
    hi, lo = sorted((_lum(fg), _lum(bg)), reverse=True)
    return (hi + 0.05) / (lo + 0.05)


@pytest.mark.parametrize("theme", THEMES)
@pytest.mark.parametrize("status", ["new", "learning", "review", "known", "mastered"])
def test_status_pairs_meet_aa(theme, status):
    "Status text on its background is at least 4.5:1."
    tokens = THEMES[theme]
    assert (
        contrast(tokens[f"--status-{status}-fg"], tokens[f"--status-{status}-bg"])
        >= 4.5
    )


@pytest.mark.parametrize("theme", THEMES)
@pytest.mark.parametrize("surface", ["--bg", "--surface", "--surface-2"])
def test_text_and_links_on_surfaces(theme, surface):
    "Body text, muted text and brand links are readable on every surface."
    tokens = THEMES[theme]
    assert contrast(tokens["--text"], tokens[surface]) >= 4.5
    assert contrast(tokens["--text-muted"], tokens[surface]) >= 4.5
    assert contrast(tokens["--brand-600"], tokens[surface]) >= 4.5


@pytest.mark.parametrize("theme", THEMES)
def test_hero_and_buttons(theme):
    "White text on both ends of the hero gradient, and primary button text."
    tokens = THEMES[theme]
    for end in ("--hero-from", "--hero-to"):
        assert contrast(tokens["--on-hero"], tokens[end]) >= 4.5
    button_text = "#ffffff" if theme == "light" else "#12142a"
    assert contrast(button_text, tokens["--brand-600"]) >= 4.5
