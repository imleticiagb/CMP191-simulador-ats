# Data Model: Redesign da Interface

**Feature**: [spec.md](spec.md) | **Data**: 2026-12-16

Esta feature **não muda** as entidades de domínio da 001
([data-model da 001](../001-simulador-analise-curriculo/data-model.md), `src/ats/domain/models.py`):
`AnalysisResult`, `Requirement`, `Verdict`, `CategoryScore`, `CriterionResult`, `Hint` e
`TranslationBundle` continuam iguais. O que entra são **modelos de apresentação**: estruturas
calculadas a partir do resultado, sem nenhuma chamada ao modelo de IA, só para a tela. Nada é
persistido.

## Modelos de apresentação (novo módulo `src/ats/ui/view_models.py`)

### CategorySummary

O que o cartão de uma categoria mostra no painel-resumo (FR-001, FR-002).

| Campo | Tipo | Origem / regra |
|---|---|---|
| `category` | `CategoryName` | `CategoryScore.category` |
| `evaluated` | `bool` | `CategoryScore.evaluated` |
| `score` | `int \| None` | `CategoryScore.score` |
| `weight_pct` | `int \| None` | peso usado no cálculo, em %, de `weights_for` |
| `passed` | `int` | critérios com `points_earned >= points_max` |
| `partial` | `int` | critérios com `0 < points_earned < points_max` |
| `failed` | `int` | critérios com `points_earned == 0` e `points_max > 0` |
| `total` | `int` | `len(criteria)` |
| `top_gap` | `CriterionResult \| None` | critério não cumprido com maior `points_max - points_earned`; empate pela ordem original; `None` se todos cumpridos |
| `summary_key` | `str` | chave de texto da linha curta (ver regras) |
| `summary_params` | `dict` | parâmetros da linha curta |

**Regras da linha curta** (R5):

- Não avaliada: `summary_key = category.not_evaluated_key` (motivo já existente).
- Conteúdo: `summary.content` → "{met} atendidos, {partial} parciais, {unmet} não atendidos", contando
  os critérios de requisito.
- Estrutura e Design, todos cumpridos: `summary.all_passed` → "{passed} de {total} critérios
  cumpridos".
- Estrutura e Design com falha: `summary.with_gap` → "{passed} de {total} critérios cumpridos. A
  melhorar: {gap}", em que `{gap}` é o texto do `top_gap` (`explain_criterion`).

### RequirementRow

Uma linha compacta da aba Requisitos (FR-004, FR-005).

| Campo | Tipo | Origem / regra |
|---|---|---|
| `id` | `str` | `Requirement.id` |
| `status` | `Status` | `Verdict.status` |
| `importance` | `Importance` | `Requirement.importance` |
| `text` | `str` | texto do requisito, traduzido se houver (`{id}.text`) |
| `short_justification` | `str` | primeira frase da justificativa (até 160 caracteres, com "…" se cortada); para `sem_evidencia`, o texto de `result.no_evidence` |
| `justification` | `str` | justificativa completa, traduzida se houver (`{id}.justification`) |
| `evidence` | `list[str]` | `Verdict.evidence` (0 a 3 trechos) |
| `deduction_type` | `DeductionType` | `Verdict.deduction_type` |
| `certainty` | `Certainty` | `Verdict.certainty` |
| `uncertain` | `bool` | `certainty == "baixa"` |

**Ordem**: a ordem dos requisitos na vaga (`R1`, `R2`, ...), igual à 001. O filtro não reordena.

**Validação**: um requisito sem `Verdict` não gera linha (igual à 001). `short_justification` nunca é
vazio: se a justificativa vier vazia, usa-se o rótulo do status.

### StatusCounts

Contagens para o filtro e para o rótulo da aba (FR-006).

| Campo | Tipo | Regra |
|---|---|---|
| `all` | `int` | número de linhas |
| `atendido` | `int` | linhas com esse status |
| `parcial` | `int` | idem |
| `nao_atendido` | `int` | idem |

### Step

Etapa do indicador (FR-009).

| Valor | Quando |
|---|---|
| `informar` | `stage == "input"` e nenhuma análise rodando |
| `analisar` | durante `run_analysis` (redesenhado num `st.empty()`) |
| `resultado` | `stage == "result"` |

## Estado da sessão (alterações em `st.session_state`)

Todo o estado da 001 continua. Entra uma chave:

| Chave | Tipo | Padrão | Regra |
|---|---|---|---|
| `req_filter` | `"all" \| Status` | `"all"` | volta a `"all"` em `reset_analysis`; sobrevive à troca de idioma |

O modo do currículo (`active_input`) e o idioma (`ui_language`) passam a ser controlados por
`st.segmented_control`, mas guardam os mesmos valores de hoje (`pasted`/`pdf`, `pt_BR`/`en`/`es`).

## Tokens de identidade (`src/ats/ui/tokens.py`, reescrito)

Fonte única de cores e fontes (Princípio III). Valores em [research R6](research.md#r6-paleta) e
[R8](research.md#r8-tipografia).

| Grupo | Tokens |
|---|---|
| Neutros | `PAPER`, `SURFACE`, `SURFACE_ALT`, `LINE`, `LINE_STRONG`, `INK`, `INK_MUTED` |
| Acento | `ACCENT`, `ACCENT_SOFT` |
| Barra (exceção 1) | `BAR_LIGHT`, `BAR_DEEP`, `BAR_TRACK`, `bar_segment_colors()` |
| Fontes | `FONT_DISPLAY` (Source Serif 4 + alternativas), `FONT_BODY` (Inter + alternativas) |
| Verificação | `IDENTITY_COLORS`, `allowed_colors()`, `contrast_ratio()`, `TEXT_BACKGROUND_PAIRS`, `NON_TEXT_PAIRS` |

**Validação**: todo par em `TEXT_BACKGROUND_PAIRS` ≥ 4,5:1; todo par em `NON_TEXT_PAIRS` (bordas de
controles, segmentos da barra contra o trilho e o fundo) ≥ 3:1; cores de `IDENTITY_COLORS` fora do
acento têm saturação baixa (neutras).

## Textos novos (i18n)

Chaves novas nos três idiomas (`pt_BR.json`, `en.json`, `es.json`), seguindo a FR-033 da 001:

| Área | Chaves |
|---|---|
| Etapas | `step.informar`, `step.analisar`, `step.resultado`, `step.label` |
| Abas | `tab.requirements`, `tab.categories`, `tab.hints`, `tab.rules` (com `{count}` onde houver) |
| Filtro | `filter.label`, `filter.all`, `filter.atendido`, `filter.parcial`, `filter.nao_atendido`, `filter.empty` |
| Resumo | `summary.content`, `summary.all_passed`, `summary.with_gap`, `summary.weight` |
| Entrada | `input.counter`, `input.limits.job`, `input.limits.resume`, `input.job.step`, `input.resume.step` |
| Linha | `row.expand_hint`, `row.details` |

Textos existentes com tom "fofo" (por exemplo, exclamações em `result.hints_none`) são revistos para
o tom profissional e direto (FR-020), sem mudar o significado.
