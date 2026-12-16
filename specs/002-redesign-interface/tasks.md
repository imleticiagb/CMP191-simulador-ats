---

description: "Lista de tarefas para o redesign da interface do Simulador de ATS"
---

# Tasks: Redesign da Interface (sóbria, condensada e intuitiva)

**Input**: documentos de design em `/specs/002-redesign-interface/`

**Prerequisites**: [plan.md](plan.md), [spec.md](spec.md), [research.md](research.md), [data-model.md](data-model.md), [contracts/ui-contract.md](contracts/ui-contract.md), [quickstart.md](quickstart.md)

**Tests**: incluídos. A constituição 2.0.0 exige que toda mudança de interface seja conferida contra os Princípios III e IV, e o plano (research R13) lista os testes que mudam. Em cada história, escreva ou ajuste os testes primeiro e confirme que falham.

**Organization**: tarefas agrupadas por história de usuário (US1 = P1 resultado condensado; US2 = P2 entrada e fluxo; US3 = P3 identidade sóbria). Como todo componente depende dos tokens novos, a base da identidade visual fica na fase Foundational; a US3 aplica e verifica o restante (tom, ausência de decoração, contraste em todas as telas).

## Format: `[ID] [P?] [Story] Description`

- **[P]**: pode rodar em paralelo (arquivos diferentes, sem dependência de tarefa incompleta)
- **[Story]**: história a que a tarefa pertence (US1 a US3)
- Todas as descrições trazem o caminho do arquivo

## Path Conventions

Projeto único: `app.py`, `src/ats/` e `tests/` na raiz. **Não alterar** `src/ats/analysis/`, `src/ats/domain/` nem `src/ats/ingest/` (FR-023). Toda mudança fica em `app.py`, `src/ats/ui/`, `src/ats/i18n/`, `.streamlit/`, `scripts/sync_theme.py`, `static/fonts/` e `tests/`.

## Notas de escopo

- Constituição v2.0.0; spec 002 substitui, na 001, a US4, FR-017 (cor), FR-018 e FR-025 (tom), FR-021 a FR-024, FR-026, SC-007, SC-008, SC-013 e o contrato de UI.
- Chaves de widget que os testes da 001 usam e continuam: `job_text`, `resume_text`, `submit`, `new_analysis`, uploader `pdf_file_{nonce}`. Saem: `mode_pasted`, `mode_pdf` (viram o controle `active_input`) e `lang_pt_BR`, `lang_en`, `lang_es` (viram o controle `ui_language_picker`).
- Baixar as fontes (T003) exige confirmação explícita da pessoa usuária antes do download.

---

## Phase 1: Setup (Shared Infrastructure)

**Purpose**: medir a interface atual e preparar fontes e fixture antes de mudar qualquer coisa

- [X] T001 Criar o par de referência com 15 requisitos para medidas e testes: `tests/fixtures/job_15_req.txt` (vaga com 15 requisitos, 9 obrigatórios e 6 desejáveis), `tests/fixtures/extract_15_req.json` (saída de extração válida pelo schema `contracts/llm-extract-requirements.schema.json` da 001, ids `R1` a `R15`) e `tests/fixtures/match_15_req.json` (vereditos válidos pelo schema `llm-match-requirements`, com 7 `atendido`, 4 `parcial` e 4 `nao_atendido` sem evidência, e 1 com `certainty: "baixa"`), com o currículo `tests/fixtures/resume_15_req.txt` (as evidências são trechos literais dele)
- [X] T002 Executar o Passo 0 de `specs/002-redesign-interface/quickstart.md` na interface **atual** (antes de qualquer mudança de UI): analisar o par de T001 com `FakeLlmClient` em janela 1366×768, zoom 100%, medir a altura de rolagem de `stMain` na tela de resultado e registrar valor, data e commit na tabela do Passo 0 em `specs/002-redesign-interface/quickstart.md`
- [X] T003 Pedir confirmação à pessoa usuária e então baixar Inter e Source Serif 4 (TTF oficiais, licença SIL OFL 1.1, de Google Fonts ou dos repositórios dos autores) para `static/fonts/Inter.ttf`, `static/fonts/SourceSerif4.ttf`, com as licenças em `static/fonts/Inter-OFL.txt` e `static/fonts/SourceSerif4-OFL.txt`; se o download não for autorizado, registrar isso em `specs/002-redesign-interface/research.md` (R8) e seguir com as alternativas do sistema

---

## Phase 2: Foundational (Blocking Prerequisites)

**Purpose**: tokens, tema e textos novos de que todas as histórias dependem

**⚠️ CRITICAL**: nenhuma história começa antes desta fase terminar

