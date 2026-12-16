# Feature Specification: Redesign da Interface (sóbria, condensada e intuitiva)

**Feature Branch**: `002-redesign-interface`

**Created**: 2026-12-16

**Status**: Draft

**Input**: User description: "Redesign completo da interface do Simulador de ATS (substitui a identidade visual da feature 001: US4, FR-021 a FR-026 e contracts/ui-contract.md; a lógica de análise, a nota, a privacidade e os três idiomas da 001 continuam iguais). Estética: limpa, simples e profissional, em preto/carvão, branco, creme e cinzas quentes, com no máximo uma cor de acento sóbria; tipografia séria; sem corações nem decoração. Problema principal hoje: o app é uma coluna estreita que empilha tudo (nota geral, três cartões de categoria com expanders, "como calculamos", sugestões e só no fim os requisitos), então é preciso rolar muito para ver as justificativas das notas. Objetivo: resultado condensado, que aproveita a largura da tela, com nota global, notas das categorias (Conteúdo, Estrutura, Design) e suas justificativas visíveis sem rolagem longa, por exemplo um painel-resumo no topo com a nota global e as categorias lado a lado, e abaixo colunas ou abas para requisitos (em lista/tabela compacta com status, tipo obrigatório/desejável e justificativa curta, com detalhe expansível), detalhamento das categorias, sugestões e "como calculamos". Tela de entrada mais intuitiva: vaga e currículo lado a lado em telas largas, ação principal evidente, indicação clara da etapa. Em telas pequenas, empilhar mantendo nota e justificativa próximas. Seguir a constituição 2.0.0 (Princípios III e IV)."

## Clarifications

### Session 2026-12-16 (revisão da prévia do MVP)

- Q: As bandeiras do seletor de idioma ficam? → A: Não. O seletor mostra só as siglas PT, EN e ES em
  texto, lado a lado no topo. Os três idiomas continuam.
- Q: O que deixa a interface com "cara de IA" e deve sair? → A: (1) ícones e selos de status
  (✔ ◐ ✖ em selos pretos), inclusive no filtro: o status passa a ser só texto; (2) textos com voz
  de assistente ("Descubra...", "Opa", "Que tal...", "Como chegamos a isso", exclamações): passam a
  ser secos e informativos; (3) visual de cartões com borda: o painel e a lista passam a um layout
  editorial, com números grandes, divisórias finas e a lista de requisitos como tabela.
- Q: Precisa de versão para celular? → A: Sim, com layout próprio para telas estreitas, não só o
  empilhamento automático.

## Relação com a feature 001

Esta feature muda **apenas a apresentação**. Tudo o que a feature 001 define sobre entradas, análise
semântica, cálculo da nota, explicabilidade, idiomas e privacidade continua valendo sem alteração
(FR-001 a FR-016, FR-019, FR-020, FR-027 a FR-035 da 001).

Ficam **substituídos** por esta especificação:

| Item da 001 | Substituído por |
|---|---|
| User Story 4 (interface temática e acolhedora) | User Stories 1 a 3 desta feature |
| FR-017 (gradiente "que combine com rosa e roxo") | FR-015 |
| FR-018 e FR-025 (tom "acolhedor/gentil") | FR-020 |
| FR-021 (paleta rosa e roxo) | FR-013 e FR-014 |
| FR-022 (corações decorativos) | FR-016 |
| FR-023 e FR-024 (Tropi Land e serifa) | FR-017 |
| FR-026 (telas pequenas e decorativos) | FR-008, FR-009, FR-021 e FR-024 |
| FR-028 (bandeiras no seletor de idioma) | FR-019 |
| SC-007, SC-008 e SC-013 (paleta, corações e Tropi Land) | SC-004 e SC-005 |
| `contracts/ui-contract.md` (telas, tokens rosa/roxo, Tropi Land) | contrato de interface a definir no plano desta feature |

## User Scenarios & Testing *(mandatory)*

