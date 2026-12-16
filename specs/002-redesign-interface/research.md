# Research: Redesign da Interface

**Feature**: [spec.md](spec.md) | **Data**: 2026-12-16

As decisões abaixo resolvem o que a spec deixou para o design (paleta exata, fontes, abas ou
colunas, forma das linhas de requisito) e o que a plataforma atual (Streamlit 1.64) permite ou não.

## R1. Plataforma: continuar no Streamlit

- **Decision**: manter o app em Streamlit 1.64, trocando `layout="centered"` por `layout="wide"` com
  largura máxima do conteúdo em 1200 px.
- **Rationale**: a spec mantém a plataforma (Assumptions). O Streamlit 1.64 já oferece o que o
  layout precisa: `st.columns` (empilha sozinho em telas estreitas), `st.tabs`,
  `st.segmented_control` (seleção única acessível por teclado) e `st.container`. A análise, os
  testes de fluxo (`AppTest`) e o estado da sessão continuam iguais.
- **Alternatives considered**: reescrever em um framework web (mais controle, mas perde os testes de
  fluxo e foge do escopo); manter `centered` com largura maior (não resolve as categorias lado a
  lado).

## R2. Organização do resultado: painel-resumo + abas

- **Decision**: no topo, um painel com quatro cartões em uma linha: nota global (cartão mais largo)
  e Conteúdo, Estrutura e Design (proporção `1.3 : 1 : 1 : 1`). Abaixo, `st.tabs` com quatro abas,
  nesta ordem: **Requisitos (N)**, **Categorias**, **Como melhorar (N)** e **Como calculamos**.
  Requisitos é a primeira e abre por padrão.
- **Rationale**: o painel deixa nota e justificativa curta visíveis sem rolar (SC-001). As abas dão a
  largura toda para textos longos (justificativas, critérios), o que colunas lado a lado não dariam
  em 1366 px. A contagem no rótulo da aba mostra o que há dentro sem abrir.
- **Alternatives considered**: duas colunas fixas (requisitos à esquerda, sugestões e regras à
  direita): a coluna de requisitos ficaria com cerca de 700 px e as justificativas quebrariam em
  muitas linhas, aumentando a altura; seções empilhadas com âncoras: repete o problema atual.
- **Limitação conhecida**: `st.tabs` não guarda a aba aberta entre execuções. A troca de idioma faz
  o Streamlit rodar o script de novo e a aba volta para Requisitos. Isso é aceitável (nada é perdido)
  e fica registrado no contrato.

## R3. Linha de requisito: `<details>` nativo do HTML

- **Decision**: cada requisito é um elemento `<details>` com `<summary>` em uma linha de grade:
  ícone e rótulo de status, tipo (Obrigatório ou Desejável), texto do requisito e a justificativa
  resumida (até duas linhas, cortadas com `line-clamp`). O corpo do `<details>` traz evidência,
  dedução, certeza e justificativa completa.
- **Rationale**: `<details>/<summary>` é operável por teclado e anuncia "expandido/recolhido" a
  leitores de tela sem código extra (FR-022), abre sem rodar o script de novo (rápido, sem perder a
  aba) e pode ser gerado como função pura testável, como já é feito com a barra e o cartão.
- **Alternatives considered**: `st.expander` por requisito (o rótulo é só uma linha de texto simples,
  sem lugar para status, tipo e justificativa alinhados); `st.dataframe` (não permite expandir nem
  texto longo legível).

## R4. Justificativa resumida do requisito

- **Decision**: a justificativa resumida é a primeira frase da justificativa completa (corte em
  `. `, `! ` ou `? `), limitada a 160 caracteres com reticências. Para `sem_evidencia`, o resumo é a
  frase fixa `result.no_evidence`. O texto completo fica sempre no corpo expandido.
- **Rationale**: é um recorte, não um texto novo, então não há duas versões que possam se contradizer
  (Assumptions da spec) e não há nova chamada ao modelo (Princípio I). A regra é determinística e
  vale igual para o texto traduzido.
- **Alternatives considered**: pedir um resumo ao modelo (mais uma chamada, mais variação, contra o
  Princípio I); só cortar no CSS (o leitor de tela leria o texto inteiro no resumo e de novo no corpo).

## R5. Justificativa curta da categoria

- **Decision**: cada cartão de categoria mostra uma linha gerada por regra a partir dos critérios já
  calculados: "**{cumpridos} de {total} critérios cumpridos**" seguida do principal ponto a melhorar,
  que é o critério não cumprido que mais perdeu pontos (empate: a ordem dos critérios). Se todos
  foram cumpridos, a linha diz isso. No Conteúdo, a contagem é de requisitos atendidos, parciais e
  não atendidos ("5 atendidos, 2 parciais, 1 não atendido"). Design não avaliado mostra "não
  avaliada" e o motivo.