- [X] T004 [P] Reescrever `tests/unit/test_theme_tokens.py` para a regra nova: (a) CSS, HTML gerado e `config.toml` só usam cores de `tokens.allowed_colors()`; (b) nenhum hex fora de `src/ats/ui/tokens.py` em `app.py` e `src/ats/**/*.py`; (c) toda cor de `IDENTITY_COLORS` exceto `accent` e `accent_soft` é neutra (croma, isto é, (máx − mín dos canais RGB)/255, ≤ 0,10; a saturação HSL exagera tons muito claros como o creme); `accent` e `accent_soft` têm a mesma matiz (diferença ≤ 10°); (d) todo par de `TEXT_BACKGROUND_PAIRS` tem contraste ≥ 4,5; (e) todo par de `NON_TEXT_PAIRS` tem contraste ≥ 3,0; remover o teste "só rosa e roxo" e o import de `hearts`
- [X] T005 [P] Reescrever `tests/unit/test_font_coverage.py` para verificar, em `static/fonts/Inter.ttf` e `static/fonts/SourceSerif4.ttf`, a cobertura de acentos do português e do espanhol, `ñ`, `¿`, `¡`, dígitos e `/` (os ícones de status `✔ ◐ ✖` não precisam estar nas fontes: vêm da fonte do sistema), e de todos os caracteres dos valores de `TITLE_KEYS` nos três idiomas; pular com `pytest.skip` e mensagem clara se os arquivos não existirem (caso T003 não autorizado)
- [X] T006 [P] Reescrever `tests/unit/test_streamlit_config.py`: `[theme]` com `base = "light"`, `primaryColor == tokens.ACCENT`, `backgroundColor == tokens.PAPER`, `secondaryBackgroundColor == tokens.SURFACE_ALT`, `textColor == tokens.INK`, `borderColor == tokens.LINE`, `font == tokens.FONT_BODY_NAME` ("Inter"), `headingFont == tokens.FONT_DISPLAY_NAME` ("Source Serif 4"); `fontFaces` só com essas duas famílias e arquivos existentes; nenhuma menção a "Tropi Land" ou "Lora"
- [X] T007 [P] Criar `tests/unit/test_no_decoration.py` (substitui `tests/unit/test_hearts.py`, que deve ser apagado): nenhum CSS de `build_css()` nem HTML de `render_score_bar`, `render_requirement_row`, `render_steps` e do painel contém `♥`, `❤`, `💗`, `💖`, `<svg` de coração ou a classe `ats-heart`; `app.py` não usa `page_icon` com emoji
- [X] T008 Reescrever `src/ats/ui/tokens.py` conforme `data-model.md` (seção Tokens) e `research.md` R6: `PAPER="#FAF7F0"`, `SURFACE="#FFFFFF"`, `SURFACE_ALT="#F2EEE5"`, `LINE="#E3DDD2"`, `LINE_STRONG="#8C857A"`, `INK="#1C1B19"`, `INK_MUTED="#5C574F"`, `ACCENT="#1F4E5A"`, `ACCENT_SOFT="#E3ECEE"`, `BAR_LIGHT="#5F8A95"`, `BAR_DEEP="#1F4E5A"`, `BAR_TRACK="#EAE5DA"`; `bar_segment_colors(n=BAR_SEGMENTS)` (claro → escuro); `FONT_DISPLAY_NAME="Source Serif 4"`, `FONT_BODY_NAME="Inter"`, `FONT_DISPLAY='"Source Serif 4", Georgia, "Times New Roman", serif'`, `FONT_BODY='Inter, system-ui, "Segoe UI", Roboto, Arial, sans-serif'`; `IDENTITY_COLORS`, `allowed_colors()`, `contrast_ratio()`, `TEXT_BACKGROUND_PAIRS` (ink e ink_muted sobre paper, surface, surface_alt, accent_soft; surface sobre accent; accent sobre paper e surface) e `NON_TEXT_PAIRS` (line_strong sobre paper e surface; bar_light sobre paper, surface e bar_track; accent sobre paper como contorno de foco); manter `hex_to_rgb`, `rgb_to_hex`, `lerp_color`; remover todos os tokens `PINK_*`, `PURPLE_*`, `ACCENT_LIGHT`, `ACCENT_DEEP` e `accent_segment_colors` (atualizar quem os usa)
- [X] T009 Reescrever `src/ats/ui/theme.py` conforme `contracts/ui-contract.md` (seção Tema): `FONT_URLS` para Inter e Source Serif 4; variáveis CSS geradas dos tokens; fundo `paper` liso (sem gradiente); títulos em `--font-display` com cor `ink`; corpo em `--font-body`; `.block-container { max-width: 1200px; }`; cantos de 4 a 6 px; botão primário com fundo `accent` e texto `surface`; secundário com borda `line_strong`; campos com borda `line_strong`; foco `outline: 2px solid var(--accent); outline-offset: 2px` em botões, abas, `summary`, campos e controles segmentados; classes `.ats-bar*` com `bar_track` nos vazios, segmentos de 10 px de altura e cantos de 2 px; remover `.ats-hero` com corações, `.ats-card::after`, `.ats-heart*`, gradientes e o import de `hearts`
- [X] T010 Atualizar `scripts/sync_theme.py` para escrever em `[theme]`: `base = "light"`, `primaryColor`, `backgroundColor`, `secondaryBackgroundColor`, `textColor`, `borderColor`, `baseRadius = "small"`, `font`, `headingFont` e os `fontFaces` de `FONT_URLS`; rodar `uv run python scripts/sync_theme.py` e commitar o `.streamlit/config.toml` gerado
- [X] T011 Ajustar `src/ats/ui/components/score_bar.py` para usar `tokens.bar_segment_colors()` e manter o contrato de acessibilidade (`role="progressbar"`, `aria-valuenow`, `aria-valuemin="0"`, `aria-valuemax="100"`, `aria-label`, valor `N/100`); atualizar `tests/unit/test_score_bar.py` para a nova escala (primeiro segmento `BAR_LIGHT`, último `BAR_DEEP`)
- [X] T012 Apagar `src/ats/ui/components/hearts.py`, `tests/unit/test_hearts.py`, `static/fonts/TropiLand-Demo.ttf`, `static/fonts/Lora.ttf` e `static/fonts/Lora-OFL.txt`; remover de `app.py` o uso de `hearts_row` e o `page_icon="💗"` (usar `page_icon=None`) e trocar `layout="centered"` por `layout="wide"`; remover de `pyproject.toml` os `per-file-ignores` de `hearts.py` e atualizar `description` para "Simulador de análise de currículo com explicabilidade"
- [X] T013 Adicionar as chaves novas de `data-model.md` (seção Textos novos) a `src/ats/i18n/pt_BR.json`, `src/ats/i18n/en.json` e `src/ats/i18n/es.json`: `step.label`, `step.informar`, `step.analisar`, `step.resultado`; `tab.requirements` ("Requisitos ({count})"), `tab.categories`, `tab.hints` ("Como melhorar ({count})"), `tab.rules`; `filter.label`, `filter.all`, `filter.atendido`, `filter.parcial`, `filter.nao_atendido` (todos com `{count}`), `filter.empty`; `summary.content` ("{met} atendidos, {partial} parciais, {unmet} não atendidos"), `summary.all_passed` ("{passed} de {total} critérios cumpridos"), `summary.with_gap` ("{passed} de {total} critérios cumpridos. A melhorar: {gap}"), `summary.weight` ("Peso {pct}%"); `input.job.step` ("1. Vaga"), `input.resume.step` ("2. Currículo"), `input.counter` ("{count} caracteres"), `input.limits.job` ("de 100 a 20.000"), `input.limits.resume` ("de 200 a 60.000"); `row.details` ("Detalhes"); confirmar que `tests/unit/test_i18n_keys.py` passa (chaves idênticas nos três idiomas)

