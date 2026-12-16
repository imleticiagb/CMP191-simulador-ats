# Implementation Plan: Redesign da Interface (sóbria, condensada e intuitiva)

**Branch**: `002-redesign-interface` | **Date**: 2026-12-16 | **Spec**: [spec.md](spec.md)

**Input**: Feature specification from `/specs/002-redesign-interface/spec.md`

## Summary

Trocar a identidade rosa e roxo, fofa e em coluna estreita por uma interface sóbria (creme, carvão,
cinzas quentes e acento azul petróleo), com tipografia Inter + Source Serif 4, sem decoração, e
reorganizar o resultado para caber na largura da tela: um painel-resumo com a nota geral e as três
categorias lado a lado (cada uma com uma linha curta que explica a nota), seguido de abas
(Requisitos, Categorias, Como melhorar, Como calculamos). Os requisitos viram linhas compactas
`<details>` com status, tipo e justificativa resumida, filtráveis por status. A tela de entrada põe
vaga e currículo lado a lado, com indicador de etapas e um único botão principal. A análise, a nota,
os idiomas e a privacidade da 001 não mudam: o redesign só acrescenta modelos de apresentação
calculados a partir do resultado já existente.

## Technical Context

**Language/Version**: Python 3.11+ (verificado em 3.14)

**Primary Dependencies**: `streamlit` 1.64 (`layout="wide"`, `st.tabs`, `st.columns`,
`st.segmented_control`, `st.empty`), `pydantic` 2.x. Sem dependências novas de execução.
Desenvolvimento: `pytest`, `fonttools` (já existentes)

**Storage**: N/A (igual à 001: só `st.session_state`; entra a chave `req_filter`)

**Testing**: `pytest`; `streamlit.testing.v1.AppTest` para estrutura de tela; funções puras de HTML
testadas como texto; medidas de pixels feitas no navegador pelo roteiro do [quickstart](quickstart.md)
(research R12)

**Target Platform**: app web local em navegador moderno de desktop e celular (360 px a telas largas)

**Project Type**: web app em um único projeto Streamlit

**Performance Goals**: abrir ou fechar uma linha de requisito sem rodar o script de novo (instantâneo);
trocar filtro ou idioma já traduzido em menos de 1 s; análise sem mudança de tempo em relação à 001

**Constraints**: nenhuma mudança em notas, status ou justificativas (FR-023); cores só dos tokens e
contraste WCAG 2.1 AA; no máximo duas famílias de fonte com licença OFL; todos os textos novos nos
três idiomas; baixar as fontes exige confirmação da pessoa usuária (research R8)

**Scale/Scope**: 2 telas (entrada e resultado) + cabeçalho; cerca de 8 arquivos de interface
alterados ou criados, 1 removido; cerca de 30 chaves de texto novas por idioma

## Constitution Check

*GATE: Must pass before Phase 0 research. Re-check after Phase 1 design.*

Constituição v2.0.0.

| Princípio / regra | Situação antes do design | Depois do design (Fase 1) |
|---|---|---|
| I. Transparência Algorítmica | ✅ Nenhuma regra de nota muda; "Como calculamos" continua no resultado | ✅ Linhas curtas das categorias e resumos dos requisitos são derivados por regra fixa, sem chamada ao modelo (research R4, R5); aba "Como calculamos" e "Categorias" mantêm regras e pesos |
| II. Explicabilidade por Dedução Lógica | ✅ Status, evidência, dedução e sem evidência continuam por requisito | ✅ Linha compacta mostra status e resumo; corpo expandido mostra evidência, dedução, certeza e justificativa completa; sem evidência aparece já no resumo |
| III. Identidade Visual Sóbria e Profissional | ✅ Spec pede neutros + um acento e tokens centrais | ✅ Paleta com contrastes conferidos (research R6); barra em uma só matiz como exceção 1; bandeiras como exceção 2; status por ícone, rótulo e forma (R7); teste de tokens reescrito (R13) |
| IV. Clareza, Densidade e Intuitividade | ✅ Spec pede painel, abas e fluxo claro, sem decoração | ✅ Painel cabe em 1366×768; abas com contagens; filtro; indicador de etapas; um botão principal; `hearts.py` removido; tom revisado |
| Restrições: idiomas | ✅ | ✅ Chaves novas nos três idiomas; teste de chaves idênticas mantido |
| Restrições: licença de fontes | ✅ | ✅ Inter e Source Serif 4 (OFL); Tropi Land (licença de uso pessoal) sai do projeto |
| Restrições: acessibilidade | ✅ | ✅ Controles nativos, `<details>`, `aria-current`, foco visível (contrato, seção Acessibilidade) |
| Restrições: responsividade | ✅ | ✅ Colunas empilham; cartões mantêm nota e linha curta juntas; linhas em duas faixas no celular |
| Restrições: justificativas no resultado principal | ✅ | ✅ Linha curta em cada cartão e resumo em cada requisito, sem rolagem longa |
| Fluxo: spec declara Princípios I e II | ✅ Seção "Conformidade com a Constituição" da spec | ✅ |
| Fluxo: testes de correspondência | ✅ Não mudam | ✅ |

