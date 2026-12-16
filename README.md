# Simulador de ATS 

Simulador de análise de currículo com **transparência algorítmica**. A pessoa cola (ou envia em PDF) o
currículo, cola a vaga e recebe:

- uma **nota geral** (`N/100`) em destaque, com barra de progresso segmentada;
- notas por **categoria** (Conteúdo, Estrutura e Design), cada uma com uma linha que explica a nota (por exemplo,
  "7 de 8 critérios cumpridos. A melhorar: ...");
- para **cada requisito da vaga**: status, trecho do currículo que o sustenta, a dedução lógica entre os dois e
  uma explicação em linguagem simples. Exemplo: "licenciatura concluída" cumpre "licenciatura em curso".

A interface é sóbria: fundo creme, texto carvão, um único acento em azul petróleo e as fontes Inter (texto) e
Source Serif 4 (títulos e notas), sem decoração nem ícones. O resultado cabe na largura da tela: um painel com a nota
geral e as três categorias lado a lado e, logo abaixo, os requisitos numa tabela compacta, em que cada linha abre
para mostrar a evidência e a justificativa completa. Há um layout próprio para celular. O texto original é em
português do Brasil, com tradução opcional para inglês e espanhol pelas siglas PT, EN e ES no topo.

## Passo a passo para rodar

### 1. Pré-requisitos

- **Python 3.11 ou mais novo** (`python3 --version`).
- **uv**, o gerenciador de pacotes: <https://docs.astral.sh/uv/getting-started/installation/>
  (Linux e macOS: `curl -LsSf https://astral.sh/uv/install.sh | sh`; Windows: `winget install astral-sh.uv`).

### 2. Abrir a pasta do projeto

```bash
cd simulador-ats
```

### 3. Instalar as dependências

```bash
uv venv
uv pip install -e ".[dev]"
```

### 4. Configurar a chave do Gemini

Crie uma chave gratuita em <https://aistudio.google.com/apikey> e guarde-a **em um destes lugares** (o primeiro
que existir vale):

| Opção | Como |
|---|---|
| Arquivo local (recomendado) | crie `.streamlit/secrets.toml` com `GEMINI_API_KEY = "sua-chave"` |
| Variável de ambiente (Linux/macOS) | `export GEMINI_API_KEY="sua-chave"` |
| Variável de ambiente (Windows PowerShell) | `$env:GEMINI_API_KEY = "sua-chave"` |

O arquivo `.streamlit/secrets.toml` já está no `.gitignore`. **Nunca coloque a chave no código nem envie o arquivo
ao repositório.** Sem chave, o app abre e mostra uma mensagem explicando o que falta.

### 5. Iniciar o app

```bash
uv run streamlit run app.py
```

O navegador abre em <http://localhost:8501>. Para parar, use `Ctrl+C` no terminal.

### 6. Usar

1. Cole o **texto da vaga** (com os requisitos).
2. Escolha **Colar o texto** ou **Enviar um PDF** para o currículo (até 10 páginas e 5 MB, com texto selecionável).
3. Leia o aviso de privacidade e clique em **Analisar**.
4. Veja no topo a nota geral e as categorias, cada uma com a linha que explica a nota.
5. Na aba **Requisitos**, filtre por status e clique numa linha para ver o trecho do currículo, a relação e a
   justificativa completa. As abas **Categorias**, **Como melhorar** e **Como calculamos** trazem o detalhamento
   dos critérios, as sugestões e as regras da nota.
6. Troque o idioma pelas siglas PT, EN e ES no topo. A nota não muda, só os textos.
7. Use **Nova análise** para começar de novo.

### Sem chave (demonstração)

```bash
ATS_LLM=fake uv run streamlit run app.py        # Windows PowerShell: $env:ATS_LLM="fake"; uv run streamlit run app.py
```

Usa um avaliador simples por palavras, só para conhecer a interface. Ele **não** faz a análise semântica real.

### Problemas comuns

| Mensagem no app | O que fazer |
|---|---|
| "A chave de acesso ao serviço de IA não está configurada" | refaça o passo 4 e reinicie o app |
| "O serviço de análise está indisponível no momento" | é um pico de demanda do Google; o app já tenta de novo algumas vezes, aguarde e clique em Analisar |
| "O limite gratuito de uso da API foi atingido por hoje" | espere o dia seguinte ou troque de modelo (veja abaixo) |
| PDF "sem texto legível" | o PDF é uma imagem escaneada ou tem senha; cole o texto do currículo |

## Escolher o modelo

O padrão é o `gemini-3.1-flash-lite`: rápido (2 a 3 s por chamada) e com cota gratuita maior. Para outro modelo:

```bash
export ATS_MODEL="gemini-3.6-flash"      # mais capaz, mas com cota gratuita de só 20 requisições por dia
```

## Como funciona (resumo)