**Checkpoint**: `uv run pytest tests/unit` passa; o app abre com fundo creme, fontes novas e sem corações (o layout ainda é o antigo)

---

## Phase 3: User Story 1 - Entender o resultado de uma só vez (Priority: P1) 🎯 MVP

**Goal**: painel-resumo com nota geral e três categorias lado a lado, cada uma com linha curta; abas Requisitos, Categorias, Como melhorar e Como calculamos; requisitos em linhas compactas expansíveis e filtráveis (FR-001 a FR-007)

**Independent Test**: com o par de T001 em 1366×768, nota geral e as três categorias com nota e linha curta aparecem sem rolar, e a justificativa completa de qualquer requisito está a uma ação de distância (quickstart V1 e V2)

### Tests for User Story 1 ⚠️

> **NOTE: escreva estes testes primeiro e confirme que falham**

- [X] T014 [P] [US1] Criar `tests/unit/test_view_models.py` para `src/ats/ui/view_models.py` com o `AnalysisResult` montado a partir de `extract_15_req.json` e `match_15_req.json` (via pipeline com `FakeLlmClient`): `build_category_summaries` devolve 3 itens na ordem conteúdo, estrutura, design; contagens `passed`/`partial`/`failed`/`total` batem com os critérios; `top_gap` é o critério não cumprido com maior `points_max - points_earned` e, no empate, o primeiro na ordem original; `top_gap is None` quando todos cumpridos; Design não avaliado usa `summary_key == category.not_evaluated_key`; `build_requirement_rows` mantém a ordem `R1..R15`, ignora requisito sem `Verdict`, corta `short_justification` na primeira frase (`. `, `! ` ou `? `) com no máximo 160 caracteres e "…" quando cortada, usa `t("result.no_evidence")` para `deduction_type == "sem_evidencia"`, nunca devolve `short_justification` vazio (cai para o rótulo do status) e usa os textos traduzidos `{id}.text` e `{id}.justification` quando `lang != "pt_BR"`; `count_statuses` soma `all == 15` e cada status corretamente
- [X] T015 [P] [US1] Criar `tests/unit/test_requirement_row.py` para `render_requirement_row`: gera `<details class="ats-row status-{status}">` com `<summary>`; o summary tem ícone com `aria-hidden="true"`, rótulo de status em texto, tipo (Obrigatório/Desejável), texto do requisito e `short_justification`; o corpo tem cada evidência entre aspas ou a frase de sem evidência, tipo de dedução e certeza em palavras, selo `result.uncertain` só quando `uncertain`, e a justificativa completa; texto com `<script>` em requisito, evidência ou justificativa sai escapado
- [X] T016 [P] [US1] Atualizar `tests/ui/test_result_categories.py` e criar `tests/ui/test_result_layout.py` com `AppTest`: (a) o painel-resumo aparece antes das abas e tem 4 cartões (`class="ats-summary-card"`); (b) há exatamente 4 abas, na ordem Requisitos (N), Categorias, Como melhorar (N), Como calculamos; (c) a aba Requisitos traz uma `<details` por requisito; (d) o filtro `req_filter` com `"nao_atendido"` deixa só essas linhas e mostra as contagens nos rótulos; filtro sem itens mostra `filter.empty`; (e) os textos de pesos da 001 continuam ("Conteúdo 70 e Estrutura 30" no texto colado; "Conteúdo 60, Estrutura 25 e Design 15" no PDF) e "não avaliada" aparece no texto colado; (f) `role="progressbar"` aparece 3 vezes no texto colado e 4 no PDF; (g) o botão `new_analysis` aparece antes do painel

