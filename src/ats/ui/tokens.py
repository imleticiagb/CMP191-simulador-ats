"""Fonte única de cores e fontes (Princípio III, constituição 2.0.0).

Nenhuma cor hexadecimal pode aparecer fora deste arquivo. As cores de identidade são neutros quentes
(creme, carvão, cinzas) e um único acento sóbrio, azul petróleo. `BAR_*` é a escala de dados da barra de
pontuação (exceção 1 do Princípio III), na mesma matiz do acento, e nunca é usada em outro elemento. As
bandeiras do seletor de idioma são imagens (exceção 2).
"""

from __future__ import annotations

# --- Neutros ---
PAPER = "#FAF7F0"  # fundo da página (creme)
SURFACE = "#FFFFFF"  # cartões e campos
SURFACE_ALT = "#F2EEE5"  # faixas, aba ativa, linhas alternadas
LINE = "#E3DDD2"  # divisórias (não carregam informação)
LINE_STRONG = "#8C857A"  # borda de campos e controles (contraste ≥ 3:1)
INK = "#1C1B19"  # texto principal (carvão quente)
INK_MUTED = "#5C574F"  # texto secundário

# --- Acento (ação principal, foco, seleção) ---
ACCENT = "#1F4E5A"  # azul petróleo
ACCENT_SOFT = "#E3ECEE"

# --- Escala de dados da barra de pontuação: mesma matiz do acento, do claro ao escuro ---
BAR_LIGHT = "#5F8A95"
BAR_DEEP = "#1F4E5A"
BAR_TRACK = "#EAE5DA"  # segmentos vazios

# --- Fontes (licença SIL OFL), com alternativas do sistema ---
FONT_DISPLAY_NAME = "Source Serif 4"
FONT_BODY_NAME = "Inter"
FONT_DISPLAY = '"Source Serif 4", Georgia, "Times New Roman", serif'
FONT_BODY = 'Inter, system-ui, "Segoe UI", Roboto, Arial, sans-serif'

BAR_SEGMENTS = 20


def hex_to_rgb(color: str) -> tuple[int, int, int]:
    color = color.lstrip("#")
    return int(color[0:2], 16), int(color[2:4], 16), int(color[4:6], 16)


def rgb_to_hex(rgb: tuple[float, float, float]) -> str:
    r, g, b = (max(0, min(255, round(c))) for c in rgb)
    return f"#{r:02X}{g:02X}{b:02X}"


def lerp_color(start: str, end: str, t: float) -> str:
    a, b = hex_to_rgb(start), hex_to_rgb(end)
    return rgb_to_hex(tuple(a[i] + (b[i] - a[i]) * t for i in range(3)))  # type: ignore[arg-type]


def bar_segment_colors(n: int = BAR_SEGMENTS) -> list[str]:
    """Cor de cada segmento da barra, do tom claro (primeiro) ao escuro (último)."""
    return [lerp_color(BAR_LIGHT, BAR_DEEP, i / (n - 1)) for i in range(n)]


IDENTITY_COLORS = {
    "paper": PAPER,
    "surface": SURFACE,
    "surface_alt": SURFACE_ALT,
    "line": LINE,
    "line_strong": LINE_STRONG,
    "ink": INK,
    "ink_muted": INK_MUTED,
    "accent": ACCENT,
    "accent_soft": ACCENT_SOFT,
}


def allowed_colors() -> set[str]:
    """Todas as cores que podem aparecer no CSS e no HTML gerados (em maiúsculas)."""
    colors = set(IDENTITY_COLORS.values()) | {BAR_LIGHT, BAR_DEEP, BAR_TRACK} | set(bar_segment_colors())
    return {c.upper() for c in colors}


def _luminance(color: str) -> float:
    def channel(v: int) -> float:
        s = v / 255
        return s / 12.92 if s <= 0.03928 else ((s + 0.055) / 1.055) ** 2.4

    r, g, b = (channel(v) for v in hex_to_rgb(color))
    return 0.2126 * r + 0.7152 * g + 0.0722 * b


def contrast_ratio(foreground: str, background: str) -> float:
    """Razão de contraste WCAG entre duas cores."""
    a, b = _luminance(foreground), _luminance(background)
    lighter, darker = max(a, b), min(a, b)
    return (lighter + 0.05) / (darker + 0.05)


# Pares de texto e fundo usados na interface (WCAG 2.1 AA: mínimo de 4,5:1)
TEXT_BACKGROUND_PAIRS = [
    (INK, PAPER),
    (INK, SURFACE),
    (INK, SURFACE_ALT),
    (INK, ACCENT_SOFT),
    (INK_MUTED, PAPER),
    (INK_MUTED, SURFACE),
    (INK_MUTED, SURFACE_ALT),
    (SURFACE, ACCENT),
    (SURFACE, INK),
    (ACCENT, PAPER),
    (ACCENT, SURFACE),
    (ACCENT, ACCENT_SOFT),
]

# Bordas de controles, contorno de foco e segmentos da barra (WCAG 2.1 AA: mínimo de 3:1)
NON_TEXT_PAIRS = [
    (LINE_STRONG, PAPER),
    (LINE_STRONG, SURFACE),
    (ACCENT, PAPER),
    (BAR_LIGHT, PAPER),
    (BAR_LIGHT, SURFACE),
    (BAR_LIGHT, BAR_TRACK),
]