### User Story 1 - Entender o resultado de uma só vez (Priority: P1)

Depois da análise, a pessoa candidata vê no topo da tela um painel-resumo com a nota global e as três
categorias (Conteúdo, Estrutura e Design) lado a lado, cada uma com sua nota, barra e uma
justificativa curta. Logo abaixo, sem precisar rolar a página inteira, ela acessa a lista de
requisitos da vaga em formato compacto, com status, tipo (obrigatório ou desejável) e uma
justificativa de uma linha, e pode expandir qualquer item para ver a evidência e a dedução completa.

**Why this priority**: é o problema que motivou o redesign. Hoje as justificativas, que são o valor
do produto (Princípio II), ficam longe da nota e exigem rolagem extensa. Resolver isso já entrega o
ganho principal, mesmo antes da nova identidade visual.

**Independent Test**: com um par de vaga e currículo de referência (com ao menos 10 requisitos),
abrir o resultado em uma tela de 1366×768 e verificar que a nota global, as três notas de categoria
e suas justificativas curtas aparecem sem rolar, e que a justificativa completa de qualquer
requisito é alcançada com no máximo uma ação e sem rolar mais de uma altura de tela.

**Acceptance Scenarios**:

1. **Given** uma análise concluída em uma tela larga, **When** o resultado é exibido, **Then** a nota
   global no formato "N/100" e as três categorias, cada uma com nota, barra e justificativa curta,
   aparecem lado a lado na primeira área visível, sem rolagem.
2. **Given** o resultado exibido, **When** a pessoa olha abaixo do painel-resumo, **Then** encontra
   as seções Requisitos, Detalhamento das categorias, Sugestões e Como calculamos organizadas lado a
   lado ou em abas, com Requisitos aberta por padrão.
3. **Given** a seção Requisitos, **When** ela é exibida, **Then** cada requisito ocupa uma linha
   compacta com ícone e rótulo de status, tipo (obrigatório ou desejável), o texto do requisito e
   uma justificativa resumida.
4. **Given** um requisito na lista compacta, **When** a pessoa o expande, **Then** vê o trecho do
   currículo usado como evidência, o tipo de dedução em palavras, o aviso de dedução incerta quando
   houver e a justificativa completa, sem sair da lista.
5. **Given** um requisito sem evidência, **When** ele aparece na lista compacta, **Then** a linha diz
   explicitamente que nenhuma evidência foi encontrada no currículo, sem precisar expandir.
6. **Given** uma categoria no painel-resumo, **When** a pessoa pede o detalhamento, **Then** vê cada
   critério da categoria com os pontos obtidos, os pontos possíveis e a explicação, sem perder de
   vista a nota da categoria.
7. **Given** a lista de requisitos, **When** a pessoa filtra por status (todos, atendidos,
   parciais, não atendidos), **Then** só os requisitos daquele status aparecem e o total de cada
   status fica visível.

---

### User Story 2 - Preencher e analisar sem dúvida sobre o que fazer (Priority: P2)

Na tela de entrada, a pessoa vê a vaga e o currículo lado a lado, sabe em que etapa está
(informar, analisar, resultado), escolhe entre colar o texto ou enviar PDF de forma óbvia e tem um
único botão principal para analisar, com o aviso de privacidade junto dele.

**Why this priority**: o fluxo de entrada já funciona, mas fica numa coluna longa e com várias
mensagens soltas. Torná-lo autoexplicativo melhora a primeira impressão e reduz erros de
preenchimento, mas o ganho é menor do que o da tela de resultado.

**Independent Test**: pedir a pessoas que nunca usaram o simulador que analisem um par de textos de
exemplo sem nenhuma instrução e medir quantas iniciam a análise corretamente na primeira tentativa.

**Acceptance Scenarios**:

1. **Given** uma tela larga, **When** a tela de entrada é exibida, **Then** o campo da vaga e a área
   do currículo aparecem lado a lado, cada um com título, contador de caracteres e limites
   aceitos visíveis.