### Implementation for User Story 1

- [X] T017 [P] [US1] Criar `src/ats/ui/view_models.py` (sem importar Streamlit) com os modelos e funções de `data-model.md`: `CategorySummary`, `RequirementRow`, `StatusCounts` (pydantic ou dataclasses congeladas), `build_category_summaries(result, lang) -> list[CategorySummary]` (regras da linha curta: Conteúdo → `summary.content`; todos cumpridos → `summary.all_passed`; com falha → `summary.with_gap` com `{gap}` = `explain_criterion(top_gap, lang)`; não avaliada → `not_evaluated_key`; `weight_pct` de `weights_for`), `build_requirement_rows(result, lang, translations) -> list[RequirementRow]` e `count_statuses(rows) -> StatusCounts`; mover `explain_criterion`, `_number` e `weights_text` de `result_view.py` para cá (ou importá-los) sem mudar o comportamento
- [X] T018 [P] [US1] Criar `src/ats/ui/components/requirement_row.py` com `render_requirement_row(row: RequirementRow, lang: str) -> str` conforme `contracts/ui-contract.md` (Linha de requisito), reaproveitando `STATUS_ICON` (`✔`, `◐`, `✖`); apagar `src/ats/ui/components/requirement_card.py` e mover seus testes, se houver, para `tests/unit/test_requirement_row.py`
- [X] T019 [P] [US1] Criar `src/ats/ui/components/summary_panel.py` com `render_overall_card(result, lang) -> str` (rótulo, `N/100` em `FONT_DISPLAY`, barra, linha com origem `result.source.*` e as notas de idioma de `result.language_notes`) e `render_category_card(summary: CategorySummary, lang) -> str` (nome, `summary.weight`, `N/100` ou `category.not_evaluated`, barra, linha curta), ambos com a classe `ats-summary-card`, e `render_summary_panel(result, summaries, lang)` que desenha os quatro cartões numa grade CSS única (`.ats-summary`), para terem a mesma altura
- [X] T020 [US1] Reescrever `src/ats/ui/components/result_view.py`: `render_result(result, lang, translations)` desenha o painel (T019) e depois `st.tabs([t("tab.requirements", count=N), t("tab.categories"), t("tab.hints", count=H), t("tab.rules")])`; aba Requisitos: `st.segmented_control` com chave `req_filter`, opções `all`, `atendido`, `parcial`, `nao_atendido`, rótulos via `format_func` com ícone e contagem, padrão `"all"`, e as linhas de T018 filtradas num único `st.markdown(..., unsafe_allow_html=True)`; aba Categorias: `st.columns(3)` com os critérios de cada categoria (marca, `rubric.points` e `explain_criterion`); aba Como melhorar: lista de `resolve_hint` ou `result.hints_none`; aba Como calculamos: `rubric.formula`, `weights_text` e `rubric.content`/`rubric.structure`/`rubric.design`
- [X] T021 [US1] Em `app.py`, na `result_stage`: mover o botão `new_analysis` (secundário) para antes de `render_result`, alinhado à direita (`st.columns([5, 1])`); em `reset_analysis`, voltar `req_filter` para `"all"`; manter tradução, `result.translation_missing` e o comportamento de idioma da 001
- [X] T022 [US1] Adicionar a `src/ats/ui/theme.py` as classes do resultado: `.ats-summary-card` (fundo `surface`, borda 1 px `line`, altura igual entre os quatro com `height: 100%`), `.ats-score` grande em `FONT_DISPLAY`, `.ats-summary-line` em `ink_muted` com até 3 linhas; `.ats-row` (grade de 4 colunas `9rem 7rem minmax(0,1.2fr) minmax(0,2fr)`, divisória `line`, `summary` sem marcador padrão e com `▸`/`▾` via CSS), `.ats-row-short` com `-webkit-line-clamp: 2`, `.ats-row-body`, selos de status: atendido preenchido `ink`/texto `surface`, parcial com contorno sólido `ink`, não atendido com contorno tracejado `ink` (research R7); `@media (max-width: 640px)` em que a grade vira duas linhas (status e tipo em cima; texto e resumo embaixo)