- **Rationale**: a descrição genérica atual (`category.*.desc`) diz o que a categoria mede, não por
  que a nota saiu assim (FR-002). A regra usa só `CategoryScore.criteria`, já existente, então não
  muda nenhuma nota (FR-023) e continua determinística (Princípio I).
- **Alternatives considered**: mostrar a lista inteira de critérios no cartão (o painel deixa de
  caber na primeira tela); deixar a descrição genérica (não atende FR-002).

## R6. Paleta

- **Decision**: tokens neutros quentes e uma cor de acento azul petróleo:

  | Token | Valor | Uso |
  |---|---|---|
  | `paper` | `#FAF7F0` | fundo da página (creme) |
  | `surface` | `#FFFFFF` | cartões, campos |
  | `surface_alt` | `#F2EEE5` | faixa do painel, linhas alternadas, aba ativa |
  | `line` | `#E3DDD2` | divisórias (não carregam informação) |
  | `line_strong` | `#8C857A` | borda de campos e controles (contraste ≥ 3:1) |
  | `ink` | `#1C1B19` | texto principal (carvão quente) |
  | `ink_muted` | `#5C574F` | texto secundário (contraste ≥ 4,5:1 sobre `paper`) |
  | `accent` | `#1F4E5A` | ação principal, foco, seleção |
  | `accent_soft` | `#E3ECEE` | fundo de seleção sutil |
  | `bar_light` → `bar_deep` | `#5F8A95` → `#1F4E5A` | só a escala da barra (exceção 1) |
  | `bar_track` | `#EAE5DA` | segmentos vazios da barra |

  Contrastes conferidos (fórmula WCAG): `ink` sobre `paper` 16,1:1; `ink_muted` sobre `surface_alt`
  6,2:1 (o pior caso de texto); branco sobre `accent` 9,2:1; `line_strong` sobre `paper` 3,4:1. O tom
  mais claro da barra (`bar_light`) tem 3,5:1 contra `paper` e 3,0:1 contra `bar_track`, então um
  segmento preenchido se distingue de um vazio mesmo na nota mais baixa. Um teste automático repete
  essa conferência (todo par texto/fundo ≥ 4,5:1, bordas e segmentos ≥ 3:1). Se algum par falhar
  depois de um ajuste, muda-se o tom, não a regra.
- **Rationale**: preto, branco e creme pedidos pela pessoa usuária; cinzas puxados para o quente
  combinam com o creme. Azul petróleo é sóbrio, dessaturado e funciona com daltonismo comum
  (protanopia e deuteranopia) por diferença de luminosidade. A barra usa a mesma matiz do acento,
  do claro ao escuro, como a constituição permite.
- **Alternatives considered**: verde-oliva (confunde com "sucesso"); terracota (lê como alerta ou
  erro); preto puro como acento (botão principal e texto ficariam iguais, perdendo a ação evidente).

## R7. Estados sem depender de cor

- **Decision**: status com ícone e rótulo sempre: `✔ Atendido`, `◐ Parcial`, `✖ Não atendido`. O
  reforço visual é de forma e peso, não de matiz: atendido em selo preenchido `ink`; parcial em selo
  com contorno sólido; não atendido em selo com contorno tracejado. Mensagens de erro e aviso usam
  os componentes do Streamlit com o ícone padrão e o texto.
- **Rationale**: FR-018 e Princípio III. A paleta não tem verde, amarelo ou vermelho de identidade.

## R8. Tipografia

- **Decision**: duas famílias livres (SIL Open Font License), guardadas em `static/fonts/` com o texto
  da licença: **Source Serif 4** para títulos e números da nota, e **Inter** para todo o resto
  (texto, rótulos, botões). Alternativas: `Georgia, "Times New Roman", serif` e
  `system-ui, "Segoe UI", Roboto, Arial, sans-serif`. A Tropi Land e a Lora saem do projeto.
- **Rationale**: Inter é feita para interface e fica legível em tamanhos pequenos, o que importa
  numa tela densa. Uma serifa de texto séria nos títulos e na nota dá o tom profissional sem
  decoração. As duas cobrem português e espanhol (acentos, `ñ`, `¿`, `¡`), o que é verificado por
  teste com `fontTools`, como já é feito hoje.
- **Alternatives considered**: só Inter (funciona, mas a hierarquia fica toda por peso); IBM Plex
  Sans e Serif (boa opção, um pouco mais larga, o que custa espaço no painel); manter a Lora (é mais
  caligráfica e informal do que o pedido).