2. **Given** qualquer etapa, **When** a tela é exibida, **Then** um indicador mostra as três etapas
   (Informar, Analisar, Resultado) e destaca a atual por texto e forma, não só por cor.
3. **Given** a área do currículo, **When** a pessoa escolhe entre "Colar texto" e "Enviar PDF",
   **Then** a opção ativa fica marcada de forma inequívoca e só a entrada correspondente aparece.
4. **Given** a tela de entrada, **When** ela é exibida, **Then** existe uma única ação principal,
   "Analisar", visualmente dominante, com o aviso de envio a serviço de IA externo imediatamente
   ao lado ou acima dela.
5. **Given** uma entrada inválida ou incompleta, **When** a pessoa pede a análise, **Then** a
   mensagem de erro aparece junto do campo com problema, diz o que corrigir e mantém tudo o que foi
   preenchido.
6. **Given** a análise em andamento, **When** ela demora, **Then** a tela mostra a etapa atual da
   análise (lendo, entendendo a vaga, comparando) e impede um segundo envio.

---

### User Story 3 - Uma interface sóbria e profissional (Priority: P3)

Em todas as telas, a pessoa vê uma interface limpa em preto ou carvão, branco, creme e cinzas
quentes, com no máximo uma cor de acento sóbria, tipografia séria e nenhum elemento decorativo.

**Why this priority**: a identidade visual é requisito da constituição 2.0.0, mas pode ser aplicada
e verificada separadamente da reorganização do conteúdo.

**Independent Test**: revisar cada tela nos três idiomas, conferindo paleta, contraste, fontes e
ausência de decoração com uma lista de verificação.

**Acceptance Scenarios**:

1. **Given** qualquer tela, **When** ela é exibida, **Then** as cores de identidade são apenas os
   neutros da paleta e uma cor de acento sóbria, fora as exceções da barra de pontuação e das
   bandeiras.
2. **Given** qualquer tela, **When** ela é exibida, **Then** não há corações, ilustrações nem emojis
   ornamentais.
3. **Given** qualquer texto sobre qualquer fundo, **When** o contraste é medido, **Then** atinge o
   mínimo WCAG 2.1 AA.
4. **Given** um resultado desfavorável, **When** ele é comunicado, **Then** o texto é direto e
   aponta o que melhorar, sem julgamento sobre a pessoa e sem tom infantilizado.

---

### Edge Cases

- **Tela pequena (celular):** o painel-resumo vira empilhamento; cada nota fica imediatamente
  acima da sua justificativa, e a página não rola na horizontal.
- **Muitos requisitos (30 ou mais):** a lista continua compacta e filtrável; o painel-resumo
  continua visível no topo sem ser empurrado para fora pela lista.
- **Justificativas longas:** a linha compacta mostra uma versão resumida (até cerca de duas linhas),
  e o texto completo fica no detalhe expandido; nenhuma informação se perde.
- **Categoria Design não avaliada (currículo colado):** o cartão da categoria mantém o mesmo tamanho
  dos outros, mostra "não avaliada" com a explicação e não exibe barra preenchida.
- **Textos maiores em inglês ou espanhol:** a troca de idioma não quebra o layout do painel nem corta
  rótulos.
- **Fonte não carregada:** a interface usa a alternativa definida, mantendo a hierarquia legível.
- **Zoom do navegador em 200%:** todo o conteúdo continua acessível; colunas viram empilhamento.
- **Nenhum requisito identificado na vaga:** a seção Requisitos diz isso claramente, e as outras
  seções continuam acessíveis.
- **Erro durante a análise:** a pessoa volta à etapa Informar com os dados preservados e a mensagem
  junto do campo ou da ação relacionada.

## Requirements *(mandatory)*

### Functional Requirements

**Resultado condensado**

