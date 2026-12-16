# Contrato: interface (Streamlit, redesign)

Substitui [o contrato de UI da 001](../../001-simulador-analise-curriculo/contracts/ui-contract.md).
Uma página em `layout="wide"`, conteúdo com largura máxima de 1200 px, dois estágios (`input`,
`result`) e a etapa intermediária "Analisar" mostrada durante a análise. Todos os textos vêm de
`t("chave")`. Nenhuma cor fora de `tokens.py`. Nenhum elemento decorativo, nenhum ícone de status,
nenhum selo preenchido e nenhuma bandeira (revisão de 2026-12-16, spec FR-016, FR-019, FR-020).

## Cabeçalho (todas as telas)

```text
┌────────────────────────────────────────────────────────────────────────────────┐
│ Simulador de ATS                                                        PT  EN  ES │
│ subtítulo seco (1 linha)                                                           │
└────────────────────────────────────────────────────────────────────────────────┘
```

| Item | Regra | Requisitos |
|---|---|---|
| Nome do app | texto em `FONT_DISPLAY`, sem ícone | FR-016, FR-017 |
| Indicador de etapas | `<ol>` com três itens; atual com número preenchido, negrito e `aria-current="step"`; concluídos com `✔` | FR-009 |
| Idioma | três botões `type="tertiary"` (texto simples), chaves `lang_pt_BR`, `lang_en`, `lang_es`, rótulos PT, EN e ES, lado a lado à direita do nome do app, na mesma linha; a ativa em negrito e sublinhada (CSS pela classe `st-key-lang_*`); `help` com o nome do idioma; sem bandeiras | FR-019 |
| Nova análise | botão secundário, só na tela de resultado | FR-007 |
| Telas estreitas | nome do app e idiomas continuam na mesma linha; subtítulo abaixo; etapas mostram só números e o nome da atual | FR-021, FR-024 |

## Tela `input`

```text
┌───────────────────────────────────┬───────────────────────────────────┐
│ 1. Vaga                           │ 2. Currículo                      │
│ ┌───────────────────────────────┐ │ (•) Colar texto  ( ) Enviar PDF   │
│ │ campo de texto (320 px)       │ │ ┌───────────────────────────────┐ │
│ └───────────────────────────────┘ │ │ campo ou envio de PDF         │ │
│ 1.234 caracteres · 100 a 20.000   │ └───────────────────────────────┘ │
│ [erro deste campo, se houver]     │ 3.456 caracteres · 200 a 60.000   │
├───────────────────────────────────┴───────────────────────────────────┤
│ ⓘ Aviso de privacidade (envio a serviço de IA externo)   [ Analisar ] │
└───────────────────────────────────────────────────────────────────────┘
```

| Item | Regra | Requisitos |
|---|---|---|
| Colunas | `st.columns(2)`; empilham em telas estreitas na ordem vaga, currículo, ação | FR-008 |
| Modo do currículo | `st.segmented_control`, chave `active_input`, valores `pasted`/`pdf`; só a entrada do modo ativo aparece | FR-010 |
| Contador e limites | `st.caption` sob cada campo: número de caracteres e faixa aceita; PDF mostra páginas e tamanho máximos | FR-011 |
| Erros | mostrados sob o campo a que se referem (vaga, currículo/PDF); erros gerais (chave de API, rede, recusa) acima da linha de ação | FR-011 |
| Ação principal | um único botão `type="primary"`, chave `submit`, alinhado à direita; aviso de privacidade na mesma linha, à esquerda | FR-012; FR-034 da 001 |
| Durante a análise | indicador vai para "Analisar"; `st.status` mostra a etapa (lendo, entendendo a vaga, comparando); botão desabilitado | FR-012 |

As chaves dos widgets da 001 continuam: `job_text`, `resume_text`, uploader `pdf_file_{nonce}`,
`submit`. Os botões `mode_pasted`/`mode_pdf` são trocados pelo controle `active_input`.

