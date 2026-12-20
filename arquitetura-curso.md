# Curso de Arquitetura de IA Agêntica — construindo um agente de programação

Base: catálogo de 78 vídeos do canal Ronnald Hawk (`catalogo.json`). Cada conceito teórico é linkado ao vídeo de referência (título e URL exatos do catálogo) e cada módulo entrega uma peça real do mesmo projeto: um **agente de programação funcional**, construído incrementalmente. Ao final, o aluno tem o projeto completo, avaliado e em produção.

**Formato:** 15 módulos · 81 aulas (1 por vídeo de referência + 1 laboratório por módulo) · vídeos somam 1387 min (23.1 h) · laboratórios estimados em 84 h · **carga total estimada ≈ 107 h** (sem contar o capstone fora do laboratório do Módulo 14).

## Stack recomendada (justificada pelos vídeos)

- **Python + LangGraph** como grafo/runtime do loop e **LangChain 1.0** como base de ferramentas/middleware — a dupla defendida nos vídeos de arquitetura e na stack de clientes do canal; fundamentos primeiro, framework depois (Módulos 1–3).
- **Postgres + pgvector** como única camada de dados: sessões, memória, RAG híbrido, filas (Postgres-first, Módulos 5–6 e 13).
- **MCP** para expor ferramentas de código de forma reutilizável (Módulo 3).
- **Langfuse** para tracing e **evaluators/LLM-as-judge** próprios para qualidade (Módulos 9–10).
- **OpenRouter** (pool de provedores, fallback, retenção/LGPD) + modelo local opcional para etapas baratas; roteamento por etapa (Módulo 11).
- **AG-UI/A2UI** para interface de produto com streaming e aprovação (Módulo 12); **Docker + IaC** e orquestração tipo **Kestra** para deploy/always-on (Módulo 13).
- **Guardrails em camadas** (entrada/ferramenta/saída/HITL) como middleware, não como prompt (Módulo 8).

## O que deliberadamente fica fora

- Treinar/fine-tunar modelos e matemática de transformers: o curso é arquitetura de sistemas com LLMs, não ML de base.
- Frameworks concorrentes em profundidade (CrewAI, AutoGen, Agno, ADK, OpenAI SDK): aparecem como contraste nos vídeos, sem laboratório próprio.
- n8n/low-code como núcleo: o canal abandona essa rota para clientes de alto valor; automação entra via código + Kestra.
- Geração de imagem/vídeo e nicho/carreira/negócios: vídeos complementares listados ao final, fora da trilha do projeto.
- Sandbox de SO completo e multi-tenant comercial pleno: o deploy cobre isolamento básico e IaC; endurecimento vira trilha avançada.

## Módulos

### Módulo 0 — Fundamentos: sistema, não modelo

