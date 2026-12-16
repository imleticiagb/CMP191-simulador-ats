"""Linha compacta de requisito, como `<details>` nativo (FR-004, FR-005 da feature 002).

O `<summary>` mostra status (só rótulo em texto, sem ícone nem selo), tipo, texto do requisito e a
justificativa resumida. O corpo mostra a evidência, o tipo de dedução, a certeza, o aviso de dedução
incerta e a justificativa completa.
`<details>` abre sem rodar o script de novo e anuncia o estado expandido a leitores de tela.
"""

from __future__ import annotations

from collections.abc import Sequence
from html import escape

from ats.i18n import t
from ats.ui.view_models import RequirementRow

HEAD_KEYS = ("row.head.status", "row.head.kind", "row.head.requirement", "row.head.justification")


def render_requirement_row(row: RequirementRow, lang: str = "pt_BR") -> str:
    """HTML da linha. Todo texto vindo do usuário ou do modelo é escapado."""
    status = row.status
    summary = (
        "<summary>"
        f'<span class="ats-row-status">{escape(t(f"status.{status}", lang))}</span>'
        f'<span class="ats-row-kind">{escape(t(f"importance.{row.importance}", lang))}</span>'
        f'<span class="ats-row-text">{escape(row.text)}</span>'
        f'<span class="ats-row-short">{escape(row.short_justification)}</span>'
        "</summary>"
    )

    body = ['<div class="ats-row-body">']
    if row.evidence:
        body.append(f'<p class="ats-row-label">{escape(t("result.evidence", lang))}</p>')
        body += [f'<div class="ats-quote">“{escape(e)}”</div>' for e in row.evidence]
    else:
        body.append(f'<p class="ats-row-label">{escape(t("result.no_evidence", lang))}</p>')
    deduction_name = escape(t(f"deduction.{row.deduction_type}", lang))
    deduction = f"{deduction_name} · {escape(t(f'certainty.{row.certainty}', lang))}"
    body.append(f'<p class="ats-note"><b>{escape(t("result.deduction", lang))}:</b> {deduction}')
    if row.uncertain:
        body.append(f" · <em>{escape(t('result.uncertain', lang))}</em>")
    body.append("</p>")
    if row.justification:
        body.append(f"<p>{escape(row.justification)}</p>")
    body.append("</div>")

    return f'<details class="ats-row status-{status}">{summary}{"".join(body)}</details>'


def render_rows_head(lang: str = "pt_BR") -> str:
    """Cabeçalho visual das colunas. Fica oculto a leitores de tela: cada linha já traz os rótulos."""
    cells = "".join(f"<span>{escape(t(key, lang))}</span>" for key in HEAD_KEYS)
    return f'<div class="ats-rows-head" aria-hidden="true"><span></span>{cells}</div>'


def render_requirement_rows(rows: Sequence[RequirementRow], lang: str = "pt_BR") -> str:
    body = "".join(render_requirement_row(r, lang) for r in rows)
    return f'<div class="ats-rows">{render_rows_head(lang)}{body}</div>'
