"""Painel-resumo do resultado: nota geral e as três categorias lado a lado (FR-001, FR-002 da feature 002)."""

from __future__ import annotations

from collections.abc import Sequence
from html import escape

from ats.domain.models import AnalysisResult
from ats.i18n import t
from ats.ui.components.score_bar import render_score_bar
from ats.ui.view_models import CategorySummary


def render_overall_card(result: AnalysisResult, lang: str) -> str:
    label = t("result.overall", lang)
    bar = render_score_bar(result.overall, label, show_head=False)
    lines = [escape(t(f"result.source.{result.source}", lang))]
    for note in result.language_notes:
        job = t(f"doclang.{result.job_language or 'other'}", lang)
        resume = t(f"doclang.{result.resume_language or 'other'}", lang)
        lines.append(escape(t(note, lang, job=job, resume=resume)))
    meta = "".join(f'<p class="ats-summary-line">{line}</p>' for line in lines)
    return (
        f'<div class="ats-summary-card ats-overall">'
        f'<div class="ats-summary-name">{escape(label)}</div>'
        f'<div class="ats-score">{result.overall}/100</div>{bar}{meta}</div>'
    )


def render_category_card(summary: CategorySummary, lang: str) -> str:
    name = t(f"category.{summary.category}", lang)
    weight = (
        f'<span class="ats-summary-weight">{escape(t("summary.weight", lang, pct=summary.weight_pct))}</span>'
        if summary.weight_pct is not None
        else ""
    )
    value = f"{summary.score}/100" if summary.evaluated else t("category.not_evaluated", lang)
    bar = render_score_bar(
        summary.score if summary.evaluated else None,
        name,
        not_evaluated_text=t("category.not_evaluated", lang),
        show_head=False,
    )
    return (
        f'<div class="ats-summary-card">'
        f'<div class="ats-summary-head"><span class="ats-summary-name">{escape(name)}</span>{weight}</div>'
        f'<div class="ats-category-score">{escape(value)}</div>{bar}'
        f'<p class="ats-summary-line">{escape(summary.text(lang))}</p></div>'
    )


def render_summary_html(result: AnalysisResult, summaries: Sequence[CategorySummary], lang: str) -> str:
    """Grade com os quatro cartões. Uma grade só (em vez de colunas) deixa todos com a mesma altura."""
    cards = [render_overall_card(result, lang), *(render_category_card(s, lang) for s in summaries)]
    return f'<div class="ats-summary">{"".join(cards)}</div>'


def render_summary_panel(result: AnalysisResult, summaries: Sequence[CategorySummary], lang: str) -> None:
    import streamlit as st

    st.markdown(render_summary_html(result, summaries, lang), unsafe_allow_html=True)