| Etapa | Quem faz | Observação |
|---|---|---|
| Ler o PDF | PyMuPDF | texto em ordem de leitura e métricas de layout |
| Entender a vaga e julgar cada requisito | Google Gemini | resposta em JSON validado por esquema; evidência conferida em código |
| Todas as notas | Código Python | rubrica publicada na tela (`specs/.../contracts/scoring-rubric.md`) |
| Traduzir as explicações | Google Gemini | só sob demanda; nota, status e evidência não mudam |

A nota é sempre calculada por regras fixas a partir dos vereditos. As chamadas ao modelo usam temperatura 0 e
semente fixa; em 5 execuções independentes do mesmo par de textos, os vereditos foram idênticos. Ainda assim o modelo
pode variar levemente entre sessões, e dentro da mesma sessão repetir a análise devolve exatamente o mesmo resultado.
Veja o Princípio I em `.specify/memory/constitution.md`.

## Testes

```bash
uv run pytest                                   # unitários, contrato, integração (cliente falso) e telas
uv run pytest -m live -s                        # com o Gemini real: precisão semântica e estabilidade (usa a cota)
uv run ruff check . && uv run ruff format .
```

## Privacidade

O texto da vaga e do currículo é enviado ao **Google Gemini** para a análise, e a tela avisa isso antes de
"Analisar". O app não grava nada em disco: currículo, vaga e resultado vivem só na memória da sessão, e os logs guardam
apenas metadados (tamanhos e durações). No plano gratuito, o Google pode usar os dados enviados para melhorar seus
produtos; para currículos reais, prefira um plano pago.

## Estrutura

```text
app.py                    # ponto de entrada do Streamlit
src/ats/domain/           # modelos (pydantic) e erros
src/ats/ingest/           # texto colado, PDF e chunking
src/ats/analysis/         # LLM (Gemini), requisitos, julgamento, notas (rubrica), tradução, pipeline
src/ats/i18n/             # textos em pt_BR, en e es
src/ats/ui/               # tokens de cor e fonte, tema, modelos de apresentação e componentes das telas
static/fonts/             # Inter e Source Serif 4 (SIL OFL)
specs/                    # especificação, plano, tarefas e contratos (Spec Kit)
docs/prints/              # capturas de tela usadas neste README
```

## Especificação (Spec Driven Development)

O projeto foi desenvolvido com o [GitHub Spec Kit](https://github.com/github/spec-kit): cada mudança passa por
constituição, especificação, plano, tarefas e implementação, nessa ordem.

| Artefato | O que define |
|---|---|
| [Constituição](.specify/memory/constitution.md) (v2.1.0) | princípios do projeto: transparência algorítmica, explicabilidade, identidade visual sóbria e clareza da interface |
| [001 - Simulador de análise de currículo](specs/001-simulador-analise-curriculo/spec.md) | entradas, análise semântica, nota, explicações, idiomas e privacidade |
| [002 - Redesign da interface](specs/002-redesign-interface/spec.md) | identidade sóbria, resultado condensado, layout para celular; substitui a parte de interface da 001 |

Cada pasta em `specs/` traz também o plano (`plan.md`), as decisões (`research.md`), os contratos
(`contracts/`), as tarefas (`tasks.md`) e o roteiro de validação (`quickstart.md`). No redesign, a tela de resultado
do par de referência caiu de 6.647 px para 1.625 px de altura em 1366×768 (medidas em
[quickstart.md](specs/002-redesign-interface/quickstart.md)).

## Licenças e créditos

- **Inter** e **Source Serif 4**: SIL Open Font License (`static/fonts/Inter-OFL.txt` e
  `static/fonts/SourceSerif4-OFL.txt`).
- **PyMuPDF**: AGPL-3.0. Adequado a um trabalho acadêmico não publicado. Para publicar, troque por `pdfplumber` (MIT).
- **Tropi Land** (`font/tropi_land.zip`): usada na primeira versão da interface e não mais carregada pelo app. Era a
  versão *Demo* da HansCo Studio, com licença de uso pessoal.

***
## Walkthrough

Análise de exemplo com uma vaga de Analista de Dados (15 requisitos) e o currículo de
`tests/fixtures/resume_15_req.txt`.

**Entrada.** Texto da vaga e currículo colado ou em PDF; idioma no topo.

![Tela de entrada](docs/prints/desktop-entrada.png)

**Resultado.** Nota geral e categorias lado a lado, cada uma com a linha que explica a nota; abaixo, a tabela de
requisitos com filtro por status.

![Tela de resultado](docs/prints/desktop-resultado.png)

**Requisitos.** Cada linha abre no lugar e mostra o trecho do currículo, a relação com o requisito e a justificativa
completa.

![Requisitos com detalhes abertos](docs/prints/desktop-requisitos.png)

**Celular.** Cabeçalho numa linha, categorias em lista e requisitos em blocos.

<p>
  <img src="docs/prints/celular-resultado.png" alt="Resultado no celular" width="300">
  <img src="docs/prints/celular-requisitos.png" alt="Requisitos no celular" width="300">
</p>