**Checkpoint**: US1 funcional e testável sozinha; quickstart V1 (exceto comparação de altura, que exige T002) e V2 passam

---

## Phase 4: User Story 2 - Preencher e analisar sem dúvida sobre o que fazer (Priority: P2)

**Goal**: cabeçalho com nome, indicador de etapas, idioma e ações; vaga e currículo lado a lado; modo do currículo em controle de seleção única; contadores e limites; erros junto do campo; um botão principal (FR-007 a FR-012)

**Independent Test**: tela larga mostra vaga e currículo lado a lado, etapa atual destacada por texto e forma, um único botão primário, e um erro de vaga curta aparece sob o campo da vaga mantendo o texto (quickstart V3)

### Tests for User Story 2 ⚠️

- [ ] T023 [P] [US2] Criar `tests/unit/test_steps.py` para `render_steps(current: Step, lang) -> str`: `<ol>` com 3 `<li>` na ordem informar, analisar, resultado; só o atual tem `aria-current="step"`; anteriores têm `✔` e a classe `done`; textos vêm de `step.*` no idioma pedido
- [ ] T024 [P] [US2] Criar `tests/unit/test_error_field.py` para `error_field(message_key) -> Literal["job", "resume", "general"]` em `src/ats/ui/components/input_form.py`: chaves `error.job.*` e `error.not_a_job` → `"job"`; `error.resume.*`, `error.pdf.*` e `error.not_a_resume` → `"resume"`; demais (`error.text.too_short` e `error.text.too_long`, que são só os padrões das classes e não são levantados por `src/ats/ingest/text_input.py`, `error.refusal`, `error.service_unavailable`, `error.quota_exceeded`, `error.missing_api_key`, `error.unsupported_language`, `error.no_requirements`, `error.generic`) → `"general"`
- [ ] T025 [US2] Atualizar `tests/ui/test_paste_flow.py`, `tests/ui/test_pdf_flow.py`, `tests/ui/test_result_categories.py` e `tests/ui/test_language_picker.py` para os controles novos: trocar `at.button(key="mode_pdf").click()` pelo controle `active_input` com valor `"pdf"`; trocar `at.button(key=f"lang_{code}").click()` pelo controle `ui_language_picker` com o código; trocar as asserções de rótulo `"PT ✓"` por asserções de valor selecionado; manter as asserções de conteúdo e de `ui_language`; e acrescentar: (a) indicador mostra `aria-current="step"` em Informar na entrada e em Resultado no resultado; (b) vaga curta mostra o erro dentro do container da coluna da vaga e preserva `job_text`; (c) existe exatamente um botão `type="primary"` na tela de entrada (`submit`); (d) contadores `input.counter` aparecem sob os dois campos

### Implementation for User Story 2

