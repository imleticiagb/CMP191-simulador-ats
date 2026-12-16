<!--
Sync Impact Report
- Version change: 1.2.0 → 2.0.0
- Bump rationale: MAJOR. Os Princípios III e IV foram redefinidos de forma incompatível: a
  identidade em rosa e roxo e a estética fofa com corações passam a ser proibidas, e uma interface
  rosa e fofa que cumpria a versão 1.2.0 deixa de cumprir a 2.0.0.
- Modified principles:
  - III. Paleta Estrita em Rosa e Roxo → III. Identidade Visual Sóbria e Profissional
    (neutros preto, branco, creme e cinzas quentes, com no máximo uma cor de acento sóbria;
    exceções da barra de pontuação e das bandeiras mantidas, a barra agora em tons sóbrios).
  - IV. Estética Fofa e Acolhedora → IV. Clareza, Densidade e Intuitividade
    (sem decoração; tipografia séria; resultado condensado e visível sem rolagem longa;
    tom respeitoso e construtivo, mas profissional e direto).
- Added sections: nenhuma
- Removed sections: nenhuma (regra da fonte "Tropi Land" removida das Restrições de Interface)
- Modified sections:
  - Restrições de Interface e Conteúdo: sem "Tropi Land"; regra de decorativos trocada por regra
    geral de acessibilidade; justificativas visíveis sem rolagem extensa.
  - Fluxo de Desenvolvimento e Verificação: referência aos Princípios III e IV atualizada.