## Tela `result`

```text
────────────────────┬──────────────────┬──────────────────┬──────────────────
 Nota geral         │ Conteúdo  60%    │ Estrutura  25%   │ Design  15%
 78/100             │ 82/100           │ 70/100           │ não avaliada
 ▮▮▮▮▮▮▮▮▮▮▮▮▮▮▮▯   │ ▮▮▮▮▮▮▮▮▮▮▮▮▮▯▯  │ ▮▮▮▮▮▮▮▮▮▮▮▯▯▯▯  │ ▯▯▯▯▯▯▯▯▯▯▯▯▯▯▯
 origem · idiomas   │ 5 atendidos, 2…  │ 5 de 7 critérios │ Só é avaliado…
────────────────────┴──────────────────┴──────────────────┴──────────────────
 Requisitos (8)   Categorias   Como melhorar (3)   Como calculamos
 (Todos 8) (Atendidos 5) (Parciais 2) (Não atendidos 1)
   STATUS        TIPO          REQUISITO                JUSTIFICATIVA
 ▸ Atendido      Obrigatório   Licenciatura em curso    Quem concluiu a licenciatura…
 ▸ Parcial…      Desejável     Inglês avançado          O currículo cita inglês intermediário…
 ▾ Não atendido  Obrigatório   Experiência com SQL      Não encontramos nenhuma evidência…
     Evidência: —   Relação: Sem evidência · Certeza alta
     Justificativa completa …
```

### Painel-resumo (FR-001, FR-002)

| Item | Regra |
|---|---|
| Layout | uma grade CSS (`.ats-summary`, colunas `1.3fr 1fr 1fr 1fr`) num único bloco HTML, sem cartões: fundo do papel, filete fino em cima e embaixo e divisórias verticais entre as colunas; duas colunas até 900 px; até 640 px, nota geral em largura total e categorias em lista com divisória entre elas, cada uma com nota, barra e linha curta juntas |
| Nota geral | `N/100` em `FONT_DISPLAY` grande; barra; linha com a origem (texto colado ou PDF) e o aviso de idiomas diferentes, quando houver |
| Cartão de categoria | nome e peso (%), `N/100` ou "não avaliada", barra, linha curta de `CategorySummary` (sem corte: o texto aparece inteiro) |
| Altura | os quatro cartões têm a mesma altura; o painel inteiro cabe em 1366×768 abaixo do cabeçalho (SC-001) |

### Abas (FR-003)

`st.tabs` nesta ordem, Requisitos primeiro (aberta por padrão):

| Aba | Conteúdo |
|---|---|
| `tab.requirements` ("Requisitos (N)") | filtro + lista de linhas `<details>` |
| `tab.categories` ("Categorias") | `st.columns(3)`, uma coluna por categoria, com cada critério: pontos obtidos/possíveis e explicação, sem marcas |
| `tab.hints` ("Como melhorar (N)") | lista das sugestões; sem sugestões, o texto `result.hints_none` |
| `tab.rules` ("Como calculamos") | fórmula, pesos usados nesta análise e regras de cada categoria (textos `rubric.*` da 001) |

Limitação: a aba aberta volta para Requisitos quando o script roda de novo (por exemplo, ao trocar o
idioma ou o filtro). Nada é perdido.

### Filtro de requisitos (FR-006)

`st.segmented_control`, chave `req_filter`, opções `all`, `atendido`, `parcial`, `nao_atendido`, cada
uma só com rótulo e contagem ("Atendidos 5"), sem ícones. Opção sem itens continua visível com 0.
Filtro sem resultado mostra `filter.empty`.

### Linha de requisito (FR-004, FR-005)

Função pura `render_requirement_row(row: RequirementRow, lang) -> str` que devolve HTML:

- `render_requirement_rows` desenha antes das linhas um cabeçalho de colunas (`row.head.*`: Status,
  Tipo, Requisito, Justificativa), oculto até 640 px;
