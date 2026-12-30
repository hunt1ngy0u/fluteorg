"Design tokens must meet WCAG AA contrast (PRD section 8)."

import re
from pathlib import Path

import pytest

TOKENS = Path("desktop/ui/static/css/tokens.css").read_text(encoding="utf-8")


def _block(selector):
    start = TOKENS.index(selector + " {")
    body = TOKENS[start : TOKENS.index("\n}", start)]
    return dict(re.findall(r"(--[\w-]+):\s*([^;]+);", body))


def _resolve(tokens, name):
    "Follow var(--x) references until a literal color."
    value = tokens[name].strip()
    ref = re.fullmatch(r"var\((--[\w-]+)\)", value)
    return _resolve(tokens, ref.group(1)) if ref else value


def _on(color, background):
    "Flatten a #rrggbbaa color over an opaque background."
    if len(color) != 9:
        return color
    alpha = int(color[7:], 16) / 255
    mixed = (
        round(
            int(color[i : i + 2], 16) * alpha
            + int(background[i : i + 2], 16) * (1 - alpha)
        )
        for i in (1, 3, 5)
    )
    return "#" + "".join(f"{c:02x}" for c in mixed)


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
    fg = _resolve(tokens, f"--status-{status}-fg")
    bg = _resolve(tokens, f"--status-{status}-bg")
    assert contrast(fg, bg) >= 4.5


@pytest.mark.parametrize("theme", THEMES)
@pytest.mark.parametrize(
    "surface", ["--bg", "--surface", "--surface-sidebar", "--surface-2"]
)
def test_text_and_links_on_surfaces(theme, surface):
    "Body text, muted text and links are readable on every surface."
    tokens = THEMES[theme]
    background = _on(_resolve(tokens, surface), _resolve(tokens, "--bg"))
    for name in ("--text", "--text-muted", "--brand-600"):
        assert contrast(_resolve(tokens, name), background) >= 4.5


@pytest.mark.parametrize("theme", THEMES)
def test_primary_button_text(theme):
    "Primary buttons put the canvas color on the ink color."
    tokens = THEMES[theme]
    assert contrast(_resolve(tokens, "--bg"), _resolve(tokens, "--brand-600")) >= 4.5
