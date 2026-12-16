# Quickstart: validar o redesign da interface

Roteiro de execução e de validação. O layout está em [contracts/ui-contract.md](contracts/ui-contract.md),
os modelos de apresentação em [data-model.md](data-model.md) e as decisões em [research.md](research.md).
A preparação do ambiente e a chave de API são as mesmas do
[quickstart da 001](../001-simulador-analise-curriculo/quickstart.md); este guia não traz código.

## Pré-requisitos

- Ambiente da 001 funcionando (`uv pip install -e ".[dev]"`).
- Fontes Inter e Source Serif 4 (TTF, licença OFL) em `static/fonts/`, com os textos de licença.
- Um navegador de desktop com ferramentas de desenvolvedor, para as medidas de tela.
- Par de textos de referência: `tests/fixtures/job_licenciatura.txt` e
  `tests/fixtures/resume_licenciatura.txt`, mais um par com 15 requisitos (criado nas tarefas,
  em `tests/fixtures/job_15_req.txt`), analisados com o cliente falso para o resultado ser sempre o mesmo.

## Passo 0: medir a interface atual (antes de implementar)

Necessário para SC-003. Na interface da 001, com o par de 15 requisitos (`job_15_req.txt` e
`resume_15_req.txt`, com o `FakeLlmClient` carregando `extract_15_req.json` e `match_15_req.json`):

1. Rodar o app, abrir em janela de 1366×768 com zoom de 100% e analisar o par.
2. No console do navegador, anotar `document.querySelector('[data-testid="stMain"]').scrollHeight` da tela de
   resultado, com todos os expansores fechados. (O Streamlit rola dentro de `stMain`; o
   `document.documentElement.scrollHeight` fica igual à altura da janela.)
3. Registrar o valor abaixo, com a data e o commit.

| Medida | Valor | Data | Commit |
|---|---|---|---|
| Altura do resultado na 001 (px) | 6647 (cerca de 8,7 alturas de tela) | 2026-12-16 | 34b24e1 |

## Resultados registrados

| Medida (1366×768, par de 15 requisitos, PT) | Meta | Valor | Data |
|---|---|---|---|
| Fim do painel-resumo (`getBoundingClientRect().bottom`) | ≤ 768 px | 536 px | 2026-12-16 |
| Altura da lista de 15 linhas fechadas | ≤ 1536 px (2 telas) | 994 px | 2026-12-16 |
| Altura de `stMain` no resultado | ≤ 50% de 6647 (3323 px) | 1697 px (26%) | 2026-12-16 |
| Rolagem horizontal em 360 px | nenhuma | nenhuma | 2026-12-16 |

Medidas feitas depois da US1 (MVP). EN e ES, teclado e zoom de 200% ficam para a fase de polimento.

Depois da revisão da prévia (Phase 5b, layout editorial, sem ícones nem bandeiras):

| Medida | Meta | Valor | Data |
|---|---|---|---|
| 1366×768: fim do painel-resumo | ≤ 768 px | 426 px | 2026-12-16 |
| 1366×768: altura de `stMain` no resultado | ≤ 3323 px | 1625 px (24%) | 2026-12-16 |
| 375×812: altura do cabeçalho (nome + PT EN ES numa linha) | uma linha | 44 px | 2026-12-16 |
| 375×812: fim da nota geral | ≤ 812 px | 386 px | 2026-12-16 |
| 375×812: controles do app com menos de 44 px | nenhum | nenhum (só a seta de rolar abas, do próprio Streamlit, tem 40 px) | 2026-12-16 |
| 375×812: rolagem horizontal | nenhuma | nenhuma | 2026-12-16 |

## Executar

```bash
uv run python scripts/sync_theme.py
```

```bash
uv run streamlit run app.py
```

## Testes automáticos

```bash
uv run pytest
```

Os testes de análise, nota, i18n e privacidade da 001 devem passar sem mudança (SC-009). Os testes de
tema, fontes e fluxo de tela são os atualizados pela feature (research R13).

## Cenários de validação

### V1. Resultado de uma vez (US1; SC-001, SC-002, SC-003)

1. Janela de 1366×768, zoom 100%. Analisar o par de 15 requisitos.
2. **Esperado**: nota geral e os três cartões de categoria, cada um com nota, barra e linha curta,
   visíveis sem rolar. No console, `getBoundingClientRect().bottom` do painel ≤ 768.
3. A aba Requisitos está aberta; as 15 linhas ocupam no máximo duas alturas de tela.
4. Clicar (ou Enter) numa linha: ela abre no lugar, com evidência, dedução e justificativa completa.
5. Anotar a altura de `stMain` (mesmo comando do Passo 0) e comparar com o Passo 0: **esperado ≤ 50%**.
6. Repetir 1 e 2 em inglês e em espanhol.

### V2. Filtro e linha sem evidência (US1, cenários 5 e 7)

1. Analisar `job_sem_evidencia.txt` com o currículo de referência.
2. **Esperado**: a linha do requisito sem evidência diz isso já no resumo, sem expandir.
3. Escolher cada opção do filtro: as contagens batem com as linhas mostradas; opção com 0 mostra a
   mensagem de filtro vazio.

### V3. Entrada intuitiva (US2; SC-006)

1. Tela larga: vaga e currículo lado a lado; contadores e limites sob cada campo.
2. Indicador de etapas em "Informar"; ao analisar, passa a "Analisar"; no fim, "Resultado".
3. Trocar entre "Colar texto" e "Enviar PDF": só a entrada do modo ativo aparece, sem perder o texto.
4. Analisar com a vaga curta demais: o erro aparece sob o campo da vaga e o texto é mantido.
5. Teste com pessoas: entregar o par de exemplo a 5 pessoas que nunca usaram o app, sem instruções;
   **esperado**: ao menos 90% iniciam a análise certa na primeira tentativa e encontram a
   justificativa de um requisito indicado em menos de 15 s (SC-007).

### V4. Identidade sóbria (US3; SC-004, SC-005)

1. `uv run pytest tests/unit/test_theme_tokens.py`: cores só dos tokens; contrastes AA.
2. Revisar cada tela nos três idiomas: sem corações, ilustrações ou emojis ornamentais; só Inter e
   Source Serif 4 (aba "Computed" das ferramentas do navegador, propriedade `font-family`).
3. Status, avisos e erros têm ícone e rótulo; nada depende só da cor (testar com o simulador de
   daltonismo das ferramentas do navegador).

### V5. Telas estreitas e acessibilidade (SC-008; FR-021, FR-022)

1. Largura de 360 px: nenhuma rolagem horizontal; cada cartão de categoria mantém nota, barra e
   linha curta juntas; linhas de requisito em duas linhas.
2. Zoom de 200% em 1366 px: tudo acessível, colunas empilhadas.
3. Só teclado: Tab percorre idioma, modo do currículo, campos, Analisar, abas, filtro e linhas;
   foco sempre visível; Enter abre e fecha linhas.

### V6. Nada mudou na análise (SC-009)

1. Com o cliente falso, analisar os pares de referência e comparar notas, status e justificativas com
   os valores esperados dos testes da 001.
2. **Esperado**: idênticos em 100% dos casos (os testes de integração da 001 cobrem isso).