- **FR-001**: O resultado MUST começar por um painel-resumo com a nota global ("N/100") e as três
  categorias, cada uma com nota, barra e justificativa curta, dispostas lado a lado em telas largas.
  O painel MUST ter forma editorial: números grandes separados por divisórias finas, sem cartões
  com borda.
- **FR-002**: A justificativa curta de cada categoria MUST resumir o resultado daquela categoria
  (por exemplo, quantos critérios foram cumpridos e o principal ponto a melhorar), e não apenas
  descrever o que a categoria mede.
- **FR-003**: Abaixo do painel-resumo, o resultado MUST oferecer as seções Requisitos, Detalhamento
  das categorias, Sugestões e Como calculamos, organizadas em abas ou colunas, com Requisitos
  visível por padrão.
- **FR-004**: A seção Requisitos MUST mostrar os requisitos como uma tabela compacta, com cabeçalho
  de colunas em telas largas, e cada linha com status (só rótulo em texto), tipo (obrigatório ou
  desejável), texto do requisito e justificativa resumida.
- **FR-005**: Cada requisito MUST poder ser expandido no próprio lugar para mostrar a evidência, o
  tipo de dedução, o aviso de dedução incerta quando houver e a justificativa completa.
- **FR-006**: A seção Requisitos MUST permitir filtrar por status e MUST mostrar a contagem de
  requisitos em cada status.
- **FR-007**: As ações "Nova análise" e troca de idioma MUST estar acessíveis no topo do resultado,
  sem rolar até o fim da página.

**Tela de entrada e fluxo**

- **FR-008**: Em telas largas, a vaga e o currículo MUST aparecer lado a lado; em telas estreitas,
  MUST ser empilhados na ordem vaga, currículo, ação.
- **FR-009**: Todas as telas MUST mostrar um indicador das etapas Informar, Analisar e Resultado,
  destacando a atual por texto e forma, não só por cor.
- **FR-010**: A escolha entre colar texto e enviar PDF MUST ser um controle de seleção única com a
  opção ativa marcada de forma inequívoca.
- **FR-011**: Cada campo de entrada MUST mostrar o contador de caracteres e os limites aceitos
  (definidos na 001), e as mensagens de erro MUST aparecer junto do campo ou da ação a que se
  referem.
- **FR-012**: A tela de entrada MUST ter uma única ação principal ("Analisar"), visualmente
  dominante, com o aviso de privacidade (FR-034 da 001) junto dela; durante a análise, a ação MUST
  ficar indisponível e a etapa atual da análise MUST ser exibida.

**Identidade visual**

- **FR-013**: As cores de identidade MUST ser apenas neutros (preto ou carvão, branco, creme ou
  off-white e cinzas quentes) e no máximo uma cor de acento sóbria e dessaturada, usada só em ação
  principal, foco e seleção.
- **FR-014**: Todas as cores MUST vir de um único conjunto central de tokens, e toda combinação de
  texto e fundo MUST atingir o contraste WCAG 2.1 AA.
- **FR-015**: A barra de pontuação MUST usar uma escala de uma única matiz sóbria, do tom claro (nota
  baixa) ao escuro (nota alta), sempre acompanhada do valor numérico, de modo que a nota fique clara
  sem depender da cor. Essa escala MUST NOT ser usada em nenhum outro elemento.
- **FR-016**: A interface MUST NOT ter elementos puramente decorativos (corações, ilustrações,
  emojis, bandeiras). Status de requisitos e de critérios e opções do filtro MUST ser só texto, sem
  ícones nem selos preenchidos. O único símbolo admitido é o indicador de abrir e fechar das linhas
  expansíveis.
- **FR-017**: A tipografia MUST usar no máximo duas famílias de fonte profissionais, com licença
  compatível com o projeto e alternativas definidas, que cubram todos os caracteres dos três
  idiomas, e MUST ter hierarquia clara por tamanho e peso. A fonte "Tropi Land" MUST NOT ser
  usada.
- **FR-018**: Estados de sucesso, aviso e erro MUST ser diferenciados por rótulo em texto, e não só
  pela cor.
