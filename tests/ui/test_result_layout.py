"""Resultado condensado (US1 da feature 002): painel-resumo, abas, filtro e linhas compactas."""

from __future__ import annotations

from pathlib import Path

import pytest
from streamlit.testing.v1 import AppTest

from ats.analysis.llm_client import FakeLlmClient
from ats.domain.models import ExtractionOutput, MatchOutput

APP = str(Path(__file__).parent.parent.parent / "app.py")


def _markdown(at: AppTest) -> str:
    return "\n".join(m.value for m in at.markdown)


@pytest.fixture
def result_15(read_fixture):
    at = AppTest.from_file(APP, default_timeout=60)
    at.session_state["llm_override"] = FakeLlmClient(
        extract=ExtractionOutput.model_validate_json(read_fixture("extract_15_req.json")),
        match=MatchOutput.model_validate_json(read_fixture("match_15_req.json")),
    )
    at.run()
    at.text_area(key="job_text").input(read_fixture("job_15_req.txt"))
    at.text_area(key="resume_text").input(read_fixture("resume_15_req.txt"))
    at.button(key="submit").click().run()
    assert not at.exception
    return at


def test_summary_panel_has_four_cards_before_the_tabs(result_15):
    md = _markdown(result_15)
    assert md.count('class="ats-summary-card') == 4
    first_card = md.index('class="ats-summary-card')
    first_row = md.index('<details class="ats-row')
    assert first_card < first_row, "o painel vem antes da lista de requisitos"


def test_category_cards_show_a_result_based_summary_line(result_15):
    md = _markdown(result_15)
    assert "7 atendidos, 4 parciais, 4 não atendidos" in md
    assert "critérios cumpridos" in md
    assert "Peso 70%" in md and "Peso 30%" in md
    assert "não avaliada" in md


def test_four_tabs_in_order_with_counts(result_15):
    labels = [tab.label for tab in result_15.tabs]
    assert labels[0] == "Requisitos (15)"
    assert labels[1] == "Categorias"
    assert labels[2].startswith("Como melhorar (")
    assert labels[3] == "Como calculamos"
    assert len(labels) == 4


def test_requirements_tab_has_one_details_row_per_requirement(result_15):
    md = _markdown(result_15)
    assert md.count('<details class="ats-row') == 15
    assert "Não encontramos nenhuma evidência no currículo." in md


def test_filter_shows_only_the_chosen_status_and_counts(result_15):
    control = result_15.button_group(key="req_filter")
    assert control.value == "all"
    # o Streamlit separa o ícone do início do rótulo; o texto fica com a contagem
    assert control.options == ["Todos 15", "Atendidos 7", "Parciais 4", "Não atendidos 4"]
    control.set_value("nao_atendido").run()
    md = _markdown(result_15)
    assert md.count('<details class="ats-row') == 4
    assert md.count('class="ats-row status-nao_atendido"') == 4


def test_rules_and_weights_from_001_are_still_shown(result_15):
    md = _markdown(result_15)
    assert "Conteúdo 70 e Estrutura 30" in md
    assert "média ponderada" in md


def test_new_analysis_button_comes_before_the_panel(result_15):
    assert result_15.button(key="new_analysis").label == "Nova análise"
    order = []
    for node in _walk(result_15.main):
        if getattr(node, "key", None) == "new_analysis":
            order.append("button")
        if 'class="ats-summary-card' in str(getattr(node, "value", "")):
            order.append("panel")
    assert order.index("button") < order.index("panel")


def _walk(node):
    yield node
    for child in getattr(node, "children", {}).values():
        yield from _walk(child)
