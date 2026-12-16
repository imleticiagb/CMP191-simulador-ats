"""Seletor de idioma em texto: PT, EN e ES lado a lado, sem bandeiras (FR-019 da feature 002).

Cada sigla é um botão simples (`type="tertiary"`) com o nome do idioma como dica. A sigla ativa fica em
negrito e sublinhada, por CSS gerado para a classe `st-key-lang_{código}`: a indicação não depende de cor.
"""

from __future__ import annotations

import streamlit as st

from ats.config import UI_LANGUAGES
from ats.i18n import t

SHORT = {"pt_BR": "PT", "en": "EN", "es": "ES"}


def language_name(code: str) -> str:
    """Nome do idioma escrito no próprio idioma (Português (Brasil), English, Español)."""
    return t(f"lang.{code}", code)


def active_language_css(code: str) -> str:
    selector = f".st-key-lang_{code} button"
    return (
        f"<style>{selector}, {selector} p {{ font-weight: 700 !important; "
        f"text-decoration: underline; text-underline-offset: 4px; }}</style>"
    )


def set_language(code: str) -> None:
    st.session_state["ui_language"] = code


def render_language_picker() -> None:
    current = st.session_state.get("ui_language", "pt_BR")
    st.markdown(active_language_css(current), unsafe_allow_html=True)
    with st.container(horizontal=True, horizontal_alignment="right", gap="small", width="content"):
        for code in UI_LANGUAGES:
            st.button(
                SHORT[code],
                key=f"lang_{code}",
                on_click=set_language,
                args=(code,),
                type="tertiary",
                help=language_name(code),
            )