**Resultado**: nenhum desvio; Complexity Tracking vazio.

## Project Structure

### Documentation (this feature)

```text
specs/002-redesign-interface/
├── plan.md              # este arquivo
├── research.md          # Fase 0: decisões R1 a R13
├── data-model.md        # Fase 1: modelos de apresentação, tokens, chaves de texto
├── quickstart.md        # Fase 1: roteiro de validação e medidas de tela
├── contracts/
│   └── ui-contract.md   # Fase 1: layout, componentes, tema e acessibilidade
├── checklists/
│   └── requirements.md  # qualidade da spec
└── tasks.md             # Fase 2 (/speckit-tasks; não criado aqui)
```

### Source Code (repository root)

```text
app.py                                  # layout wide; cabeçalho com etapas; entrada em 2 colunas; erros por campo
.streamlit/config.toml                  # regerado por scripts/sync_theme.py (tema neutro, fontes novas)
scripts/sync_theme.py                   # passa a escrever base, borderColor e baseRadius
static/fonts/
├── Inter*.ttf, Inter-OFL.txt           # novo
├── SourceSerif4*.ttf, SourceSerif4-OFL.txt  # novo
└── TropiLand-Demo.ttf, Lora*           # removidos
src/ats/ui/
├── tokens.py                           # reescrito: neutros, acento, barra, pares de contraste
├── theme.py                            # reescrito: CSS sóbrio, foco visível, linhas, painel, etapas
├── view_models.py                      # novo: CategorySummary, RequirementRow, StatusCounts, Step
└── components/
    ├── header.py                       # novo: nome, indicador de etapas, idioma, Nova análise
    ├── steps.py                        # novo: HTML do indicador de etapas (função pura)
    ├── language_picker.py              # passa a usar st.segmented_control
    ├── score_bar.py                    # só troca a escala de cores
    ├── summary_panel.py                # novo: painel com nota geral + 3 cartões
    ├── requirement_row.py              # novo: <details> compacto (substitui requirement_card.py)
    ├── result_view.py                  # reescrito: painel + abas + filtro
    ├── requirement_card.py             # removido
    └── hearts.py                       # removido
src/ats/i18n/{pt_BR,en,es}.json          # chaves novas; tom revisado
tests/
├── unit/test_theme_tokens.py           # regra de neutros + acento; contrastes
├── unit/test_view_models.py            # novo
├── unit/test_requirement_row.py        # novo
├── unit/test_steps.py                  # novo
├── unit/test_no_decoration.py          # novo (substitui test_hearts.py)
├── unit/test_font_coverage.py          # Inter e Source Serif 4
├── unit/test_streamlit_config.py       # novo [theme]
├── unit/test_score_bar.py              # nova escala
└── ui/*.py                             # estrutura: painel, abas, filtro, etapas, colunas de entrada
```

**Structure Decision**: mantém o projeto único da 001 (`app.py` + `src/ats/`). A lógica de análise
(`src/ats/analysis`, `src/ats/domain`, `src/ats/ingest`) não é tocada. Toda a mudança fica em
`src/ats/ui`, `app.py`, tema, fontes, textos e testes de interface. Os modelos de apresentação ficam
num módulo separado (`view_models.py`) para serem testados sem Streamlit.

## Ordem sugerida (insumo para /speckit-tasks)

1. **Base visual (US3)**: tokens, tema, `config.toml`, fontes, remoção de corações e Tropi Land,
   testes de tokens e fontes. Bloqueia o resto, porque todo componente usa os tokens.
2. **Resultado condensado (US1, MVP)**: `view_models.py`, `summary_panel.py`, `requirement_row.py`,
   abas e filtro em `result_view.py`, textos novos, testes. Passo 0 do quickstart antes de começar.
3. **Entrada e fluxo (US2)**: cabeçalho, indicador de etapas, entrada em duas colunas, controle de
   modo, contadores, erros por campo.
4. **Polimento**: revisão de tom dos textos, telas estreitas, teclado, medidas V1 a V5 do quickstart.

## Complexity Tracking

Nenhum desvio da constituição a justificar.
