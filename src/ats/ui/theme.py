"""CSS do tema sóbrio, gerado só a partir dos tokens (Princípio III). Injetado em cada página."""

from __future__ import annotations

from ats.ui import tokens as tk

FONT_URLS = {
    tk.FONT_DISPLAY_NAME: "app/static/fonts/SourceSerif4.ttf",
    tk.FONT_BODY_NAME: "app/static/fonts/Inter.ttf",
}


def _font_faces() -> str:
    return "\n".join(
        f'@font-face {{ font-family: "{name}"; src: url("{url}") format("truetype"); '
        f"font-weight: 200 900; font-display: swap; }}"
        for name, url in FONT_URLS.items()
    )


def _root_variables() -> str:
    lines = [f"  --{name.replace('_', '-')}: {value};" for name, value in tk.IDENTITY_COLORS.items()]
    lines += [f"  --bar-track: {tk.BAR_TRACK};"]
    lines += [f"  --font-display: {tk.FONT_DISPLAY};", f"  --font-body: {tk.FONT_BODY};"]
    return ":root {\n" + "\n".join(lines) + "\n}"


def build_css() -> str:
    return f"""
{_font_faces()}
{_root_variables()}

/* Base */
.stApp {{ background: var(--paper); color: var(--ink); font-family: var(--font-body); }}
.stApp p, .stApp li, .stApp label, .stApp textarea, .stApp input,
[data-testid="stMarkdownContainer"] {{ font-family: var(--font-body); }}
h1, h2, h3, h4, h1 *, h2 *, h3 *, h4 *, .ats-display, .ats-display *, [data-testid="stHeading"] {{
  font-family: var(--font-display) !important;
  color: var(--ink);
  letter-spacing: 0;
}}
[data-testid="stHeaderActionElements"] {{ display: none; }}
.block-container {{ max-width: 1200px; padding-top: 3rem; padding-bottom: 2rem; }}

/* Botões e campos: cantos discretos */
[data-testid^="stBaseButton"] {{ border-radius: 4px; font-weight: 600; }}
[data-testid="stBaseButton-primary"] {{
  background: var(--accent); color: var(--surface); border: 1px solid var(--accent);
}}
[data-testid="stBaseButton-secondary"] {{
  background: var(--surface); color: var(--ink); border: 1px solid var(--line-strong);
}}
textarea, input {{
  border-radius: 4px !important;
  background: var(--surface) !important;
  color: var(--ink) !important;
}}

/* Foco sempre visível (FR-022) */
button:focus-visible, [role="tab"]:focus-visible, summary:focus-visible,
textarea:focus-visible, input:focus-visible, [role="radio"]:focus-visible, a:focus-visible {{
  outline: 2px solid var(--accent) !important;
  outline-offset: 2px;
}}

/* Cabeçalho: nome do app e idiomas numa linha */
.st-key-ats_header {{ flex-wrap: nowrap !important; gap: 0.5rem; }}
.ats-title {{
  font-family: var(--font-display); font-size: 1.75rem; font-weight: 600; line-height: 1.2; color: var(--ink);
}}
.ats-subtitle {{ margin: -0.5rem 0 0.75rem 0; color: var(--ink-muted); }}
[class*="st-key-lang_"] button {{ padding: 0 0.35rem; min-height: 2rem; color: var(--ink); }}
[class*="st-key-lang_"] button p {{ font-weight: 500; letter-spacing: 0.04em; }}

/* Textos de apoio */
.ats-quote {{
  border-left: 2px solid var(--line-strong);
  padding: 0.2rem 0.75rem;
  margin: 0.35rem 0;
}}
.ats-note {{ font-size: 0.9rem; color: var(--ink-muted); }}

/* Destaque da pontuação */
.ats-score {{
  font-family: var(--font-display); font-size: 2.6rem; font-weight: 600; color: var(--ink); line-height: 1.1;
}}

/* Barra de pontuação segmentada (escala de dados: uma só matiz) */
.ats-bar-wrap {{ margin: 0.4rem 0; }}
.ats-bar-head {{ display: flex; justify-content: space-between; align-items: baseline; gap: 0.5rem; }}
.ats-bar-label {{ font-weight: 600; color: var(--ink); }}
.ats-bar-value {{ font-family: var(--font-display); font-size: 1.3rem; font-weight: 600; color: var(--ink); }}
.ats-bar {{ display: flex; gap: 2px; margin: 0.25rem 0; }}
.ats-seg {{ flex: 1 1 0; min-width: 0; height: 8px; border-radius: 1px; background: var(--bar-track); }}

/* Painel-resumo editorial: números grandes, filetes e divisórias, sem cartões */
.ats-summary {{
  display: grid; grid-template-columns: 1.3fr 1fr 1fr 1fr;
  border-top: 2px solid var(--ink); border-bottom: 1px solid var(--line);
  margin: 0.25rem 0 0.75rem;
}}
.ats-summary-cell {{ padding: 0.8rem 1.25rem 0.9rem; border-left: 1px solid var(--line); }}
.ats-summary-cell:first-child {{ padding-left: 0; border-left: none; }}
.ats-summary-head {{ display: flex; justify-content: space-between; align-items: baseline; gap: 0.5rem; }}
.ats-summary-name {{ font-size: 0.8rem; font-weight: 600; text-transform: uppercase; letter-spacing: 0.06em; color: var(--ink-muted); }}
.ats-summary-weight {{ font-size: 0.8rem; color: var(--ink-muted); }}
.ats-category-score {{
  font-family: var(--font-display); font-size: 1.7rem; font-weight: 600; line-height: 1.2; color: var(--ink);
}}
.ats-summary-line {{ margin: 0.35rem 0 0 0; font-size: 0.875rem; line-height: 1.4; color: var(--ink-muted); }}

/* Abas */
[data-baseweb="tab-list"] {{ border-bottom: 1px solid var(--line); }}
[data-baseweb="tab"] p {{ font-weight: 600; }}

/* Tabela de requisitos (cada linha é um elemento details) */
.ats-rows-head, .ats-row > summary {{
  display: grid; grid-template-columns: 1rem 10rem 6.5rem minmax(0, 1.3fr) minmax(0, 2fr);
  gap: 0.75rem; padding: 0.55rem 0.5rem;
}}
.ats-rows-head {{
  border-bottom: 1px solid var(--ink);
  font-size: 0.75rem; font-weight: 600; text-transform: uppercase; letter-spacing: 0.06em; color: var(--ink-muted);
}}
.ats-row {{ border-bottom: 1px solid var(--line); }}
.ats-row > summary {{ list-style: none; cursor: pointer; align-items: baseline; }}
.ats-row > summary::-webkit-details-marker {{ display: none; }}
.ats-row > summary::before {{ content: "+"; color: var(--ink-muted); }}
.ats-row[open] > summary::before {{ content: "−"; }}
.ats-row > summary:hover {{ background: var(--surface-alt); }}
.ats-row-status {{ font-size: 0.9rem; }}
.ats-row.status-atendido .ats-row-status {{ font-weight: 700; }}
.ats-row-kind {{ font-size: 0.85rem; color: var(--ink-muted); }}
.ats-row-text {{ font-weight: 600; }}
.ats-row-short {{
  font-size: 0.9rem; color: var(--ink-muted);
  display: -webkit-box; -webkit-line-clamp: 2; -webkit-box-orient: vertical; overflow: hidden;
}}
.ats-row[open] .ats-row-short {{ -webkit-line-clamp: unset; }}
.ats-row-body {{ padding: 0.1rem 0.5rem 0.8rem 1.75rem; }}
.ats-row-body p {{ margin: 0.3rem 0; }}
.ats-row-label {{ font-size: 0.85rem; font-weight: 600; color: var(--ink-muted); }}

/* Telas médias: painel em lista */
@media (max-width: 900px) {{
  .ats-summary {{ grid-template-columns: 1fr; }}
  .ats-summary-cell {{ padding: 0.7rem 0; border-left: none; border-top: 1px solid var(--line); }}
  .ats-summary-cell:first-child {{ border-top: none; }}
  .ats-summary-cell:not(:first-child) {{
    display: grid; grid-template-columns: 1fr auto; column-gap: 1rem; align-items: baseline;
  }}
  .ats-summary-cell:not(:first-child) .ats-bar-wrap,
  .ats-summary-cell:not(:first-child) .ats-summary-line {{ grid-column: 1 / -1; }}
  .ats-summary-cell:not(:first-child) .ats-category-score {{ font-size: 1.35rem; }}
}}

/* Celular (FR-024 da feature 002) */
@media (max-width: 640px) {{
  .block-container {{ padding-left: 1rem; padding-right: 1rem; padding-top: 2.5rem; }}
  .ats-title {{ font-size: 1.3rem; }}
  .ats-subtitle {{ margin-top: -0.75rem; font-size: 0.9rem; }}
  .ats-score {{ font-size: 2.2rem; }}
  [data-baseweb="tab-list"] {{ overflow-x: auto; flex-wrap: nowrap; }}
  [data-baseweb="tab"], [role="tab"] {{ white-space: nowrap; min-height: 44px; }}
  .st-key-req_filter [data-testid="stButtonGroup"] > div {{ flex-wrap: wrap; row-gap: 0.4rem; }}
  .st-key-req_filter button {{ flex-shrink: 0; min-height: 44px; }}
  [data-testid^="stBaseButton"], [class*="st-key-lang_"] button {{ min-height: 44px; }}
  .ats-rows-head {{ display: none; }}
  .ats-row > summary {{
    grid-template-columns: 1rem auto 1fr; row-gap: 0.2rem; min-height: 44px; padding: 0.7rem 0.25rem;
  }}
  .ats-row-text, .ats-row-short {{ grid-column: 2 / -1; }}
  .ats-row-body {{ padding-left: 1.5rem; }}
}}
""".strip()


def inject_base_css() -> None:
    """Injeta o CSS do tema. Chamar uma vez por execução do script."""
    import streamlit as st

    st.markdown(f"<style>{build_css()}</style>", unsafe_allow_html=True)
