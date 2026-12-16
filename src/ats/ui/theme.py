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

/* Cabeçalho */
.ats-hero {{ margin-bottom: 0.75rem; }}
.ats-hero h1 {{ margin: 0; font-size: 1.9rem; font-weight: 600; }}
.ats-hero p {{ margin: 0.15rem 0 0 0; color: var(--ink-muted); }}

/* Cartões e textos de apoio */
.ats-card {{
  background: var(--surface);
  border: 1px solid var(--line);
  border-radius: 6px;
  padding: 0.9rem 1.1rem;
  margin: 0.5rem 0;
}}
.ats-card h4 {{ margin: 0 0 0.4rem 0; font-size: 1.05rem; }}
.ats-quote {{
  border-left: 3px solid var(--line-strong);
  background: var(--surface-alt);
  padding: 0.35rem 0.75rem;
  margin: 0.35rem 0;
}}
.ats-badge {{
  display: inline-block; border-radius: 3px; padding: 0.05rem 0.5rem; margin-right: 0.35rem;
  font-size: 0.8rem; font-weight: 600; border: 1px solid var(--line-strong); color: var(--ink);
  background: var(--surface);
}}
.ats-badge.status-atendido {{ background: var(--ink); color: var(--surface); border-color: var(--ink); }}
.ats-badge.status-parcial {{ border: 1px solid var(--ink); }}
.ats-badge.status-nao_atendido {{ border: 1px dashed var(--ink); }}
.ats-note {{ font-size: 0.9rem; color: var(--ink-muted); }}

/* Destaque da pontuação */
.ats-overall {{ text-align: left; }}
.ats-overall .ats-score, .ats-score {{
  font-family: var(--font-display); font-size: 2.6rem; font-weight: 600; color: var(--ink); line-height: 1.1;
}}

/* Barra de pontuação segmentada (escala de dados: uma só matiz) */
.ats-bar-wrap {{ margin: 0.4rem 0; }}
.ats-bar-head {{ display: flex; justify-content: space-between; align-items: baseline; gap: 0.5rem; }}
.ats-bar-label {{ font-weight: 600; color: var(--ink); }}
.ats-bar-value {{ font-family: var(--font-display); font-size: 1.3rem; font-weight: 600; color: var(--ink); }}
.ats-bar {{ display: flex; gap: 2px; margin: 0.25rem 0; }}
.ats-seg {{ flex: 1 1 0; min-width: 0; height: 10px; border-radius: 2px; background: var(--bar-track); }}

/* Seletor de idioma */
[class*="st-key-lang_"] button p {{ font-weight: 600; }}
.ats-flag-wrap {{ display: flex; justify-content: center; align-items: flex-end; min-height: 22px; }}
.ats-flag {{ display: block; width: 28px; height: 19px; border-radius: 2px; border: 1px solid var(--line); }}

/* Painel-resumo: grade com quatro cartões da mesma altura */
.ats-summary {{
  display: grid; grid-template-columns: 1.3fr 1fr 1fr 1fr; gap: 0.75rem; align-items: stretch;
  margin: 0.25rem 0 0.5rem;
}}
.ats-summary-card {{
  height: 100%;
  box-sizing: border-box;
  background: var(--surface);
  border: 1px solid var(--line);
  border-radius: 6px;
  padding: 0.85rem 1rem 0.9rem;
}}
.ats-summary-head {{ display: flex; justify-content: space-between; align-items: baseline; gap: 0.5rem; }}
.ats-summary-name {{ font-weight: 600; font-size: 0.95rem; color: var(--ink); }}
.ats-summary-weight {{ font-size: 0.8rem; color: var(--ink-muted); }}
.ats-category-score {{
  font-family: var(--font-display); font-size: 1.7rem; font-weight: 600; line-height: 1.2; color: var(--ink);
}}
.ats-summary-line {{ margin: 0.35rem 0 0 0; font-size: 0.875rem; line-height: 1.4; color: var(--ink-muted); }}

/* Abas */
[data-baseweb="tab-list"] {{ border-bottom: 1px solid var(--line); }}
[data-baseweb="tab"] p {{ font-weight: 600; }}

/* Linhas de requisito (elemento details) */
.ats-rows {{ border-top: 1px solid var(--line); }}
.ats-row {{ border-bottom: 1px solid var(--line); background: var(--surface); }}
.ats-row > summary {{
  list-style: none; cursor: pointer;
  display: grid; grid-template-columns: 1rem 11rem 6rem minmax(0, 1.3fr) minmax(0, 2fr);
  align-items: baseline; gap: 0.75rem; padding: 0.55rem 0.75rem;
}}
.ats-row > summary::-webkit-details-marker {{ display: none; }}
.ats-row > summary::before {{ content: "▸"; color: var(--ink-muted); }}
.ats-row[open] > summary::before {{ content: "▾"; }}
.ats-row > summary:hover {{ background: var(--surface-alt); }}
.ats-row-status {{ justify-self: start; white-space: nowrap; }}
.ats-row-kind {{ font-size: 0.85rem; color: var(--ink-muted); }}
.ats-row-text {{ font-weight: 600; }}
.ats-row-short {{
  font-size: 0.9rem; color: var(--ink-muted);
  display: -webkit-box; -webkit-line-clamp: 2; -webkit-box-orient: vertical; overflow: hidden;
}}
.ats-row[open] .ats-row-short {{ -webkit-line-clamp: unset; }}
.ats-row-body {{ padding: 0.1rem 0.75rem 0.8rem 2.5rem; background: var(--surface); }}
.ats-row-body p {{ margin: 0.3rem 0; }}
.ats-row-label {{ font-size: 0.85rem; font-weight: 600; color: var(--ink-muted); }}

@media (max-width: 900px) {{
  .ats-summary {{ grid-template-columns: 1fr 1fr; }}
}}
@media (max-width: 640px) {{
  .ats-summary {{ grid-template-columns: 1fr; }}
  .ats-hero h1 {{ font-size: 1.5rem; }}
  .ats-score {{ font-size: 2.1rem; }}
  .block-container {{ padding-left: 1rem; padding-right: 1rem; }}
  .ats-row > summary {{ grid-template-columns: 1rem auto 1fr; row-gap: 0.25rem; }}
  .ats-row-text, .ats-row-short {{ grid-column: 2 / -1; }}
  .ats-row-body {{ padding-left: 1.5rem; }}
}}
""".strip()


def inject_base_css() -> None:
    """Injeta o CSS do tema. Chamar uma vez por execução do script."""
    import streamlit as st

    st.markdown(f"<style>{build_css()}</style>", unsafe_allow_html=True)
