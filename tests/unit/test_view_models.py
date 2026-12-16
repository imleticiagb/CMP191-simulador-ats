"""Modelos de apresentação (data-model da feature 002): resumo das categorias, linhas e contagens."""

from __future__ import annotations

import pytest

from ats.analysis.llm_client import FakeLlmClient
from ats.analysis.pipeline import analyze
from ats.domain.models import CategoryScore, CriterionResult, ExtractionOutput, MatchOutput
from ats.i18n import t
from ats.ui.view_models import (
    SHORT_MAX,
    build_category_summaries,
    build_requirement_rows,
    count_statuses,
    first_sentence,
    summarize_category,
)


@pytest.fixture(scope="module")
def result_15():
    from tests.conftest import FIXTURES

    def read(name: str) -> str:
        return (FIXTURES / name).read_text(encoding="utf-8")

    client = FakeLlmClient(
        extract=ExtractionOutput.model_validate_json(read("extract_15_req.json")),
        match=MatchOutput.model_validate_json(read("match_15_req.json")),
    )
    return analyze(read("job_15_req.txt"), read("resume_15_req.txt"), client, source="pasted", cache={})


def _criterion(cid: str, earned: float, maximum: float) -> CriterionResult:
    return CriterionResult(
        id=cid,
        points_earned=earned,
        points_max=maximum,
        explanation_key="criterion.email.fail" if earned < maximum else "criterion.email.pass",
    )


# --- Resumo das categorias ---


def test_summaries_follow_category_order_with_weights(result_15):
    summaries = build_category_summaries(result_15, "pt_BR")
    assert [s.category for s in summaries] == ["conteudo", "estrutura", "design"]
    content, structure, design = summaries
    assert (content.weight_pct, structure.weight_pct, design.weight_pct) == (70, 30, None)
    assert content.score == result_15.category("conteudo").score


def test_content_summary_counts_requirement_statuses(result_15):
    content = build_category_summaries(result_15, "pt_BR")[0]
    assert (content.passed, content.partial, content.failed, content.total) == (7, 4, 4, 15)
    assert content.summary_key == "summary.content"
    assert content.text("pt_BR") == "7 atendidos, 4 parciais, 4 não atendidos"


def test_design_not_evaluated_uses_its_reason(result_15):
    design = build_category_summaries(result_15, "pt_BR")[2]
    assert not design.evaluated and design.score is None
    assert design.summary_key == result_15.category("design").not_evaluated_key
    assert design.text("pt_BR") == t(design.summary_key, "pt_BR")


def test_all_passed_summary():
    category = CategoryScore(
        category="estrutura",
        evaluated=True,
        score=100,
        criteria=[_criterion("a", 10, 10), _criterion("b", 5, 5)],
    )
    summary = summarize_category(category, 30, "pt_BR")
    assert summary.top_gap is None
    assert summary.text("pt_BR") == "2 de 2 critérios cumpridos"


def test_gap_is_the_criterion_that_lost_most_points_and_first_on_ties():
    criteria = [
        _criterion("a", 10, 10),
        _criterion("b", 0, 10),  # perdeu 10
        _criterion("c", 5, 20),  # perdeu 15: o maior
        _criterion("d", 5, 20),  # perdeu 15: empate, fica o primeiro (c)
    ]
    category = CategoryScore(category="estrutura", evaluated=True, score=50, criteria=criteria)
    summary = summarize_category(category, 30, "pt_BR")
    assert summary.top_gap is not None and summary.top_gap.id == "c"
    assert (summary.passed, summary.partial, summary.failed, summary.total) == (1, 2, 1, 4)
    assert summary.text("pt_BR").startswith("1 de 4 critérios cumpridos. A melhorar: ")


# --- Linhas de requisito ---


def test_rows_keep_requirement_order_and_carry_verdict_data(result_15):
    rows = build_requirement_rows(result_15, "pt_BR")
    assert [r.id for r in rows] == [f"R{i}" for i in range(1, 16)]
    r4 = rows[3]
    assert (r4.status, r4.importance, r4.deduction_type) == ("parcial", "obrigatorio", "termo_relacionado")
    assert r4.evidence == ["Planilhas com tabelas dinâmicas no Excel para a equipe financeira."]
    assert rows[7].uncertain and not rows[0].uncertain


def test_short_justification_is_the_first_sentence(result_15):
    rows = {r.id: r for r in build_requirement_rows(result_15, "pt_BR")}
    assert (
        rows["R4"].short_justification
        == "O currículo mostra tabelas dinâmicas, uma das duas habilidades pedidas."
    )
    assert rows["R4"].justification.endswith("parcialmente atendido.")


def test_no_evidence_rows_use_the_fixed_sentence(result_15):
    rows = {r.id: r for r in build_requirement_rows(result_15, "pt_BR")}
    for rid in ("R11", "R12", "R13", "R15"):
        assert rows[rid].deduction_type == "sem_evidencia"
        assert rows[rid].short_justification == t("result.no_evidence", "pt_BR")


def test_short_justification_is_never_empty(result_15):
    assert all(r.short_justification for r in build_requirement_rows(result_15, "pt_BR"))


def test_first_sentence_cuts_long_text_with_ellipsis():
    assert first_sentence("Uma frase. Outra frase.") == "Uma frase."
    assert first_sentence("Pergunta? Resposta.") == "Pergunta?"
    long = "palavra " * 60
    cut = first_sentence(long)
    assert len(cut) <= SHORT_MAX and cut.endswith("…")
    assert first_sentence("") == ""


def test_rows_use_translations_outside_portuguese(result_15):
    translations = {"R1.text": "[EN] Degree", "R1.justification": "[EN] First. Second."}
    row = build_requirement_rows(result_15, "en", translations)[0]
    assert row.text == "[EN] Degree"
    assert row.justification == "[EN] First. Second."
    assert row.short_justification == "[EN] First."
    pt_row = build_requirement_rows(result_15, "pt_BR", translations)[0]
    assert not pt_row.text.startswith("[EN]")


def test_requirement_without_verdict_is_skipped(result_15):
    partial = result_15.model_copy(update={"verdicts": result_15.verdicts[:-1]})
    assert [r.id for r in build_requirement_rows(partial, "pt_BR")][-1] == "R14"


# --- Contagens ---


def test_status_counts(result_15):
    counts = count_statuses(build_requirement_rows(result_15, "pt_BR"))
    assert (counts.all, counts.atendido, counts.parcial, counts.nao_atendido) == (15, 7, 4, 4)
