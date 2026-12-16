"""Modelos de apresentação do resultado (data-model da feature 002). Não importa Streamlit.

Tudo aqui é derivado do `AnalysisResult` por regras fixas, sem chamar o modelo de IA (Princípio I): o
resumo de cada categoria, as linhas compactas de requisito e as contagens por status.
"""

from __future__ import annotations

import re
from collections.abc import Mapping
from dataclasses import dataclass, field

from ats.analysis.scoring import WEIGHTS_ALL, WEIGHTS_CONTENT_ONLY, WEIGHTS_NO_DESIGN, weights_for
from ats.domain.models import (
    AnalysisResult,
    CategoryName,
    CategoryScore,
    Certainty,
    CriterionResult,
    DeductionType,
    Importance,
    Status,
)
from ats.i18n import t

CATEGORY_ORDER: tuple[CategoryName, ...] = ("conteudo", "estrutura", "design")
SHORT_MAX = 160
_SENTENCE_END = re.compile(r"(?<=[.!?])\s")


def number(value: float, lang: str) -> str:
    text = str(int(value)) if float(value).is_integer() else f"{value:.1f}"
    return text.replace(".", ",") if lang != "en" else text


def explain_criterion(criterion: CriterionResult, lang: str) -> str:
    """Frase que explica um critério, por chave de modelo de texto (nunca escrita pelo modelo de IA)."""
    params = dict(criterion.explanation_params)
    if criterion.explanation_key == "criterion.requirement":
        params["importance"] = t(f"importance.{params['importance']}", lang)
        params["status"] = t(f"status.{params['status']}", lang)
        params["earned"] = number(criterion.points_earned, lang)
        params["max"] = number(criterion.points_max, lang)
    return t(criterion.explanation_key, lang, **params)


def weights_text(result: AnalysisResult, lang: str) -> str:
    evaluated = [c.category for c in result.categories if c.evaluated]
    weights = weights_for(evaluated)
    if weights is WEIGHTS_ALL:
        return t("rubric.weights", lang, content=60, structure=25, design=15)
    if weights is WEIGHTS_NO_DESIGN:
        return t("rubric.weights_no_design", lang, content=70, structure=30)
    assert weights is WEIGHTS_CONTENT_ONLY
    return t("rubric.weights_content_only", lang, content=100)


def first_sentence(text: str, limit: int = SHORT_MAX) -> str:
    """Primeira frase do texto (corte em `. `, `! ` ou `? `), com até `limit` caracteres e "…" se cortada."""
    text = " ".join(text.split())
    if not text:
        return ""
    sentence = _SENTENCE_END.split(text, maxsplit=1)[0]
    if len(sentence) <= limit:
        return sentence
    cut = sentence[: limit - 1].rsplit(" ", 1)[0].rstrip(" ,;:")
    return cut + "…"


# --- Resumo das categorias ---


@dataclass(frozen=True)
class CategorySummary:
    category: CategoryName
    evaluated: bool
    score: int | None
    weight_pct: int | None
    passed: int
    partial: int
    failed: int
    total: int
    top_gap: CriterionResult | None
    summary_key: str
    summary_params: dict[str, str | int | float] = field(default_factory=dict)

    def text(self, lang: str) -> str:
        params = dict(self.summary_params)
        if self.top_gap is not None and self.summary_key == "summary.with_gap":
            params["gap"] = explain_criterion(self.top_gap, lang)
        return t(self.summary_key, lang, **params)


def _top_gap(criteria: list[CriterionResult]) -> CriterionResult | None:
    best: CriterionResult | None = None
    for criterion in criteria:
        lost = criterion.points_max - criterion.points_earned
        if lost > 0 and (best is None or lost > best.points_max - best.points_earned):
            best = criterion
    return best


def summarize_category(category: CategoryScore, weight_pct: int | None, lang: str) -> CategorySummary:
    criteria = category.criteria
    passed = sum(1 for c in criteria if c.points_earned >= c.points_max)
    failed = sum(1 for c in criteria if c.points_earned <= 0 < c.points_max)
    partial = len(criteria) - passed - failed
    gap = _top_gap(criteria)
    if not category.evaluated:
        key = category.not_evaluated_key or "category.not_evaluated"
        params: dict[str, str | int | float] = {}
        gap = None
    elif category.category == "conteudo":
        key, params = "summary.content", {"met": passed, "partial": partial, "unmet": failed}
    elif gap is None:
        key, params = "summary.all_passed", {"passed": passed, "total": len(criteria)}
    else:
        key, params = "summary.with_gap", {"passed": passed, "total": len(criteria)}
    return CategorySummary(
        category=category.category,
        evaluated=category.evaluated,
        score=category.score if category.evaluated else None,
        weight_pct=weight_pct if category.evaluated else None,
        passed=passed,
        partial=partial,
        failed=failed,
        total=len(criteria),
        top_gap=gap,
        summary_key=key,
        summary_params=params,
    )


def build_category_summaries(result: AnalysisResult, lang: str) -> list[CategorySummary]:
    weights = weights_for([c.category for c in result.categories if c.evaluated])
    summaries = []
    for name in CATEGORY_ORDER:
        category = result.category(name)
        if category is not None:
            summaries.append(summarize_category(category, weights.get(name), lang))
    return summaries


# --- Linhas de requisito ---


@dataclass(frozen=True)
class RequirementRow:
    id: str
    status: Status
    importance: Importance
    text: str
    short_justification: str
    justification: str
    evidence: list[str]
    deduction_type: DeductionType
    certainty: Certainty
    uncertain: bool


def build_requirement_rows(
    result: AnalysisResult, lang: str, translations: Mapping[str, str] | None = None
) -> list[RequirementRow]:
    use = translations if lang != "pt_BR" else None
    rows: list[RequirementRow] = []
    for requirement in result.requirements:
        verdict = result.verdict_for(requirement.id)
        if verdict is None:
            continue
        text = (use or {}).get(f"{requirement.id}.text") or requirement.text
        justification = (use or {}).get(f"{requirement.id}.justification") or verdict.justification
        if verdict.deduction_type == "sem_evidencia":
            short = t("result.no_evidence", lang)
        else:
            short = first_sentence(justification) or t(f"status.{verdict.status}", lang)
        rows.append(
            RequirementRow(
                id=requirement.id,
                status=verdict.status,
                importance=requirement.importance,
                text=text,
                short_justification=short,
                justification=justification,
                evidence=list(verdict.evidence),
                deduction_type=verdict.deduction_type,
                certainty=verdict.certainty,
                uncertain=verdict.certainty == "baixa",
            )
        )
    return rows


# --- Contagens ---


@dataclass(frozen=True)
class StatusCounts:
    all: int
    atendido: int
    parcial: int
    nao_atendido: int

    def get(self, key: str) -> int:
        return int(getattr(self, key))


def count_statuses(rows: list[RequirementRow]) -> StatusCounts:
    return StatusCounts(
        all=len(rows),
        atendido=sum(1 for r in rows if r.status == "atendido"),
        parcial=sum(1 for r in rows if r.status == "parcial"),
        nao_atendido=sum(1 for r in rows if r.status == "nao_atendido"),
    )