- **FR-019**: O seletor de idioma MUST mostrar só as siglas PT, EN e ES em texto, lado a lado no
  topo de todas as telas, sem bandeiras. A sigla ativa MUST ser indicada por peso e sublinhado (não
  só por cor) e cada sigla MUST trazer o nome do idioma como dica (tooltip).

**Tom e acessibilidade**

- **FR-020**: Todo texto voltado à pessoa usuária MUST ter tom profissional, direto e respeitoso,
  nos três idiomas; resultados desfavoráveis MUST ser apresentados como pontos de melhoria
  concretos, sem julgamento sobre a pessoa e sem diminutivos ou expressões infantilizadas. Textos
  MUST ser secos e informativos, sem voz de assistente: sem interjeições ("Opa", "Pronto!"),
  perguntas retóricas ("Que tal...?"), convites ("Descubra...") nem exclamações.
- **FR-021**: A interface MUST ser utilizável de 360 px de largura a telas largas, sem rolagem
  horizontal; em telas estreitas, cada nota MUST ficar imediatamente junto da sua justificativa.
- **FR-022**: Todos os controles (abas, filtros, expansões, seleção de modo, idioma) MUST ser
  operáveis por teclado, ter nome acessível e indicar foco de forma visível; o estado expandido ou
  selecionado MUST ser anunciado a leitores de tela.
- **FR-023**: O redesign MUST NOT alterar notas, status, justificativas, textos de regra ou
  comportamento de idioma e privacidade definidos na feature 001; toda informação exibida hoje
  MUST continuar disponível na nova interface.
- **FR-024**: Em telas de até 640 px, a interface MUST ter layout próprio para celular: cabeçalho em
  uma linha (nome do app e seletor de idioma); nota geral em largura total; categorias em lista
  (nome, nota e linha curta em cada uma); abas roláveis na horizontal; cada requisito em blocos
  empilhados (status e tipo, depois o texto, depois o resumo); botões e linhas com área de toque de
  pelo menos 44 px de altura.

### Key Entities *(include if feature involves data)*

Esta feature não cria dados novos; reorganiza a apresentação do **Resultado da Análise** da 001.

- **Painel-resumo**: a nota global e as três categorias, cada uma com nota, barra e justificativa
  curta.
- **Linha de requisito**: a forma compacta de um requisito (status, tipo, texto, justificativa
  resumida), com um detalhe expansível (evidência, dedução, certeza, justificativa completa).
- **Etapa do fluxo**: Informar, Analisar ou Resultado, mostrada no indicador de etapas.
- **Tokens de identidade**: o conjunto central de cores, fontes e espaçamentos de que toda a
  interface depende.

## Success Criteria *(mandatory)*

### Measurable Outcomes

- **SC-001**: Em uma tela de 1366×768 com zoom de 100%, a nota global e as três categorias com nota
  e justificativa curta ficam totalmente visíveis sem rolagem, nos três idiomas, em 100% dos casos
  de teste.
- **SC-002**: Para o par de textos de referência com 15 requisitos, a pessoa chega à justificativa
  completa de qualquer requisito com no máximo uma ação a partir do topo do resultado, e a lista
  compacta com os 15 requisitos ocupa no máximo duas alturas de tela.
- **SC-003**: Para o mesmo par de textos de referência, a altura total da tela de resultado é ao
  menos 50% menor que a da interface da feature 001.
- **SC-004**: Em revisão de todas as telas, 100% das cores usadas vêm dos tokens centrais, 100% das
  combinações de texto e fundo atingem WCAG 2.1 AA, e não há nenhuma cor fora da paleta além da
  escala da barra de pontuação.
- **SC-005**: Em revisão de todas as telas, há zero elementos decorativos e no máximo duas famílias
  de fonte.
- **SC-006**: Em teste com ao menos 5 pessoas que nunca usaram o simulador, ao menos 90% iniciam a
  análise corretamente na primeira tentativa, sem ajuda.
