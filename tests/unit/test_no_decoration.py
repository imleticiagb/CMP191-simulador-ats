"""FR-016 (Princípio IV): nenhum elemento puramente decorativo (corações, emojis ornamentais)."""

from __future__ import annotations

import importlib.util
from pathlib import Path

from ats.ui.components.requirement_row import render_requirement_rows
from ats.ui.components.score_bar import render_score_bar
from ats.ui.components.summary_panel import render_category_card
from ats.ui.theme import build_css
from ats.ui.view_models import CategorySummary, RequirementRow

ROOT = Path(__file__).parent.parent.parent
HEART_MARKS = ["♥", "❤", "💗", "💖", "💕", "♡", "ats-heart", "heart"]
# Revisão de 2026-12-16 (spec FR-016, FR-019): sem ícones de status, selos preenchidos nem bandeiras
AI_LOOK_MARKS = ["✔", "◐", "✖", "ats-badge status-", "ats-flag", "<img"]


def _row() -> RequirementRow:
    return RequirementRow(
        id="R1",
        status="parcial",
        importance="desejavel",
        text="Requisito",
        short_justification="Resumo.",
        justification="Resumo. Detalhe.",
        evidence=["trecho"],
        deduction_type="sinonimo",
        certainty="baixa",
        uncertain=True,
    )


def _generated_pieces() -> list[str]:
    pieces = [build_css(), render_score_bar(70, "x"), render_score_bar(None, "x", not_evaluated_text="n")]
    pieces.append(render_requirement_rows([_row()], "pt_BR"))
    summary = CategorySummary(
        "estrutura", True, 80, 30, 3, 0, 1, 4, None, "summary.all_passed", {"passed": 3, "total": 4}
    )
    pieces.append(render_category_card(summary, "pt_BR"))
    # Componentes da US2 entram aqui quando existirem.
    for module, func, args in (("ats.ui.components.steps", "render_steps", ("informar", "pt_BR")),):
        if importlib.util.find_spec(module) is not None:
            pieces.append(getattr(importlib.import_module(module), func)(*args))
    return pieces


def has_decoration(text: str) -> list[str]:
    lower = text.lower()
    return [mark for mark in HEART_MARKS if mark in lower]


def has_ai_look(text: str) -> list[str]:
    return [mark for mark in AI_LOOK_MARKS if mark in text]


def test_generated_html_and_css_have_no_hearts():
    for piece in _generated_pieces():
        assert not has_decoration(piece), has_decoration(piece)


def test_generated_html_has_no_status_icons_badges_or_flags():
    for piece in _generated_pieces()[1:]:  # o CSS fica de fora: ele pode citar seletores
        assert not has_ai_look(piece), has_ai_look(piece)


def test_flag_images_are_gone():
    assert not (ROOT / "static" / "flags").exists()


def test_hearts_module_is_gone():
    assert importlib.util.find_spec("ats.ui.components.hearts") is None


def test_app_has_no_emoji_page_icon():
    source = (ROOT / "app.py").read_text(encoding="utf-8")
    assert not has_decoration(source)
    assert "💗" not in source and 'page_icon="' not in source