- **Dependência**: baixar os arquivos TTF oficiais (Google Fonts ou repositório dos autores) exige
  confirmação da pessoa usuária na implementação. Se não for possível, o app funciona com as
  alternativas do sistema e o teste de cobertura de caracteres é pulado com aviso.

## R9. Indicador de etapas

- **Decision**: uma faixa HTML com três passos numerados (1 Informar, 2 Analisar, 3 Resultado) em
  `<ol>` com `aria-current="step"` no atual. O atual tem número em círculo preenchido e texto em
  negrito; os concluídos têm `✔`; os futuros ficam em `ink_muted`. Durante a análise, um
  `st.empty()` no lugar do indicador é redesenhado com a etapa 2 antes de a análise começar e volta
  ao estado certo no fim.
- **Rationale**: FR-009 pede o destaque por texto e forma; `aria-current` é o padrão de acessibilidade
  para etapas. O `st.empty()` resolve o fato de o cabeçalho já ter sido desenhado quando a análise
  começa.
- **Alternatives considered**: `st.progress` (não diz o nome das etapas); só o `st.status` atual
  (não mostra em que ponto do fluxo a pessoa está).

## R10. Cabeçalho e ações no topo

- **Decision**: uma barra de cabeçalho em três colunas: à esquerda o nome do app (texto, sem
  ícone); no centro o indicador de etapas; à direita o seletor de idioma em `st.segmented_control`
  (PT, EN, ES) com as bandeiras e, na tela de resultado, o botão secundário "Nova análise".
- **Rationale**: FR-007 pede "Nova análise" e idioma no topo. `st.segmented_control` mostra a opção
  ativa como selecionada (estado anunciado a leitores de tela), em vez de três botões soltos com
  "✓". As bandeiras ficam como imagens com `alt`, acima ou ao lado das siglas, mantendo a FR-028
  da 001.
- **Alternatives considered**: barra lateral (`st.sidebar`) com idioma e ações (some em telas
  pequenas atrás de um menu e afasta as ações do conteúdo).

## R11. Tela de entrada

- **Decision**: `st.columns(2)`: à esquerda "1. Vaga" (campo de texto com contador e limites); à
  direita "2. Currículo" com `st.segmented_control` (Colar texto | Enviar PDF) e a entrada do modo
  escolhido. Abaixo, uma linha com o aviso de privacidade à esquerda e o botão principal "Analisar"
  à direita. Os campos têm a mesma altura (320 px) para as colunas ficarem alinhadas.
- **Rationale**: FR-008 a FR-012. O contador de caracteres e os limites ficam sob cada campo
  (`st.caption`), o que antecipa o erro de texto curto. Erros de validação passam a ser mostrados
  sob o campo correspondente, não num bloco único no topo.
- **Alternatives considered**: um assistente em passos (vaga numa tela, currículo em outra): mais
  cliques e esconde o que já foi preenchido.

## R12. Como verificar SC-001 a SC-003 (medidas de tela)

- **Decision**: medidas feitas num navegador real, no roteiro do [quickstart](quickstart.md):
  janela de 1366×768, zoom de 100%, medindo `getBoundingClientRect()` do painel-resumo e
  `document.documentElement.scrollHeight` da página de resultado. A altura de referência da
  interface 001 é medida antes da implementação, no mesmo par de textos, e anotada no quickstart.
  Testes automáticos com `AppTest` verificam a estrutura (ordem: painel, abas; quatro abas;
  linhas `<details>`; filtro com contagens), não as medidas em pixels.
- **Rationale**: `AppTest` não renderiza o layout, então não mede pixels. Adicionar Playwright só
  para isso é peso demais para um trabalho acadêmico; a medição manual com roteiro fixo é
  reprodutível.
- **Alternatives considered**: Playwright em CI (mais robusto, mas nova dependência pesada e
  navegador para instalar).

## R13. Testes que mudam

- **Decision**:
  - `test_theme_tokens.py`: o teste "só rosa e roxo" vira "só neutros + um acento" (saturação baixa
    para neutros; uma só matiz de acento), e a lista de pares de contraste é refeita.
  - `test_hearts.py` e `components/hearts.py` são removidos; um teste novo garante que nenhum HTML
    gerado tem `♥`, `❤` ou SVG de coração.
  - `test_font_coverage.py` passa a verificar Source Serif 4 e Inter.
  - `test_streamlit_config.py` passa a esperar o novo `[theme]` (`layout` amplo, cores neutras, fontes
    novas).
  - Testes de fluxo (`tests/ui/`) mantêm as asserções de conteúdo (notas, pesos, "não avaliada") e
    ganham asserções de estrutura (abas, filtro, `<details>`, etapas).
  - Testes de análise, nota, i18n e privacidade não mudam (FR-023, SC-009).
- **Rationale**: o Princípio III continua verificável por teste, agora com a regra nova.