- Artefatos dependentes:
  - specs/001-simulador-analise-curriculo: US4, FR-021 a FR-026 e contracts/ui-contract.md
    (tokens rosa/roxo, Tropi Land, corações) ficam superados pela feature 002 de redesign de
    interface, a especificar em seguida. As demais regras da 001 (análise, nota, i18n,
    privacidade) continuam valendo.
  - .specify/templates/*: nenhuma mudança necessária (leem a constituição em tempo de execução).
- Deferred / TODOs: especificar a feature 002 (redesign de interface) e marcar na 001 os FRs
  superados.
-->

# Simulador de ATS Constitution

## Core Principles

### I. Transparência Algorítmica

O produto existe para tornar visível o que um ATS faz. Nenhuma etapa da análise pode ser uma
"caixa-preta": todo critério, peso e regra que influencia o resultado MUST ser exibido à pessoa
candidata em linguagem compreensível. Nenhum resultado MAY ser apresentado sem que a pessoa
consiga ver como ele foi obtido.

Reprodutibilidade, em três regras:

1. A nota de cada categoria e a nota global MUST ser calculadas por regras fixas e publicadas a
   partir dos vereditos, de modo que os mesmos vereditos sempre gerem a mesma nota.
2. Dentro da mesma sessão, repetir a análise com os mesmos textos de vaga e currículo MUST
   devolver exatamente o mesmo resultado e as mesmas justificativas.
3. Os vereditos gerados por modelo de linguagem MAY variar entre sessões. Essa variação MUST ser
   medida e informada, e nunca escondida. Nenhum resultado MAY ser guardado em disco para forçar
   a repetição.

Racional: a proposta do simulador é dar à pessoa candidata poder de compreensão. Um resultado
sem visibilidade das regras contradiz o propósito do projeto. Os modelos de linguagem atuais não
permitem fixar a amostragem, e guardar resultados contraria a privacidade; por isso o
determinismo é exigido onde é possível garantir (regras de nota e repetição na sessão), e a
incerteza restante é declarada em vez de prometer o que não se cumpre.

### II. Explicabilidade por Dedução Lógica

Toda análise de correspondência entre os requisitos da vaga e o currículo MUST ser explicável.
Para cada requisito da vaga, o simulador MUST informar: (a) se foi considerado atendido,
parcialmente atendido ou não atendido; (b) qual trecho do currículo sustentou essa conclusão,
quando houver; e (c) qual dedução lógica ligou o trecho ao requisito (por exemplo, correspondência
exata, sinônimo ou termo relacionado). Quando nenhuma evidência for encontrada, o simulador MUST
dizer isso explicitamente, em vez de omitir o requisito. Pontuações agregadas MUST poder ser
decompostas até essas justificativas individuais. Os textos de justificativa MUST ser escritos
para a pessoa candidata, sem jargão técnico não explicado.

Racional: uma nota sem justificativa não ajuda ninguém a melhorar o currículo. A dedução
explícita é o que transforma a análise em aprendizado.

### III. Identidade Visual Sóbria e Profissional

A interface MUST usar como cores de identidade apenas neutros (preto ou carvão, branco, creme ou
off-white e cinzas quentes) e, no máximo, uma única cor de acento sóbria e dessaturada, usada com
moderação para ação principal, foco e seleção. Nenhuma outra matiz MAY ser usada como cor de
identidade. Estados de sucesso, aviso e erro MUST ser diferenciados por ícone e rótulo, e nunca
só pela cor; MAY usar variações discretas de tom para reforço. As cores MUST ser definidas em um
único conjunto central de tokens, para que nenhum componente use valores avulsos. Toda
combinação de texto e fundo MUST atingir no mínimo o contraste WCAG 2.1 AA (4,5:1 para texto
normal, 3:1 para texto grande e elementos gráficos).

Exceções (as únicas permitidas; qualquer outra cor fora da paleta continua proibida e só pode
ser admitida por emenda desta constituição):

1. **Escala de dados da barra de pontuação.** A barra de pontuação MAY usar uma escala de uma
   única matiz sóbria, do tom claro (nota baixa) ao escuro (nota alta), definida no design. Essa
   escala é de dados, não de identidade, e MUST NOT ser usada em nenhum outro elemento. A barra
   MUST vir sempre acompanhada do valor numérico, e a informação MUST NOT depender só da cor.
2. **Bandeiras do seletor de idioma.** As bandeiras do Brasil, dos Estados Unidos e da Espanha
   MAY manter suas cores próprias, como símbolos informativos. Cada bandeira MUST ter nome de
   idioma acessível e indicação de qual está ativa que não dependa só da cor.

Racional: o simulador é uma ferramenta de apoio a decisões profissionais e precisa transmitir
seriedade e confiança. Uma paleta neutra e restrita tira o foco da decoração e o põe no
resultado. Centralizar os tokens torna a regra verificável, e o contraste mínimo impede que a
sobriedade vire baixa legibilidade.

### IV. Clareza, Densidade e Intuitividade

A interface MUST NOT ter elementos puramente decorativos (corações, ilustrações, emojis
ornamentais). A tipografia MUST ser séria e profissional, com no máximo duas famílias (uma para
títulos e outra para texto, ou uma só) e hierarquia clara por tamanho e peso. O layout MUST
aproveitar a largura da tela: em telas largas, a nota global, as notas por categoria e as
justificativas MUST ficar visíveis sem rolagem longa, organizadas em colunas, abas ou tabela
compacta, com detalhes adicionais expansíveis sob demanda. O fluxo MUST ser autoexplicativo:
cada tela tem uma ação principal evidente, e a pessoa sabe a cada momento em que etapa está e o
que fazer em seguida. O tom dos textos MUST ser profissional, direto e respeitoso; resultados
desfavoráveis e requisitos não atendidos MUST ser comunicados como pontos de melhoria
concretos, nunca como julgamento sobre a pessoa.

Racional: o principal problema da interface anterior era a dispersão: as justificativas, que são
o valor do produto (Princípio II), ficavam longe da nota e exigiam rolagem extensa. Densidade
bem organizada e um fluxo óbvio tornam a explicação mais fácil de usar do que a decoração
tornava o processo agradável.

## Restrições de Interface e Conteúdo

- O português do Brasil é o idioma original e padrão de todo texto voltado à pessoa usuária, e
  todo texto MUST existir em português do Brasil.
- Traduções opcionais para inglês e espanhol são permitidas, escolhidas por bandeirinhas (Brasil,
  Estados Unidos e Espanha). A tradução MUST NOT alterar a pontuação, o status dos requisitos
  nem o resultado da análise.
- Fontes MUST ter licença compatível com o uso do projeto (por exemplo, SIL Open Font License)
  e MUST ter alternativas definidas para quando não carregarem.
- A interface MUST ser acessível: navegável por teclado, com rótulos e nomes acessíveis em todos
  os controles, foco visível e informações de análise disponíveis como texto (nunca só em imagem
  ou cor).
- A interface MUST ser utilizável em telas pequenas e grandes; em telas pequenas, colunas MAY
  virar empilhamento, mantendo a nota e as justificativas próximas.
- Explicações e justificativas MUST fazer parte do resultado principal, próximas da nota a que
  se referem e visíveis sem rolagem extensa, e nunca escondidas em telas secundárias difíceis de
  encontrar.

## Fluxo de Desenvolvimento e Verificação

- Toda especificação de funcionalidade (`spec.md`) MUST declarar como atende aos Princípios I e
  II, ou justificar por que não se aplica.
- Toda mudança de interface MUST ser conferida contra os Princípios III (paleta, tokens e
  contraste) e IV (sem decoração, densidade, fluxo e tom) antes de ser considerada concluída.
- Regras de correspondência MUST ter testes que verifiquem tanto o resultado quanto a
  justificativa gerada, incluindo o caso de requisito sem evidência.
- O plano de implementação (`plan.md`) MUST incluir uma verificação de conformidade com esta
  constituição, e violações MUST ser registradas e justificadas.

## Governance

Esta constituição prevalece sobre outras práticas do projeto. Emendas MUST ser feitas por
alteração deste arquivo, com registro do motivo, atualização da versão e da data de emenda, e
revisão dos artefatos dependentes (especificações, planos e tarefas) para manter a coerência.

Política de versionamento (semântico):
- MAJOR: remoção ou redefinição incompatível de princípio ou regra de governança.
- MINOR: novo princípio ou seção, ou ampliação relevante de uma orientação existente.
- PATCH: esclarecimentos, ajustes de redação e correções sem mudança de significado.

Revisão de conformidade: toda revisão de especificação, plano e implementação MUST verificar a
aderência aos princípios acima. Complexidade ou desvios MUST ser justificados por escrito.

**Version**: 2.0.0 | **Ratified**: 2026-09-19 | **Last Amended**: 2026-12-16