- `<details class="ats-row status-{status}">` com `<summary>` em grade de quatro colunas: status (só
  rótulo em texto, sem ícone nem selo; atendido em negrito), tipo, texto do requisito (negrito) e
  `short_justification` (`ink_muted`, até duas linhas com `line-clamp`);
- corpo: "Trecho do currículo" com cada evidência entre aspas (ou a frase fixa de sem evidência),
  "Relação" (tipo de dedução e certeza), o texto "Dedução incerta" em itálico quando `uncertain`, e
  a justificativa completa;
- todo texto do usuário ou do modelo passa por `html.escape`;
- até 640 px, a grade vira blocos empilhados: status e tipo em cima, depois o texto, depois o resumo;
  a linha tem pelo menos 44 px de altura de toque.

## Celular (até 640 px, FR-024)

| Item | Regra |
|---|---|
| Cabeçalho | nome do app e PT EN ES na mesma linha; subtítulo abaixo, menor |
| Painel | nota geral em largura total; categorias em lista, cada uma com nome, peso, nota, barra e linha curta, separadas por filete |
| Abas | roláveis na horizontal, sem quebrar o rótulo |
| Filtro | opções inteiras (sem reticências), quebrando em até duas linhas; 44 px de altura |
| Linhas | blocos empilhados; corpo com recuo menor |
| Toque | botões, abas, opções e `summary` com pelo menos 44 px de altura |

### Barra de pontuação (FR-015)

Mantém a função `render_score_bar(value, label, ...)` da 001 e o seu contrato de acessibilidade
(`role="progressbar"`, `aria-valuenow`, valor numérico ao lado). Muda só a escala: `BAR_LIGHT` →
`BAR_DEEP` nos segmentos preenchidos, `BAR_TRACK` nos vazios, cantos de 2 px, altura de 10 px.
Categoria não avaliada: trilho vazio com o texto "não avaliada".

## Tema (`src/ats/ui/theme.py` e `.streamlit/config.toml`)

| Item | Regra |
|---|---|
| `config.toml [theme]` | `base="light"`, `primaryColor=ACCENT`, `backgroundColor=PAPER`, `secondaryBackgroundColor=SURFACE_ALT`, `textColor=INK`, `font="Inter"`, `headingFont="Source Serif 4"`, `borderColor=LINE`, `baseRadius="small"` |
| Fontes | `@font-face` para Inter e Source Serif 4 em `static/fonts/`, com `font-display: swap` e alternativas |
| CSS | gerado só a partir dos tokens; sem gradientes de fundo, sem sombras fortes, cantos de 4 a 6 px |
| Foco | `outline: 2px solid ACCENT` com `outline-offset: 2px` em botões, abas, `summary` e campos |
| Removidos | `hearts.py`, classes `.ats-heart*`, `.ats-hero` com corações, Tropi Land, Lora, `static/flags/`, selos `.ats-badge` de status |

## Acessibilidade (FR-022)

- Abas, filtro, modo do currículo e idioma são controles nativos do Streamlit, operáveis por teclado.
- `<details>/<summary>` anuncia expandido/recolhido sem script.
- Status é texto; não há ícones de status.
- Os botões de idioma têm o nome do idioma no `help`; a sigla ativa é marcada por negrito e
  sublinhado, não só por cor.

## Testes de contrato

- Ordem da tela de resultado: painel-resumo (4 cartões) antes das abas; quatro abas na ordem acima.
- `render_requirement_row` gera `<details>` com status em texto, tipo, texto escapado e resumo; o
  corpo tem evidência ou a frase de sem evidência.
- `CategorySummary` e `StatusCounts` batem com o `AnalysisResult` de referência.
- Nenhum HTML ou CSS gerado tem cor fora dos tokens, nem `♥`, `❤`, SVG de coração, ícones de status
  (✔ ◐ ✖), selos preenchidos ou imagens de bandeira.
- As chaves de texto de `pt_BR.json`, `en.json` e `es.json` continuam idênticas.