- [ ] T026 [P] [US2] Criar `src/ats/ui/components/steps.py` com `Step = Literal["informar", "analisar", "resultado"]` e `render_steps(current, lang) -> str` conforme `contracts/ui-contract.md` (Cabeçalho) e `research.md` R9; acrescentar a `src/ats/ui/theme.py` a classe `.ats-steps` (número em círculo; atual preenchido `ink` com texto `surface` e negrito; concluídos com `✔`; futuros em `ink_muted`; em `max-width: 640px`, só números e o nome da etapa atual)
- [ ] T027 [P] [US2] Reescrever `src/ats/ui/components/language_picker.py`: `render_language_picker()` usa `st.segmented_control` com chave `ui_language_picker`, opções `pt_BR`, `en`, `es`, `format_func` com a sigla (PT, EN, ES), `selection_mode="single"`, valor inicial igual a `st.session_state["ui_language"]` e `on_change` que copia o valor para `ui_language` (ignorando `None`, para não permitir desmarcar); as bandeiras SVG de `static/flags/` aparecem numa linha HTML acima do controle, cada uma com `alt` = `language_name(code)` e a classe `active` na selecionada; manter `flag_html` e `language_name`; atualizar `tests/unit/test_flags.py` se ele depender do layout antigo
- [ ] T028 [US2] Criar `src/ats/ui/components/header.py` com `render_header(step_slot_value: Step) -> "st.delta_generator.DeltaGenerator"`: `st.columns([2, 3, 2])`; esquerda: `app.title` em `FONT_DISPLAY` e `app.subtitle` em uma linha; centro: um `st.empty()` com `render_steps(step)`, devolvido para ser redesenhado durante a análise; direita: `render_language_picker()` e, se `stage == "result"`, o botão `new_analysis` (então remover o botão do T021 de `result_stage` para não duplicar a chave)
- [ ] T029 [US2] Criar `src/ats/ui/components/input_form.py` com `error_field` (T024) e `render_input_form(error) -> bool` (devolve `True` quando `submit` é clicado): `st.columns(2)`; coluna 1: subtítulo `input.job.step`, `st.text_area(key="job_text", height=320, help=..., placeholder=...)`, `st.caption` com `input.counter` + `input.limits.job`, e o erro de campo `"job"` com `st.error`; coluna 2: subtítulo `input.resume.step`, `st.segmented_control(key="active_input", options=["pasted", "pdf"], format_func=t("input.resume.mode.{mode}"))` com valor nunca `None`, a entrada do modo ativo (texto com `height=320` ou o uploader com a confirmação de páginas), `st.caption` com contador e `input.limits.resume` (ou os limites do PDF de `input.pdf.hint`) e o erro de campo `"resume"`; abaixo: erros `"general"`, depois `st.columns([4, 1])` com `privacy.notice` + `input.only_selected` à esquerda e `st.button(t("input.submit"), key="submit", type="primary", use_container_width=True)` à direita
- [ ] T030 [US2] Reescrever o fluxo em `app.py`: chamar `render_header` no lugar de `header()` e `render_language_picker()`; `input_stage` passa a usar `render_input_form(st.session_state["last_error"])`; `run_analysis` recebe o `st.empty()` do cabeçalho e o redesenha com `render_steps("analisar")` antes de `analyze`, desabilita novo envio enquanto roda (guardar `analysis_running` em `st.session_state` e passar `disabled=` ao botão) e volta a `"informar"` em caso de erro; remover `mode_picker`, `set_mode` e a `show_error` antiga; manter `keep_input_state`, `load_pdf`, `uploader_key` e `reset_analysis` (que também zera `analysis_running`)
- [ ] T031 [US2] Adicionar a `src/ats/ui/theme.py` os ajustes da entrada: subtítulos de coluna em `FONT_DISPLAY` tamanho médio; campos com a mesma altura nas duas colunas; linha de ação com o aviso em `ink_muted` e o botão primário alinhado à direita; em `max-width: 640px`, o botão ocupa a largura toda abaixo do aviso

**Checkpoint**: US1 e US2 funcionam juntas; quickstart V3 passa (itens 1 a 4)

---

## Phase 5: User Story 3 - Uma interface sóbria e profissional (Priority: P3)

**Goal**: tom profissional em todos os textos, nenhuma decoração e contraste AA verificados em todas as telas e idiomas (FR-013 a FR-020)

**Independent Test**: revisão de todas as telas nos três idiomas com a lista de V4 do quickstart, mais os testes de tokens e de ausência de decoração

### Tests for User Story 3 ⚠️

- [ ] T032 [P] [US3] Criar `tests/unit/test_tone.py`: nenhum valor de `pt_BR.json`, `en.json` e `es.json` contém emojis (faixas Unicode de emoji e `♥`/`❤`), diminutivos afetivos da lista `["fofinh", "queridinh", "lindinh", "coraç"]` nem mais de um `!` por texto; os textos de `error.*` não começam com "Ops" / "Oops" / "Uy"
- [ ] T033 [P] [US3] Ampliar `tests/ui/test_result_layout.py` com uma varredura das duas telas (entrada e resultado, texto colado e PDF) nos três idiomas: todo HTML de `at.markdown` passa pela checagem de cores de `test_theme_tokens.py` e pela de decoração de `test_no_decoration.py`

### Implementation for User Story 3

- [ ] T034 [US3] Revisar o tom de todos os textos em `src/ats/i18n/pt_BR.json`, `src/ats/i18n/en.json` e `src/ats/i18n/es.json` para profissional, direto e respeitoso (FR-020), sem mudar significado, parâmetros nem chaves: tirar exclamações e expressões infantilizadas (por exemplo, `result.hints_none` vira "Nenhuma sugestão: o currículo cumpriu todos os critérios avaliados."), manter os pontos de melhoria concretos; não alterar `rubric.*`, `criterion.*` e `deduction.*` além do tom, porque os testes da 001 conferem alguns desses textos (rodar `uv run pytest tests/integration tests/ui` depois e ajustar só asserções de texto que mudaram de propósito)
- [ ] T035 [US3] Conferir e corrigir em `src/ats/ui/theme.py` e nos componentes qualquer uso residual da paleta antiga, sombra decorativa ou cantos totalmente arredondados (`999px`), e garantir que mensagens de `st.error`, `st.warning`, `st.info` e `st.success` mantenham ícone e texto (sem CSS que esconda o ícone); rodar `uv run pytest tests/unit/test_theme_tokens.py tests/unit/test_no_decoration.py tests/unit/test_tone.py`