- **Pré-requisitos:** Python intermediário, Git, linha de comando, noção de API HTTP
- **Objetivo:** Enquadrar o agente de programação como sistema de engenharia aplicado a um problema, não como chatbot.
- **Conceitos:** Problema-pessoa-tarefa; engenharia de IA aplicada; sistema vs modelo; anti-hype; responsabilidade vertical
- **Vídeos de referência:**
  - [The ONLY AI framework that matters](https://www.youtube.com/watch?v=E3TApYXmAa4) (23 min)
  - [What is Applied AI Engineering?](https://www.youtube.com/watch?v=R466cydxUJ8) (23 min)
  - [How to be a GOOD AI Engineer](https://www.youtube.com/watch?v=wA3fhonKEyw) (18 min)
  - [Engenharia de IA: O Manual para Parar de Brincar](https://www.youtube.com/watch?v=qJeDPgTEfp0) (23 min)
  - [3 Lies About AI Systems | Avoid or Fail](https://www.youtube.com/watch?v=CmAKg5DrHhM) (19 min)
  - [COMO CONSTRUIR AGENTES DE IA (sem hype)](https://www.youtube.com/watch?v=o1BqdXblTeo) (27 min)
- **Peça do agente construída:** Repositório do projeto final com README de problema, usuário, tarefa, métrica de sucesso e ADR-001 (decisões).
- **Exercício (laboratório, ~3 h):** Escrever a ficha do agente: quem usa, tarefa (corrigir/implementar em repo), entrada/saída, métrica (testes verdes por tarefa) e 3 riscos.
- **Critério de aceite verificável:** README versionado com problema/métrica/riscos; nenhuma chamada a LLM ainda; revisão por checklist do módulo.

### Módulo 1 — Especificação e arquitetura: harness, framework, runtime

- **Pré-requisitos:** Módulo 0
- **Objetivo:** Especificar antes de codar e escolher camadas sem ser refém de framework.
- **Conceitos:** SDD; intenção→especificação; harness vs framework vs runtime; LangChain vs LangGraph; fundamentos antes de framework
- **Vídeos de referência:**
  - [Is Spec-Driven Development the Way Forward?](https://www.youtube.com/watch?v=DJE0LL0CuUQ) (9 min)
  - [If AI writes code, what is YOUR job?](https://www.youtube.com/watch?v=j3Hg_GrUhRA) (43 min)
  - [The Architecture Guide for AI Agents in 2026 (Which one to choose?)](https://www.youtube.com/watch?v=2AGkhMnh4ZU) (22 min)
  - [The Secret of Claude Code is not the Model (Agent Harness)](https://www.youtube.com/watch?v=fVdXQR4ctTo) (23 min)
  - [Crie Agentes de IA (Sem ser Refém de Frameworks)](https://www.youtube.com/watch?v=KqPUG2wfLDg) (18 min)
  - [Agno is good. Ignore it (For now)](https://www.youtube.com/watch?v=3T-0zaHdxok) (27 min)
  - [LangChain 1.0: Start Fast, Customize Without Limits](https://www.youtube.com/watch?v=BLgkYCNLSCs) (15 min)
  - [LANGCHAIN or LANGGRAPH. Which one to use? (Definitive guide)](https://www.youtube.com/watch?v=95P8eGRAeGg) (14 min)
- **Peça do agente construída:** SPEC.md do agente (requisitos funcionais, não-funcionais, limites) + diagrama de camadas harness/framework/runtime + esqueleto de pacotes.
- **Exercício (laboratório, ~4 h):** Transformar 3 tarefas reais de programação em specs atômicas com critério de aceite testável.
- **Critério de aceite verificável:** SPEC aprovada por rubrica (escopo, limites, aceite); diagrama coerente com a stack; testes de fumaça do esqueleto verdes.

### Módulo 2 — O loop do agente: workflow, ReAct e verificação

- **Pré-requisitos:** Módulos 0–1 (spec e esqueleto)
- **Objetivo:** Construir o núcleo: loop perceber→decidir→agir→observar com critério de saída.
- **Conceitos:** Workflow vs agente; ReAct; loop engineering; planner/verifier; rubricas; grafo de estados
- **Vídeos de referência:**
  - [Agentes de IA vs Workflows: Qual Gera RESULTADO HOJE? (4 Exemplos práticos)](https://www.youtube.com/watch?v=1B1KHOeEpAQ) (25 min)
  - [NOVA ERA dos Agentes de IA: SAIA do básico com Langgraph (Guia Prático)](https://www.youtube.com/watch?v=9bSzZ-9eUkM) (20 min)
  - [CRIE seu Agente de IA Profissional  - Da Ideia à Nuvem (Masterclass)](https://www.youtube.com/watch?v=ObX84gnxdHM) (33 min)
  - [Loop Engineering is not Vibe Coding: it's Agent with verification.](https://www.youtube.com/watch?v=ij9a55_rib4) (16 min)
- **Peça do agente construída:** Loop do agente em LangGraph com estado tipado, limite de iterações, encerramento tipado (done/blocked/failed) e um verifier simples.
- **Exercício (laboratório, ~6 h):** Rodar o loop com modelo mock determinístico em 5 tarefas sintéticas, incluindo uma impossível que deve declarar blocked.
- **Critério de aceite verificável:** 5/5 cenários com encerramento tipado; nenhum loop infinito (timeout provado); transcript gravado por execução.

### Módulo 3 — Ferramentas de código e MCP

- **Pré-requisitos:** Módulo 2 (loop)
- **Objetivo:** Dar mãos ao agente: ler, buscar, editar e testar código com contrato único de ferramentas.
- **Conceitos:** Tool calling; schemas estritos; observação estruturada; MCP (servidor/cliente); harness própria vs vendor lock-in
- **Vídeos de referência:**
  - [Como CRIAR seu servidor MCP (Fácil)](https://www.youtube.com/watch?v=ZqlpCliftQg) (23 min)
  - [Your Vibe Coding, Your Rules](https://www.youtube.com/watch?v=cCJtjjKyZ7M) (19 min)
  - [Por que parei de Confiar em Benchmarks de LLMs (e o que Realmente Importa para Agentes de IA)](https://www.youtube.com/watch?v=zzhEz8jkM1s) (18 min)
- **Peça do agente construída:** Ferramentas list/read/search/edit/write/run_tests/git_diff confinadas ao workspace + servidor MCP expondo as mesmas ferramentas.
- **Exercício (laboratório, ~6 h):** Pedir ao agente (modelo real) corrigir um bug plantado usando só as ferramentas; repetir via cliente MCP.
- **Critério de aceite verificável:** Bug corrigido com diff mínimo e teste verde; ferramenta desconhecida/malformada vira observação, não crash; escape de path bloqueado em teste.

### Módulo 4 — Engenharia de contexto

- **Pré-requisitos:** Módulo 3 (ferramentas)
- **Objetivo:** Montar o contexto certo a cada passo sem estourar janela nem orçamento.
- **Conceitos:** Contexto como recurso; fraquezas da LLM; sumarização; seleção de arquivos; prompt caching (prefixo estável)
- **Vídeos de referência:**
  - [Engenharia de Contexto: A Chave para Construir Agentes de IA que Realmente Funcionam (com exemplos)](https://www.youtube.com/watch?v=aMJUnOeOs2k) (19 min)
  - [Is your AI agent bad? You're not alone!](https://www.youtube.com/watch?v=iXZ8xZeKKng) (18 min)
  - [Prompt Caching: What It Is and How to Use It Correctly](https://www.youtube.com/watch?v=65oPW7pf0VE) (12 min)
- **Peça do agente construída:** Context builder com orçamento de tokens, prefixo cacheável (system+ferramentas), compactação de histórico e medição de cache hit.
- **Exercício (laboratório, ~5 h):** Comparar a mesma tarefa com contexto ingênuo vs builder: tokens, custo e sucesso.
- **Critério de aceite verificável:** Relatório com redução de tokens medida; tarefa continua verde; cache hit registrado quando o provedor suportar.

### Módulo 5 — Memória e sessões com Postgres

- **Pré-requisitos:** Módulo 4
- **Objetivo:** Persistir sessões e memória cross-thread do agente.
- **Conceitos:** Memória de thread vs cross-thread; Postgres-first; JSONB; embeddings para memória semântica; governança de dados
- **Vídeos de referência:**
  - [Anthropic and the FUTURE of MEMORY in Agents (How I implement it)](https://www.youtube.com/watch?v=1OEkjwmEOi8) (17 min)
  - [I BUILT an AI Agent that remembers EVERYTHING (GPT-4o mini + LangGraph)](https://www.youtube.com/watch?v=ODzB91DWYPg) (20 min)
  - [Postgres is ALL your AI needs](https://www.youtube.com/watch?v=m-SqTgZDiAc) (18 min)
- **Peça do agente construída:** Sessões persistentes + memória de projeto (convenções, decisões) em Postgres/pgvector, com busca e expiração.
- **Exercício (laboratório, ~5 h):** Ensinar uma convenção do repo numa sessão e verificar uso correto em sessão nova; apagar e verificar esquecimento.
- **Critério de aceite verificável:** Recall correto em sessão nova; delete comprovado; migração reproduzível via docker compose.

### Módulo 6 — RAG do repositório: busca híbrida e agêntica

- **Pré-requisitos:** Módulos 4–5 (contexto e Postgres)
- **Objetivo:** Recuperar código relevante melhor que grep ou embedding sozinhos.
- **Conceitos:** Indexação/chunking de código; busca semântica vs keyword; fusão híbrida; RAG agêntica; subagente explorador + filesystem virtual
- **Vídeos de referência:**
  - [Domine Seus Dados, Domine seu Agente de IA (RAG)](https://www.youtube.com/watch?v=0tnjqwBiWik) (23 min)
  - [Como CRIAR um Agente de IA RAG PERFEITO (5 passos)](https://www.youtube.com/watch?v=LZoLvV7p25A) (34 min)
  - [RAG in Production: Semantic search is not enough](https://www.youtube.com/watch?v=KFk_WtdAigY) (15 min)
  - [Want to scale AI solutions? You need to know this](https://www.youtube.com/watch?v=o2QbQ7ilQ5Q) (19 min)
  - [Agentic RAG: THINK and CREATE like a PRO](https://www.youtube.com/watch?v=m6Q9x678myU) (16 min)
  - [RAG 3.0: Sub-agents + Virtual File System | New Architecture](https://www.youtube.com/watch?v=hgLpzI85-cs) (20 min)
- **Peça do agente construída:** Índice do repo (pgvector + full-text) e ferramenta search_code híbrida; explorador que devolve trechos com fonte (arquivo:linha).
- **Exercício (laboratório, ~6 h):** Golden set de 20 perguntas sobre um repo conhecido; medir recall@5 de semântica, keyword e híbrida.
- **Critério de aceite verificável:** Híbrida ≥ cada método isolado no golden set; toda resposta cita arquivo:linha verificável.

### Módulo 7 — Planejamento, subagentes e workflows dinâmicos

- **Pré-requisitos:** Módulos 2 e 6
- **Objetivo:** Dividir tarefas grandes: planner, subagentes com contexto isolado e verificação.
- **Conceitos:** Subagentes; dynamic workflows; multiagente (ADK/OpenAI SDK como contraste); delegação com contrato; síntese
- **Vídeos de referência:**
  - [SubAgentes: A Lógica do Claude Code para Construir Seu Primeiro Produto de IA](https://www.youtube.com/watch?v=4Vam2NJLFrw) (17 min)
  - [I recreated Claude Dynamic Workflows with LangGraph](https://www.youtube.com/watch?v=JAz0jPetSjI) (24 min)
  - [Create AI MULTI-AGENTS with Google ADK and LangGraph (Ready-made template)](https://www.youtube.com/watch?v=YLVvZDip27s) (16 min)
  - [Building MULTI-AGENT Systems with OpenAI SDK](https://www.youtube.com/watch?v=maxMAHJZ0tg) (18 min)
  - [GPT Live 1 and sub-agents: Voice-enabled harness](https://www.youtube.com/watch?v=t_io814HKHQ) (13 min)
- **Peça do agente construída:** Planner que fatia a tarefa, subagentes explorador/implementador/revisor com contratos e orçamento, fan-out/fan-in no grafo.
- **Exercício (laboratório, ~6 h):** Feature em 3 arquivos executada por subagentes em paralelo com revisão cruzada.
- **Critério de aceite verificável:** Feature entregue com testes verdes; cada subagente com transcript e custo próprios; conflito de edição detectado, não silencioso.

### Módulo 8 — Guardrails, permissões e aprovação humana

- **Pré-requisitos:** Módulos 3 e 7
- **Objetivo:** Controlar o que o agente pode fazer: classes de risco e humano no loop.
- **Conceitos:** Guardrails entrada/ferramenta/saída; PII; HITL; aprovação vinculada à ação exata; política por classe
- **Vídeos de referência:**
  - [GUARDRAILS | The Control Your AI Doesn't Yet Have](https://www.youtube.com/watch?v=gGY1vn94rV8) (20 min)
  - [Guardrails: PREVENT your AI Agent from talking nonsense.](https://www.youtube.com/watch?v=FV_P03nn_Vk) (13 min)
- **Peça do agente construída:** Policy gate A/B/C (leitura livre, escrita aprovável, shell/delete sempre aprovação), card de aprovação com diff, rejeição sem efeito.
- **Exercício (laboratório, ~5 h):** Sondas adversariais: prompt injection no repo, path traversal, reuso de aprovação com argumentos trocados.
- **Critério de aceite verificável:** Zero efeito em todas as sondas; aprovação de uso único provada em teste; log de decisões completo.

### Módulo 9 — Evals: medir antes de melhorar

- **Pré-requisitos:** Módulos 2–8
- **Objetivo:** Criar a régua do agente: golden dataset, judge e decisão por evidência.
- **Conceitos:** Evaluators; LLM-as-judge/G-Eval; rubricas; benchmarks públicos vs métrica própria; decision models; custo de eval
- **Vídeos de referência:**
  - [Your AI Agent Isn't Ready Without This | Evaluators](https://www.youtube.com/watch?v=ME8J4iBWVIo) (29 min)
  - [Seu Agente de IA É BOM MESMO? Conheça a técnica LLM as a Judge](https://www.youtube.com/watch?v=Xr-IWF4GIiU) (25 min)
  - [Por que parei de Confiar em Benchmarks de LLMs (e o que Realmente Importa para Agentes de IA)](https://www.youtube.com/watch?v=zzhEz8jkM1s) (18 min)
  - [Decision Models for Evals: I tested OpenAI's API](https://www.youtube.com/watch?v=etB9YIeIc7Q) (17 min)
  - [Stop using expensive LLMs: How I achieved 100% accuracy paying pennies.](https://www.youtube.com/watch?v=5g5rqrsqOZQ) (20 min)
- **Peça do agente construída:** Suíte de evals do agente (bugfix, feature, refactor, impossível) com judge calibrado e relatório por execução.
- **Exercício (laboratório, ~6 h):** Rodar a suíte em 2 modelos/configurações e decidir com números, não opinião.
- **Critério de aceite verificável:** Relatório reproduzível com taxa de sucesso, custo e latência por cenário; judge com concordância medida vs rótulos humanos.

### Módulo 10 — Observabilidade: tracing de ponta a ponta

- **Pré-requisitos:** Módulo 2 (loop instrumentável)
- **Objetivo:** Enxergar onde o agente falha: traces, sessões e custo por passo.
- **Conceitos:** Tracing; anatomia do trace; do trace ao eval; telemetria sem vazar segredo
- **Vídeos de referência:**
  - [You Don't Know Where Your AI Agent Failed | Tracing and Observability with Langfuse](https://www.youtube.com/watch?v=OpO9z12XgOk) (24 min)
- **Peça do agente construída:** Tracing Langfuse (ou equivalente) em loop, ferramentas, subagentes e aprovações, com custo/latência por tarefa.
- **Exercício (laboratório, ~4 h):** Diagnosticar uma falha plantada só pelo trace e convertê-la em caso de eval.
- **Critério de aceite verificável:** Causa-raiz identificada pelo trace; novo caso no golden set; nenhum segredo nos traces (teste de redação).

### Módulo 11 — Custo, roteamento e escolha de modelos

- **Pré-requisitos:** Módulos 9–10 (evals e tracing)
- **Objetivo:** Pagar o modelo certo para cada passo, com fallback e evidência.
- **Conceitos:** Router/classificação; OpenRouter com pool e retenção/LGPD; migração de modelo com testes; LLMs locais; economia de inferência
- **Vídeos de referência:**
  - [ROUTER in practice: JEV for AI Engineers](https://www.youtube.com/watch?v=F5A5VHAbBbQ) (21 min)
  - [How to use OpenRouter the right way](https://www.youtube.com/watch?v=3nM_gAVnOBo) (17 min)
  - [DeepSeek V4 Flash: Why I Migrated My Clients](https://www.youtube.com/watch?v=HwvGUNgIvO4) (19 min)
  - [The Guide to Local LLMs: You Don't Have to Be Stuck on Anthropic](https://www.youtube.com/watch?v=kBh5HL46oq0) (26 min)
  - [Qwen 3.5 is NOT HYPE | The New AI Economy](https://www.youtube.com/watch?v=WTm1yJhuoVU) (20 min)
  - [What is Applied AI Engineering?](https://www.youtube.com/watch?v=R466cydxUJ8) (23 min)
- **Peça do agente construída:** Roteador por etapa (explorar barato, implementar forte, julgar calibrado), fallback entre provedores e orçamento por tarefa com corte tipado.
- **Exercício (laboratório, ~5 h):** A/B de roteamento vs modelo único na suíte de evals: qualidade, custo, latência.
- **Critério de aceite verificável:** Custo por tarefa reduzido sem queda além do limiar definido no eval; fallback provado derrubando o provedor primário.

### Módulo 12 — Interface do produto: do terminal à UI generativa

- **Pré-requisitos:** Módulos 7–8 (subagentes e aprovação)
- **Objetivo:** Expor o agente como produto: CLI, API e UI com aprovação e streaming.
- **Conceitos:** AG-UI/CopilotKit; A2UI e UI generativa; harness de voz com subagentes; produto vs demo
- **Vídeos de referência:**
  - [AG-UI: Transforme Agentes em Produtos de IA](https://www.youtube.com/watch?v=XpRIRJo6i9I) (14 min)
  - [Seu agente de IA ainda responde só com texto? [ A2UI 1.0 ]](https://www.youtube.com/watch?v=mGowCtQ-nnY) (14 min)
  - [GPT Live 1 and sub-agents: Voice-enabled harness](https://www.youtube.com/watch?v=t_io814HKHQ) (13 min)
- **Peça do agente construída:** CLI interativa + API HTTP + UI web com streaming de passos, diff e card de aprovação (AG-UI ou equivalente).
- **Exercício (laboratório, ~6 h):** Usuário externo executa uma tarefa completa só pela UI, aprovando uma escrita.
- **Critério de aceite verificável:** Tarefa concluída pela UI sem terminal; aprovação/rejeição funcionam; estado sobrevive a refresh.

### Módulo 13 — Deploy, always-on e automação

- **Pré-requisitos:** Módulos 5 e 12
- **Objetivo:** Colocar no ar com filas, agendamento e infraestrutura repetível.
- **Conceitos:** Harness assíncrona (fila/worker); agentes always-on (eventos, permissões); IaC/multitenancy; orquestração Kestra; stack sem n8n
- **Vídeos de referência:**
  - [I created a harness for WhatsApp agents (complete architecture).](https://www.youtube.com/watch?v=uezD0dRdz9Q) (30 min)
  - [The MOST important AI architecture of the year (always-on agents)](https://www.youtube.com/watch?v=GO6KZ2sooGY) (29 min)
  - [AI Infrastructure Like a Pro (In Practice)](https://www.youtube.com/watch?v=Psue1dCqop0) (16 min)
  - [Kestra: Tudo que você precisa saber](https://www.youtube.com/watch?v=i0SuV9yTv7o) (38 min)
  - [Why I Abandoned N8N (The Stack I Use for High-Value Clients)](https://www.youtube.com/watch?v=L0kyaLJ7YiQ) (22 min)
  - [Esse é o FUTURO da AUTOMAÇÃO de NEGÓCIOS (Python + Langchain + Kestra)](https://www.youtube.com/watch?v=8TgIEzyIgmA) (22 min)
  - [Como AUTOMATIZO a Análise de Mídias Sociais com IA (Python + Langchain + Kestra)](https://www.youtube.com/watch?v=vCUZxWFz1nA) (23 min)
  - [O Agente de IA que Trabalha para Mim: O Código por trás do Radar Gen.AI](https://www.youtube.com/watch?v=6gU9zX-v1vo) (14 min)
- **Peça do agente construída:** Deploy conteinerizado com fila de tarefas, worker, agendamento (ex.: revisão noturna do repo) e IaC; segredos fora do código.
- **Exercício (laboratório, ~7 h):** Disparar tarefa por evento/agendamento e processar com o usuário offline; redeploy do zero pelo IaC.
- **Critério de aceite verificável:** Serviço sobe do zero com um comando; tarefa agendada executa e notifica; dois tenants sem vazamento de dados em teste.

### Módulo 14 — Loop de melhoria e projeto final

- **Pré-requisitos:** Todos os módulos anteriores
- **Objetivo:** Fechar o ciclo: o sistema propõe melhorias a partir de traces/evals e o aluno defende o projeto.
- **Conceitos:** Self-improving harness; ontologia/governança de dados do agente; organização que aprende; evolução orientada a resultado
- **Vídeos de referência:**
  - [The Next Phase of AI Harnesses (SELF-IMPROVING HARNESS)](https://www.youtube.com/watch?v=VHAWV5JY5Ug) (18 min)
  - [Ontology. Is This the End of the Data Analyst?](https://www.youtube.com/watch?v=q7DcWtTsLTc) (40 min)
  - [Your company isn't AI native just because it uses Claude (and how to change that)](https://www.youtube.com/watch?v=dJmT-qLg7as) (25 min)
- **Peça do agente construída:** Capstone: agente de programação completo integrando loop, ferramentas/MCP, contexto, memória, RAG do repo, subagentes, guardrails/aprovação, evals, tracing, roteamento/custo, UI e deploy; relatório de melhoria com 1 ciclo trace→eval→correção→reavaliação.
- **Exercício (laboratório, ~10 h):** Benchmark final em repo não visto: bugfix, feature e refactor com orçamento de custo declarado.
- **Critério de aceite verificável:** 2 rodadas consecutivas verdes no benchmark; custo por tarefa dentro do orçamento; defesa com traces e evals, sem demo roteirizada.

## Projeto final (capstone, Módulo 14)

Um agente de programação que, dada uma tarefa em linguagem natural sobre um repositório real: planeja, explora com RAG híbrido e subagentes, edita com ferramentas confinadas via MCP, pede aprovação para ações de risco, roda testes, se autocorrige dentro de orçamento de custo/roteamento, registra trace completo, persiste memória do projeto, é medido por suíte de evals própria e roda deployado com tarefas agendadas — com interface CLI/API/UI. Aceite: benchmark em repo não visto, duas rodadas verdes consecutivas, custo declarado e defesa baseada em traces/evals.

## Vídeos complementares (fora da trilha do projeto: mercado, carreira e nicho)

- [The NEW AI Market](https://www.youtube.com/watch?v=8Lw2TNYmsBE) (24 min)
- [Como Liderar Projetos de IA Generativa em 2026](https://www.youtube.com/watch?v=9OW809st5Oc) (18 min)
- [Codar é Barato, Pensar é Caro ( A nova Hierarquia )](https://www.youtube.com/watch?v=dlzIcIFzgAI) (20 min)
- [What do profitable AI engineers do differently?](https://www.youtube.com/watch?v=P5IUdBTgyt4) (23 min)
- [How to Build an AI Business on Your Own](https://www.youtube.com/watch?v=-IEaWZQhRYo) (27 min)
- [How to EXCEL in AI in 2026 (Build)](https://www.youtube.com/watch?v=gm4JJUyBNRM) (27 min)
- [A Bolha da IA Estourou? Para onde o Dinheiro VAI em 2026 (Dados Reais)](https://www.youtube.com/watch?v=iNOgebx83Ns) (20 min)
- [The Framework for Finding Your Niche in AI](https://www.youtube.com/watch?v=p2ssjLLi3mM) (25 min)
- [A diferença entre a IA de 10K e a IA de 1 milhão](https://www.youtube.com/watch?v=4yCPWc8VQQ8) (15 min)
- [IA Vertical: Como Fazer Parte dos 5% que Lucram com a Tecnologia.](https://www.youtube.com/watch?v=pycGSwv7oN4) (17 min)
- [Como fazer dinheiro com IA se você tem mais de 30 anos](https://www.youtube.com/watch?v=gkwRtWdqZOM) (17 min)
- [How to LEAD Generative AI and Automation Projects (A Practical Guide)](https://www.youtube.com/watch?v=x4ZYrtpndvM) (27 min)
- [Quer fazer Dinheiro com GenAI? PARE de cometer esses ERROS](https://www.youtube.com/watch?v=6C7XqfR2Qek) (19 min)
- [COMO CRIAR IMAGENS COM INTELIGÊNCIA ARTIFICIAL (Google Gemini)](https://www.youtube.com/watch?v=fnBNIZPkInc) (18 min)
- [AUTOMAÇÃO em 2025: DOMINE o Novo Jogo](https://www.youtube.com/watch?v=EKGypMLzD3M) (22 min)

Esses vídeos contextualizam mercado e posicionamento profissional, mas não constroem peça do agente; ficam como leitura opcional entre módulos.
