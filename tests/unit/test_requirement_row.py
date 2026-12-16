"""Linha compacta de requisito (`<details>`): resumo visível e detalhe expansível (FR-004, FR-005)."""

from __future__ import annotations

import re

from ats.i18n import t
from ats.ui.components.requirement_row import render_requirement_row, render_requirement_rows
from ats.ui.view_models import RequirementRow


def _row(**changes) -> RequirementRow:
    base = {
        "id": "R1",
        "status": "atendido",
        "importance": "obrigatorio",
        "text": "Licenciatura em curso",
        "short_justification": "Você já concluiu a licenciatura.",
        "justification": "Você já concluiu a licenciatura. Isso cumpre o requisito.",
        "evidence": ["Licenciatura em Pedagogia, concluída em 2022."],
        "deduction_type": "nivel_superior",
        "certainty": "alta",
        "uncertain": False,
    }
    base.update(changes)
    return RequirementRow(**base)


def _summary(html: str) -> str:
    return re.search(r"<summary.*?</summary>", html, re.S).group(0)


def _body(html: str) -> str:
    return html.split("</summary>", 1)[1]


def test_is_a_details_element_with_status_class():
    html = render_requirement_row(_row(status="parcial"), "pt_BR")
    assert html.startswith('<details class="ats-row status-parcial">') and html.endswith("</details>")


def test_summary_has_status_label_importance_text_and_short_justification():
    summary = _summary(render_requirement_row(_row(), "pt_BR"))
    assert f'<span class="ats-row-status">{t("status.atendido", "pt_BR")}</span>' in summary
    assert "Obrigatório" in summary
    assert "Licenciatura em curso" in summary
    assert "Você já concluiu a licenciatura." in summary
    assert "Isso cumpre o requisito." not in summary, "a justificativa completa fica no corpo"


def test_body_has_evidence_deduction_certainty_and_full_justification():
    body = _body(render_requirement_row(_row(), "pt_BR"))
    assert "“Licenciatura em Pedagogia, concluída em 2022.”" in body
    assert t("result.evidence", "pt_BR") in body
    assert t("deduction.nivel_superior", "pt_BR") in body and t("certainty.alta", "pt_BR") in body
    assert "Você já concluiu a licenciatura. Isso cumpre o requisito." in body
    assert t("result.uncertain", "pt_BR") not in body


def test_uncertain_note_only_when_uncertain():
    body = _body(render_requirement_row(_row(certainty="baixa", uncertain=True), "pt_BR"))
    assert f"<em>{t('result.uncertain', 'pt_BR')}</em>" in body


def test_no_evidence_row_says_so_in_summary_and_body():
    row = _row(
        status="nao_atendido",
        evidence=[],
        deduction_type="sem_evidencia",
        short_justification=t("result.no_evidence", "pt_BR"),
        justification="",
    )
    html = render_requirement_row(row, "pt_BR")
    assert t("result.no_evidence", "pt_BR") in _summary(html)
    assert t("result.no_evidence", "pt_BR") in _body(html)
    assert "“" not in html


def test_user_and_model_text_is_escaped():
    evil = "<script>alert(1)</script>"
    html = render_requirement_row(
        _row(text=evil, short_justification=evil, justification=evil, evidence=[evil]), "pt_BR"
    )
    assert "<script>" not in html and "&lt;script&gt;" in html


def test_labels_follow_the_language():
    html = render_requirement_row(_row(), "en")
    assert "Met" in html and "Required" in html and "Résumé excerpt" in html


def test_rows_are_joined_in_a_list_container_with_a_column_header():
    html = render_requirement_rows([_row(id="R1"), _row(id="R2")], "pt_BR")
    assert html.startswith('<div class="ats-rows">') and html.count("<details") == 2
    head = re.search(r'<div class="ats-rows-head".*?</div>', html, re.S).group(0)
    for key in ("row.head.status", "row.head.kind", "row.head.requirement", "row.head.justification"):
        assert t(key, "pt_BR") in head
    assert 'aria-hidden="true"' in head, "o cabeçalho é visual; cada linha já tem os rótulos em texto"


def test_status_has_no_icons_or_filled_badges():
    for status in ("atendido", "parcial", "nao_atendido"):
        html = render_requirement_row(_row(status=status), "pt_BR")
        assert not any(mark in html for mark in ("✔", "◐", "✖", "ats-badge", "ats-row-icon"))