**Checkpoint**: as três histórias funcionam; `uv run pytest` passa

---

## Phase 5b: Revisão da prévia do MVP (2026-12-16)

**Purpose**: aplicar as decisões da sessão de Clarifications de 2026-12-16 (spec FR-001, FR-004, FR-016, FR-018 a FR-020, FR-024; SC-010, SC-011; constituição 2.1.0). Feita antes da US2 por pedido da pessoa usuária; toca arquivos da US1 e parte da T027.

- [X] T042 Atualizar os testes para a revisão: `tests/unit/test_requirement_row.py` (status só em texto, sem `ats-row-icon`, sem `ats-badge`; cabeçalho de colunas `row.head.*` em `render_requirement_rows`; "Dedução incerta" como texto em itálico); `tests/unit/test_no_decoration.py` (nenhum HTML gerado tem `✔`, `◐`, `✖`, `ats-badge status-`, `ats-flag` ou `<img`); `tests/ui/test_language_picker.py` (botões `lang_*` com rótulos PT, EN e ES sem "✓"; nenhuma `ats-flag` no markdown; o idioma ativo continua em `ui_language`); `tests/ui/test_result_layout.py` (filtro sem ícones; painel sem cartões com borda, classe `ats-summary-cell`); apagar `tests/unit/test_flags.py`
- [X] T043 Reescrever `src/ats/ui/components/language_picker.py`: três `st.button(type="tertiary")` com chaves `lang_pt_BR`, `lang_en`, `lang_es`, rótulos PT, EN e ES, `help=language_name(code)`, num `st.container(horizontal=True)`; CSS do idioma ativo (negrito e sublinhado) gerado por `active_language_css(code)` a partir da classe `st-key-lang_{code}`; apagar `static/flags/` e as classes `.ats-flag*` de `src/ats/ui/theme.py`
- [X] T044 Cabeçalho numa linha em `app.py`: `st.container(horizontal=True, vertical_alignment="center")` com o nome do app à esquerda e o seletor de idioma à direita; subtítulo seco abaixo
- [X] T045 Em `src/ats/ui/components/requirement_row.py`, tirar ícones e selos do status (só `<span class="ats-row-status">` com o rótulo), "Dedução incerta" como `<em>`, e acrescentar em `render_requirement_rows` o cabeçalho de colunas com as chaves novas `row.head.status`, `row.head.kind`, `row.head.requirement`, `row.head.justification` (três idiomas); em `src/ats/ui/components/result_view.py`, tirar `FILTER_ICONS` e as marcas ✔ ◐ ✖ da aba Categorias
- [X] T046 Painel editorial em `src/ats/ui/components/summary_panel.py` e `src/ats/ui/theme.py`: classe `ats-summary-cell` no lugar de `ats-summary-card` (sem borda nem fundo; filete em cima e embaixo do painel e divisórias verticais entre as colunas); remover os estilos `.ats-badge` de status e `.ats-card` sem uso
- [X] T047 Revisar o tom dos textos com voz de assistente em `src/ats/i18n/pt_BR.json`, `en.json` e `es.json` (`app.subtitle`, `error.title`, `error.pdf.invalid_format`, `error.pdf.unreadable`, `hint.add_contact`, `hint.add_section`, `progress.done`, `result.deduction`, `result.hints_none`, `result.explanation_note`, `input.only_selected`, `input.resume.mode`, `input.resume.title`, `input.pdf.received`, `input.pdf.received_one`), mantendo os trechos que os testes da 001 conferem ("colar o texto", "currículo está curto demais", "Cole o texto da vaga")
- [X] T048 CSS de celular em `src/ats/ui/theme.py` (até 640 px, FR-024): cabeçalho numa linha; painel em lista; abas e filtro roláveis na horizontal; linhas em blocos empilhados; altura mínima de 44 px em botões, abas, opções do filtro e `summary`
- [X] T049 Verificar no navegador em 1366×768 e 375×812 (SC-001, SC-008, SC-010, SC-011) e registrar em `specs/002-redesign-interface/quickstart.md`

---

## Phase 6: Polish & Cross-Cutting Concerns

**Purpose**: validação ponta a ponta, telas estreitas, teclado e documentação