- **SC-007**: No mesmo teste, ao menos 90% das pessoas encontram a justificativa de um requisito
  indicado em menos de 15 segundos a partir da exibição do resultado.
- **SC-008**: Em 360 px de largura, nenhuma tela rola na horizontal e, em 100% dos casos, cada nota
  aparece junto da sua justificativa.
- **SC-010**: Em 375×812 (celular), o cabeçalho ocupa uma linha, a nota geral aparece sem rolar e
  todos os botões, abas, opções do filtro e linhas de requisito têm ao menos 44 px de altura.
- **SC-011**: Em revisão de todas as telas nos três idiomas, há zero ícones de status, selos
  preenchidos, bandeiras e frases com voz de assistente (lista do FR-020).
- **SC-009**: Para os mesmos textos de entrada, as notas, os status e as justificativas exibidos são
  idênticos aos da interface da feature 001 em 100% dos casos de teste.

## Assumptions

- **Organização abaixo do painel:** a descrição admite colunas ou abas. Assume-se abas em telas
  largas e médias, com Requisitos aberta por padrão, porque dão a mesma largura a qualquer seção e
  evitam colunas estreitas com texto longo. O plano pode ajustar isso desde que SC-001 a SC-003
  sejam cumpridos.
- **Justificativa curta da categoria:** é gerada a partir dos critérios já calculados pela 001 (por
  exemplo, "4 de 6 critérios cumpridos; falta seção de experiência"), por regras fixas, sem novas
  chamadas ao modelo de IA, para manter o Princípio I.
- **Justificativa resumida do requisito:** é um recorte da justificativa completa (as primeiras
  frases, até cerca de duas linhas), não um novo texto gerado, para não criar duas versões que
  possam se contradizer.
- **Paleta e fontes exatas:** os tons exatos de neutros, a cor de acento e as famílias de fonte são
  escolhidos no design, dentro das regras do FR-013 a FR-017. Como referência, uma cor de acento
  sóbria pode ser azul petróleo, verde-oliva escuro ou terracota dessaturado, e a escala da barra
  pode usar a mesma matiz.
- **Tela larga de referência:** 1366×768 é usada como resolução de referência por ser a menor
  resolução comum de notebooks.
- **Mesma tecnologia de interface:** o redesign mantém a plataforma atual do app; mudar de
  plataforma está fora do escopo.
- **Textos novos:** rótulos novos (etapas, filtros, abas, resumos) entram nos três idiomas, seguindo
  o FR-033 da 001.
- **Fora do escopo:** exportar o resultado (PDF, impressão), modo escuro e histórico de análises.

## Conformidade com a Constituição

Constituição v2.0.0 (`.specify/memory/constitution.md`).

- **Princípio I, Transparência Algorítmica:** mantido. A seção Como calculamos e o detalhamento das
  categorias continuam exibindo regras e pesos (FR-003), as justificativas curtas são derivadas por
  regras fixas (Assumptions) e o redesign não altera nenhuma nota (FR-023, SC-009).
- **Princípio II, Explicabilidade por Dedução Lógica:** reforçado. Status, evidência, dedução e
  ausência de evidência continuam por requisito (FR-004, FR-005), agora mais próximos da nota
  (FR-001, SC-001, SC-002).
- **Princípio III, Identidade Visual Sóbria e Profissional:** atendido pelos FR-013 a FR-015,
  FR-018 e FR-019, com verificação em SC-004 e SC-011.
- **Princípio IV, Clareza, Densidade e Intuitividade:** atendido pelos FR-001 a FR-012, FR-016, FR-017, FR-020 e FR-024, com verificação em SC-001 a SC-003, SC-005 a
  SC-008, SC-010 e SC-011.
- **Restrições de Interface:** idiomas (FR-023 e Assumptions), acessibilidade (FR-022),
  responsividade (FR-021) e justificativas no resultado principal (FR-001 a FR-005).
