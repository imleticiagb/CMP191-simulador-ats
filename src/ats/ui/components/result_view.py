"""Tela de resultado condensada (US1 da feature 002): painel-resumo e quatro abas.

Abas: Requisitos (linhas compactas filtráveis), Categorias (critérios de cada categoria), Como melhorar
(sugestões) e Como calculamos (fórmula, pesos e regras). Nada aqui muda a nota: só reorganiza o resultado.
"""

from __future__ import annotations

from collections.abc import Mapping

import streamlit as st

from ats.domain.models import AnalysisResult, Hint
from ats.i18n import t
from ats.ui.components.requirement_row import render_requirement_rows
from ats.ui.components.summary_panel import render_summary_panel
from ats.ui.view_models import (
    build_category_summaries,
    build_requirement_rows,
    count_statuses,
    explain_criterion,
    number,
    weights_text,
)

FILTER_OPTIONS = ("all", "atendido", "parcial", "nao_atendido")
FILTER_KEY = "req_filter"
# Ícones Material do Streamlit: aparecem iguais nos três status e vêm sempre com o rótulo em texto
FILTER_ICONS = {
    "all": "",
    "atendido": ":material/check_circle: ",
    "parcial": ":material/contrast: ",
    "nao_atendido": ":material/cancel: ",
}


def resolve_hint(
    hint: Hint, result: AnalysisResult, lang: str, translations: Mapping[str, str] | None
) -> str:
    """Monta a sugestão: parâmetros `i18n:` viram texto traduzido e `req:Rn` vira o texto do requisito."""
    params: dict[str, str | int | float] = {}
    for name, value in hint.params.items():
        if isinstance(value, str) and value.startswith("i18n:"):
            params[name] = t(value[5:], lang)
        elif isinstance(value, str) and value.startswith("req:"):
            requirement = next((r for r in result.requirements if r.id == value[4:]), None)
            original = requirement.text if requirement else value[4:]
            use = translations if lang != "pt_BR" else None
            params[name] = (use or {}).get(f"{value[4:]}.text") or original
        else:
            params[name] = value
    return t(hint.key, lang, **params)


def _requirements_tab(result: AnalysisResult, lang: str, translations: Mapping[str, str] | None) -> None:
    rows = build_requirement_rows(result, lang, translations)
    counts = count_statuses(rows)
    if st.session_state.get(FILTER_KEY) not in FILTER_OPTIONS:
        st.session_state[FILTER_KEY] = "all"
    choice = st.segmented_control(
        t("filter.label", lang),
        options=FILTER_OPTIONS,
        format_func=lambda key: FILTER_ICONS[key] + t(f"filter.{key}", lang, count=counts.get(key)),
        key=FILTER_KEY,
        selection_mode="single",
        label_visibility="collapsed",
    )
    shown = rows if choice in (None, "all") else [r for r in rows if r.status == choice]
    if shown:
        st.markdown(render_requirement_rows(shown, lang), unsafe_allow_html=True)
    else:
        st.caption(t("filter.empty", lang))


def _criterion_mark(earned: float, maximum: float) -> str:
    if earned >= maximum:
        return "✔"
    return "◐" if earned > 0 else "✖"


def _categories_tab(result: AnalysisResult, lang: str) -> None:
    columns = st.columns(max(len(result.categories), 1))
    for column, category in zip(columns, result.categories, strict=False):
        with column:
            title = t(f"category.{category.category}", lang)
            score = f"{category.score}/100" if category.evaluated else t("category.not_evaluated", lang)
            st.markdown(f"**{title}** · {score}")
            st.caption(t(f"category.{category.category}.desc", lang))
            if not category.evaluated:
                if category.not_evaluated_key:
                    st.caption(t(category.not_evaluated_key, lang))
                continue
            lines = []
            for criterion in category.criteria:
                mark = _criterion_mark(criterion.points_earned, criterion.points_max)
                points = t(
                    "rubric.points",
                    lang,
                    earned=number(criterion.points_earned, lang),
                    max=number(criterion.points_max, lang),
                )
                lines.append(f"- {mark} **{points}**: {explain_criterion(criterion, lang)}")
            st.markdown("\n".join(lines))


def _hints_tab(result: AnalysisResult, lang: str, translations: Mapping[str, str] | None) -> None:
    if result.improvement_hints:
        st.markdown(
            "\n".join(f"- {resolve_hint(h, result, lang, translations)}" for h in result.improvement_hints)
        )
    else:
        st.markdown(t("result.hints_none", lang))


def _rules_tab(result: AnalysisResult, lang: str) -> None:
    st.markdown(t("rubric.formula", lang))
    st.markdown(weights_text(result, lang))
    rules = [t("rubric.content", lang), t("rubric.structure", lang)]
    if any(c.category == "design" and c.evaluated for c in result.categories):
        rules.append(t("rubric.design", lang))
    st.markdown("\n".join(f"- {rule}" for rule in rules))


def render_result(
    result: AnalysisResult, lang: str = "pt_BR", translations: Mapping[str, str] | None = None
) -> None:
    render_summary_panel(result, build_category_summaries(result, lang), lang)

    rows_count = sum(1 for r in result.requirements if result.verdict_for(r.id) is not None)
    requirements, categories, hints, rules = st.tabs(
        [
            t("tab.requirements", lang, count=rows_count),
            t("tab.categories", lang),
            t("tab.hints", lang, count=len(result.improvement_hints)),
            t("tab.rules", lang),
        ]
    )
    with requirements:
        _requirements_tab(result, lang, translations)
    with categories:
        _categories_tab(result, lang)
    with hints:
        _hints_tab(result, lang, translations)
    with rules:
        _rules_tab(result, lang)