- [ ] T036 Executar o quickstart V1 em `specs/002-redesign-interface/quickstart.md` no navegador (1366×768, zoom 100%, par de T001, nos três idiomas): registrar `getBoundingClientRect().bottom` do painel (meta ≤ 768), a altura da lista de 15 requisitos (meta ≤ 2 alturas de tela) e a nova altura de `stMain` comparada com T002 (meta ≤ 50%); se alguma meta falhar, ajustar espaçamentos em `src/ats/ui/theme.py` e medir de novo
- [ ] T037 Executar o quickstart V5 (360 px sem rolagem horizontal; zoom 200%; navegação só por teclado com foco visível em idioma, modo, campos, Analisar, abas, filtro e linhas) e corrigir o que falhar em `src/ats/ui/theme.py`
- [ ] T038 [P] Executar o quickstart V4 itens 2 e 3 (fontes computadas só Inter e Source Serif 4; simulador de daltonismo) e o V6 (`uv run pytest tests/integration`, notas e status idênticos aos da 001) e registrar os resultados em `specs/002-redesign-interface/quickstart.md`
- [ ] T039 [P] Atualizar `README.md` (descrição da interface, capturas de tela se houver, fontes e licenças) e `specs/001-simulador-analise-curriculo/contracts/ui-contract.md` com um aviso no topo apontando para `specs/002-redesign-interface/contracts/ui-contract.md`
- [ ] T040 Rodar `uv run ruff check .`, `uv run ruff format --check .` e `uv run pytest`; corrigir o que falhar
- [ ] T041 Teste com pessoas (quickstart V3 item 5; SC-006 e SC-007): pelo menos 5 pessoas que nunca usaram o app; registrar em `specs/002-redesign-interface/quickstart.md` quantas iniciaram a análise certa na primeira tentativa e o tempo para achar a justificativa de um requisito indicado (pode ser feito depois da entrega do código, pela pessoa usuária)

---

## Dependencies & Execution Order

### Phase Dependencies

- **Setup (Phase 1)**: sem dependências. **T002 tem de rodar antes de qualquer tarefa que mude a interface** (T008 em diante), senão a altura de referência se perde.
- **Foundational (Phase 2)**: depende de T003 (fontes) para T005, T006 e T010; bloqueia todas as histórias.
- **US1 (Phase 3)**: depende da Phase 2.
- **US2 (Phase 4)**: depende da Phase 2; toca `app.py` e `theme.py`, que a US1 também toca, então rode depois da US1 (ou coordene os trechos). T028 remove o botão `new_analysis` que T021 colocou em `result_stage`.
- **US3 (Phase 5)**: depende da Phase 2; T033 depende de T016 (arquivo `test_result_layout.py`); T034 pode rodar em paralelo com US1 e US2 por tocar só os JSON (cuidado com T013, que também os edita: faça T013 antes).
- **Polish (Phase 6)**: depois das histórias desejadas.

### Dentro de cada história

- Testes primeiro e falhando, depois a implementação.
- `view_models.py` (T017) antes de `summary_panel.py` (T019) e `result_view.py` (T020).
- `steps.py` (T026) e `language_picker.py` (T027) antes de `header.py` (T028); `input_form.py` (T029) antes de `app.py` (T030).

### Parallel Opportunities

- Phase 1: T001 e T003 em paralelo (T002 depois de T001).
- Phase 2: T004, T005, T006 e T007 em paralelo (arquivos de teste diferentes); depois T008 → T009 → T010; T011, T012 e T013 em paralelo após T008.
- US1: T014, T015 e T016 em paralelo; T017, T018 e T019 em paralelo (T019 depende só da assinatura de `CategorySummary`).
- US2: T023 e T024 em paralelo; T026 e T027 em paralelo.
- US3: T032 e T033 em paralelo.
- Polish: T038 e T039 em paralelo.

---

## Parallel Example: User Story 1

```bash
# Testes da US1 juntos:
Task: "Criar tests/unit/test_view_models.py"
Task: "Criar tests/unit/test_requirement_row.py"
Task: "Atualizar tests/ui/test_result_categories.py e criar tests/ui/test_result_layout.py"

# Componentes da US1 juntos:
Task: "Criar src/ats/ui/view_models.py"
Task: "Criar src/ats/ui/components/requirement_row.py"
Task: "Criar src/ats/ui/components/summary_panel.py"
```

---

## Implementation Strategy

### MVP First (User Story 1)

1. Phase 1 (com T002 antes de qualquer mudança de UI).
2. Phase 2: tokens, tema, fontes, sem corações.
3. Phase 3: resultado condensado.
4. **Parar e validar**: quickstart V1 e V2; é o ganho principal (fim do scroll longo).

### Incremental Delivery

1. Setup + Foundational → visual novo no layout antigo.
2. US1 → resultado condensado (MVP).
3. US2 → entrada em duas colunas, etapas, erros por campo.
4. US3 → tom e verificação de identidade em todas as telas.
5. Polish → medidas, telas estreitas, teclado, documentação.

---

## Notes

- [P] = arquivos diferentes, sem dependência de tarefa incompleta.
- Não mexer em `src/ats/analysis/`, `src/ats/domain/` nem `src/ats/ingest/` (FR-023); se um teste de integração da 001 quebrar, o erro está na interface.
- Commitar ao fim de cada fase ou grupo lógico.
- Parar em cada checkpoint para validar a história sozinha.
