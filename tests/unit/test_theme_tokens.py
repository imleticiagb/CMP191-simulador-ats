"""Princípio III (constituição 2.0.0): só neutros e um acento sóbrio, cores centralizadas e contraste AA."""

from __future__ import annotations

import colorsys
import re
import tomllib
from pathlib import Path
from urllib.parse import unquote

import pytest

from ats.ui import tokens
from ats.ui.components.score_bar import render_score_bar
from ats.ui.theme import build_css

ROOT = Path(__file__).parent.parent.parent
HEX = re.compile(r"#[0-9A-Fa-f]{6}\b")
ALLOWED = tokens.allowed_colors()
ACCENT_NAMES = {"accent", "accent_soft"}


def _colors(text: str) -> set[str]:
    return {c.upper() for c in HEX.findall(unquote(text))}


def _hls(color: str) -> tuple[float, float, float]:
    r, g, b = (v / 255 for v in tokens.hex_to_rgb(color))
    return colorsys.rgb_to_hls(r, g, b)


def test_generated_css_uses_only_token_colors():
    assert _colors(build_css()) <= ALLOWED


def test_generated_html_pieces_use_only_token_colors():
    for piece in (render_score_bar(60, "x"), render_score_bar(None, "x", not_evaluated_text="n")):
        assert _colors(piece) <= ALLOWED


def test_config_toml_uses_only_token_colors():
    config = tomllib.loads((ROOT / ".streamlit" / "config.toml").read_text(encoding="utf-8"))
    assert _colors(str(config["theme"])) <= ALLOWED


def test_no_hex_colors_in_source_outside_tokens():
    files = [ROOT / "app.py", *(ROOT / "src" / "ats").rglob("*.py")]
    offenders = {
        str(f.relative_to(ROOT)): sorted(_colors(f.read_text(encoding="utf-8")))
        for f in files
        if f.name != "tokens.py" and _colors(f.read_text(encoding="utf-8"))
    }
    assert not offenders, offenders


def test_identity_colors_are_neutrals_plus_one_accent_hue():
    for name, value in tokens.IDENTITY_COLORS.items():
        if name in ACCENT_NAMES:
            continue
        rgb = tokens.hex_to_rgb(value)
        chroma = (max(rgb) - min(rgb)) / 255  # a saturação HLS exagera tons muito claros, como o creme
        assert chroma <= 0.10, f"{name} ({value}) não é neutra: croma {chroma:.2f}"
    hues = [_hls(tokens.IDENTITY_COLORS[n])[0] * 360 for n in ACCENT_NAMES]
    assert max(hues) - min(hues) <= 10, "acento e acento suave devem ter a mesma matiz"
    assert {"paper", "surface", "ink", "accent"} <= set(tokens.IDENTITY_COLORS)


def test_score_bar_scale_uses_the_accent_hue():
    for color in (tokens.BAR_LIGHT, tokens.BAR_DEEP):
        assert abs(_hls(color)[0] - _hls(tokens.ACCENT)[0]) * 360 <= 10


@pytest.mark.parametrize(("fg", "bg"), tokens.TEXT_BACKGROUND_PAIRS)
def test_text_and_background_pairs_have_contrast_of_at_least_4_5(fg, bg):
    assert tokens.contrast_ratio(fg, bg) >= 4.5, (fg, bg)


@pytest.mark.parametrize(("fg", "bg"), tokens.NON_TEXT_PAIRS)
def test_borders_and_bar_segments_have_contrast_of_at_least_3(fg, bg):
    assert tokens.contrast_ratio(fg, bg) >= 3.0, (fg, bg)


def test_bar_scale_goes_from_light_to_deep():
    colors = tokens.bar_segment_colors()
    assert len(colors) == 20 == tokens.BAR_SEGMENTS
    assert colors[0] == tokens.BAR_LIGHT and colors[-1] == tokens.BAR_DEEP
    lum = [tokens._luminance(c) for c in colors]
    assert lum == sorted(lum, reverse=True), "cada segmento é mais escuro que o anterior"
