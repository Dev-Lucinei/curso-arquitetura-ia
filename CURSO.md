# Curso Completo de Arquitetura de IA Agêntica

Análise do canal Ronnald Hawk | Engenharia de IA (78 vídeos, 27,5 h; capítulos de 76, transcrição de 54) e desenho do curso em que cada conceito é linkado ao vídeo de referência e cada módulo constrói uma peça de um agente de programação funcional.

Metodologia didática e interativa (diagramas de fluxo, aprendizagem ativa, avaliação): ver `METODOLOGIA.md` nesta pasta.

## Análise do canal por trilha

- Produto/Carreira: 22 · Fundamentos/Harness: 16 · Multiagentes/Orquestração: 12 · RAG/Dados: 8 · Infraestrutura/Custo: 7 · Evals/Observabilidade: 6 · Contexto/Memória: 3 · Guardrails/Segurança: 2 · Ferramentas/MCP: 2
- Relevância para agente de programação: alta 43, média 18, baixa 17
- Lacunas do canal: ferramentas/MCP e guardrails são finos; o curso compensa com laboratórios próprios nesses módulos.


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

---

# Apêndice — classificação de todos os vídeos


Base: `catalogo.json` (título, capítulos, descrição). Conceito derivado só desses campos.

## Contagens por trilha

- **Fundamentos/Harness**: 16
- **Contexto/Memória**: 3
- **RAG/Dados**: 8
- **Ferramentas/MCP**: 2
- **Multiagentes/Orquestração**: 12
- **Guardrails/Segurança**: 2
- **Evals/Observabilidade**: 6
- **Infraestrutura/Custo**: 7
- **Produto/Carreira**: 22

Relevância p/ agente de programação: alta 43 · média 18 · baixa 17


## Fundamentos/Harness (16)

| Vídeo | Conceito central | Nível | Relevância |
|---|---|---|---|
| [The MOST important AI architecture of the year (always-on agents)](https://www.youtube.com/watch?v=GO6KZ2sooGY) (29min) | Agentes always-on: eventos, memória, permissões e proatividade | avançado | alta |
| [The Next Phase of AI Harnesses (SELF-IMPROVING HARNESS)](https://www.youtube.com/watch?v=VHAWV5JY5Ug) (18min) | Harness que se auto-melhora orientado a resultado, com testes de adoção | avançado | alta |
| [Loop Engineering is not Vibe Coding: it's Agent with verification.](https://www.youtube.com/watch?v=ij9a55_rib4) (16min) | Loop engineering: planner, subagente, verifier e critério de saída | avançado | alta |
| [I created a harness for WhatsApp agents (complete architecture).](https://www.youtube.com/watch?v=uezD0dRdz9Q) (30min) | Arquitetura completa de harness: fila, workers, contexto, responsabilidades | avançado | alta |
| [Is Spec-Driven Development the Way Forward?](https://www.youtube.com/watch?v=DJE0LL0CuUQ) (9min) | Spec-Driven Development: especificação em níveis antes de codar com LLM | iniciante | alta |
| [3 Lies About AI Systems \| Avoid or Fail](https://www.youtube.com/watch?v=CmAKg5DrHhM) (19min) | Mitos: agente isolado, framework como SO e confusão de infraestrutura | iniciante | média |
| [Your Vibe Coding, Your Rules](https://www.youtube.com/watch?v=cCJtjjKyZ7M) (19min) | Vibe coding com regras próprias e deepagents além do Claude Code | intermediário | alta |
| [The Architecture Guide for AI Agents in 2026 (Which one to choose?)](https://www.youtube.com/watch?v=2AGkhMnh4ZU) (22min) | Guia de arquitetura 2026: workflow, runtime, framework e harness | intermediário | alta |
| [The Secret of Claude Code is not the Model (Agent Harness)](https://www.youtube.com/watch?v=fVdXQR4ctTo) (23min) | Segredo do Claude Code é o harness: ferramentas, traces e contexto | intermediário | alta |
| [LangChain 1.0: Start Fast, Customize Without Limits](https://www.youtube.com/watch?v=BLgkYCNLSCs) (15min) | LangChain 1.0 create_agent vs LangGraph: quando usar cada um | iniciante | alta |
| [Engenharia de IA: O Manual para Parar de Brincar](https://www.youtube.com/watch?v=qJeDPgTEfp0) (23min) | Engenharia de IA com método e métrica, sistemas não modelos | iniciante | alta |
| [Crie Agentes de IA (Sem ser Refém de Frameworks)](https://www.youtube.com/watch?v=KqPUG2wfLDg) (18min) | Criar agente sem framework e saber quando framework vale | intermediário | alta |
| [Agno is good. Ignore it (For now)](https://www.youtube.com/watch?v=3T-0zaHdxok) (27min) | Fundamentos antes de frameworks: avaliar Agno/LangGraph | iniciante | média |
| [CRIE seu Agente de IA Profissional  - Da Ideia à Nuvem (Masterclass)](https://www.youtube.com/watch?v=ObX84gnxdHM) (33min) | Masterclass agente profissional: ReAct, API, checkpoint Postgres, Docker, métricas | intermediário | alta |
| [NOVA ERA dos Agentes de IA: SAIA do básico com Langgraph (Guia Prático)](https://www.youtube.com/watch?v=9bSzZ-9eUkM) (20min) | Agente ReAct com LangGraph, teste, LangSmith e busca web | iniciante | alta |
| [COMO CONSTRUIR AGENTES DE IA (sem hype)](https://www.youtube.com/watch?v=o1BqdXblTeo) (27min) | Como construir agentes de IA sem hype (sem capítulos no catálogo) | iniciante | alta |

## Contexto/Memória (3)

| Vídeo | Conceito central | Nível | Relevância |
|---|---|---|---|
| [Anthropic and the FUTURE of MEMORY in Agents (How I implement it)](https://www.youtube.com/watch?v=1OEkjwmEOi8) (17min) | Memória de agente thread e cross-thread, como armazenar e customizar | intermediário | alta |
| [Engenharia de Contexto: A Chave para Construir Agentes de IA que Realmente Funcionam (com exemplos)](https://www.youtube.com/watch?v=aMJUnOeOs2k) (19min) | Engenharia de contexto: RAG, memória semântica e sumarização | iniciante | alta |
| [I BUILT an AI Agent that remembers EVERYTHING (GPT-4o mini + LangGraph)](https://www.youtube.com/watch?v=ODzB91DWYPg) (20min) | Agente com memória total: banco, busca semântica e ferramentas | iniciante | alta |

## RAG/Dados (8)

| Vídeo | Conceito central | Nível | Relevância |
|---|---|---|---|
| [Ontology. Is This the End of the Data Analyst?](https://www.youtube.com/watch?v=q7DcWtTsLTc) (40min) | Ontologias e arquiteturas para conectar agentes a dados com governança | avançado | média |
| [Postgres is ALL your AI needs](https://www.youtube.com/watch?v=m-SqTgZDiAc) (18min) | Postgres como base única: JSONB, pgvector, grafos e filas | intermediário | alta |
| [RAG in Production: Semantic search is not enough](https://www.youtube.com/watch?v=KFk_WtdAigY) (15min) | RAG em produção é problema de busca: híbrida, fusion e avaliação | intermediário | alta |
| [RAG 3.0: Sub-agents + Virtual File System \| New Architecture](https://www.youtube.com/watch?v=hgLpzI85-cs) (20min) | RAG 3.0: subagentes de busca sobre file system virtual | avançado | alta |
| [Agentic RAG: THINK and CREATE like a PRO](https://www.youtube.com/watch?v=m6Q9x678myU) (16min) | Agentic RAG e alternativas a chunking (Cursor, LangChain) | intermediário | alta |
| [Want to scale AI solutions? You need to know this](https://www.youtube.com/watch?v=o2QbQ7ilQ5Q) (19min) | Escalar busca: contexto maior, grep, semântica e RAG híbrida | intermediário | alta |
| [Domine Seus Dados, Domine seu Agente de IA (RAG)](https://www.youtube.com/watch?v=0tnjqwBiWik) (23min) | RAG com vector store Postgres, deploy Supabase+Kestra | intermediário | alta |
| [Como CRIAR um Agente de IA RAG PERFEITO (5 passos)](https://www.youtube.com/watch?v=LZoLvV7p25A) (34min) | Agente RAG em 5 passos: ETL, chunking, retrieval, HyDE, híbrida, juiz | intermediário | alta |

## Ferramentas/MCP (2)

| Vídeo | Conceito central | Nível | Relevância |
|---|---|---|---|
| [Is your AI agent bad? You're not alone!](https://www.youtube.com/watch?v=iXZ8xZeKKng) (18min) | Ferramentas e alucinações de agentes: lições da Anthropic | iniciante | alta |
| [Como CRIAR seu servidor MCP (Fácil)](https://www.youtube.com/watch?v=ZqlpCliftQg) (23min) | Criar servidor MCP e agente que o consome | iniciante | alta |

## Multiagentes/Orquestração (12)

| Vídeo | Conceito central | Nível | Relevância |
|---|---|---|---|
| [GPT Live 1 and sub-agents: Voice-enabled harness](https://www.youtube.com/watch?v=t_io814HKHQ) (13min) | Harness de voz com subagentes, do POC à produção | intermediário | média |
| [ROUTER in practice: JEV for AI Engineers](https://www.youtube.com/watch?v=F5A5VHAbBbQ) (21min) | Padrão router: classificação, confiança, fallback, custo/latência | intermediário | alta |
| [I recreated Claude Dynamic Workflows with LangGraph](https://www.youtube.com/watch?v=JAz0jPetSjI) (24min) | Recriar Dynamic Workflows com LangGraph: padrões de subagentes | avançado | alta |
| [Kestra: Tudo que você precisa saber](https://www.youtube.com/watch?v=i0SuV9yTv7o) (38min) | Kestra: orquestração YAML, agentes, MCP, segredos e estado | intermediário | média |
| [SubAgentes: A Lógica do Claude Code para Construir Seu Primeiro Produto de IA](https://www.youtube.com/watch?v=4Vam2NJLFrw) (17min) | Subagentes estilo Claude Code com deepagents e Agent SDK | intermediário | alta |
| [O Agente de IA que Trabalha para Mim: O Código por trás do Radar Gen.AI](https://www.youtube.com/watch?v=6gU9zX-v1vo) (14min) | Deep research com LangGraph gerando podcast: pipeline agêntico real | intermediário | média |
| [Como AUTOMATIZO a Análise de Mídias Sociais com IA (Python + Langchain + Kestra)](https://www.youtube.com/watch?v=vCUZxWFz1nA) (23min) | Automação de análise de mídias com Python, LangChain e Kestra | intermediário | baixa |
| [Create AI MULTI-AGENTS with Google ADK and LangGraph (Ready-made template)](https://www.youtube.com/watch?v=YLVvZDip27s) (16min) | Multiagentes com Google ADK e LangGraph comparados | intermediário | alta |
| [LANGCHAIN or LANGGRAPH. Which one to use? (Definitive guide)](https://www.youtube.com/watch?v=95P8eGRAeGg) (14min) | LangChain vs LangGraph: DAG, stateful graph, HITL e time travel | iniciante | alta |
| [Esse é o FUTURO da AUTOMAÇÃO de NEGÓCIOS (Python + Langchain + Kestra)](https://www.youtube.com/watch?v=8TgIEzyIgmA) (22min) | Automação de negócios com Python, LangChain e Kestra | iniciante | baixa |
| [Agentes de IA vs Workflows: Qual Gera RESULTADO HOJE? (4 Exemplos práticos)](https://www.youtube.com/watch?v=1B1KHOeEpAQ) (25min) | Workflows vs agentes: encadeamento, avaliador-otimizador, router, paralelização | iniciante | alta |
| [Building MULTI-AGENT Systems with OpenAI SDK](https://www.youtube.com/watch?v=maxMAHJZ0tg) (18min) | Multiagentes com OpenAI Agents SDK e logs | iniciante | alta |

## Guardrails/Segurança (2)

| Vídeo | Conceito central | Nível | Relevância |
|---|---|---|---|
| [GUARDRAILS \| The Control Your AI Doesn't Yet Have](https://www.youtube.com/watch?v=gGY1vn94rV8) (20min) | Guardrails em entrada, ferramenta, saída e HITL com LangChain | intermediário | alta |
| [Guardrails: PREVENT your AI Agent from talking nonsense.](https://www.youtube.com/watch?v=FV_P03nn_Vk) (13min) | Guardrail LangChain para impedir agente de falar besteira | iniciante | média |

## Evals/Observabilidade (6)

| Vídeo | Conceito central | Nível | Relevância |
|---|---|---|---|
| [Decision Models for Evals: I tested OpenAI's API](https://www.youtube.com/watch?v=etB9YIeIc7Q) (17min) | Decision Models para evals: calibração, velocidade e custo vs GEval | avançado | média |
| [You Don't Know Where Your AI Agent Failed \| Tracing and Observability with Langfuse](https://www.youtube.com/watch?v=OpO9z12XgOk) (24min) | Tracing/observabilidade com Langfuse: do trace ao eval | intermediário | alta |
| [Your AI Agent Isn't Ready Without This \| Evaluators](https://www.youtube.com/watch?v=ME8J4iBWVIo) (29min) | Evaluators e LLM-as-judge (G-Eval) para medir qualidade | intermediário | alta |
| [Stop using expensive LLMs: How I achieved 100% accuracy paying pennies.](https://www.youtube.com/watch?v=5g5rqrsqOZQ) (20min) | Datasets de evaluator para usar LLM barato com acurácia medida | intermediário | alta |
| [Por que parei de Confiar em Benchmarks de LLMs (e o que Realmente Importa para Agentes de IA)](https://www.youtube.com/watch?v=zzhEz8jkM1s) (18min) | Benchmarks de LLM vs avaliação própria com agente gerador e juiz | intermediário | alta |
| [Seu Agente de IA É BOM MESMO? Conheça a técnica LLM as a Judge](https://www.youtube.com/watch?v=Xr-IWF4GIiU) (25min) | LLM as a Judge na prática com LangGraph | intermediário | alta |

## Infraestrutura/Custo (7)

| Vídeo | Conceito central | Nível | Relevância |
|---|---|---|---|
| [AI Infrastructure Like a Pro (In Practice)](https://www.youtube.com/watch?v=Psue1dCqop0) (16min) | Deploy multitenant repetível com infraestrutura como código | intermediário | média |
| [Prompt Caching: What It Is and How to Use It Correctly](https://www.youtube.com/watch?v=65oPW7pf0VE) (12min) | Prompt caching: estruturar prefixo para cache hit e medir | intermediário | alta |
| [How to use OpenRouter the right way](https://www.youtube.com/watch?v=3nM_gAVnOBo) (17min) | OpenRouter profissional: roteamento, fallback, LGPD e pool de providers | intermediário | alta |
| [DeepSeek V4 Flash: Why I Migrated My Clients](https://www.youtube.com/watch?v=HwvGUNgIvO4) (19min) | Escolher/migrar modelo de produção com testes: qualidade, latência, custo | intermediário | alta |
| [The Guide to Local LLMs: You Don't Have to Be Stuck on Anthropic](https://www.youtube.com/watch?v=kBh5HL46oq0) (26min) | LLMs locais: tamanhos, MoE, quantização, tool calling e custo | intermediário | média |
| [Qwen 3.5 is NOT HYPE \| The New AI Economy](https://www.youtube.com/watch?v=WTm1yJhuoVU) (20min) | Economia de modelos menores: quantização, caching, API vs GPU própria | intermediário | média |
| [Why I Abandoned N8N (The Stack I Use for High-Value Clients)](https://www.youtube.com/watch?v=L0kyaLJ7YiQ) (22min) | Stack de produção LangGraph+Kestra vs n8n | intermediário | média |

## Produto/Carreira (22)

| Vídeo | Conceito central | Nível | Relevância |
|---|---|---|---|
| [The ONLY AI framework that matters](https://www.youtube.com/watch?v=E3TApYXmAa4) (23min) | Framework problema-pessoa-tarefa para escolher onde aplicar IA | iniciante | baixa |
| [Seu agente de IA ainda responde só com texto? [ A2UI 1.0 ]](https://www.youtube.com/watch?v=mGowCtQ-nnY) (14min) | A2UI: agente gera interface, não só texto | intermediário | média |
| [The NEW AI Market](https://www.youtube.com/watch?v=8Lw2TNYmsBE) (24min) | Novo mercado de IA e entrega em escala | iniciante | baixa |
| [What is Applied AI Engineering?](https://www.youtube.com/watch?v=R466cydxUJ8) (23min) | Engenharia de IA aplicada: problema, avaliação e produção | iniciante | média |
| [If AI writes code, what is YOUR job?](https://www.youtube.com/watch?v=j3Hg_GrUhRA) (43min) | Papel do engenheiro quando a IA escreve código: direção e especificação | iniciante | alta |
| [How to be a GOOD AI Engineer](https://www.youtube.com/watch?v=wA3fhonKEyw) (18min) | Bom engenheiro de IA entrega sistema, não só código gerado | iniciante | média |
| [Como Liderar Projetos de IA Generativa em 2026](https://www.youtube.com/watch?v=9OW809st5Oc) (18min) | Liderar projetos de IA generativa: qualificar, educar, decidir | intermediário | baixa |
| [Your company isn't AI native just because it uses Claude (and how to change that)](https://www.youtube.com/watch?v=dJmT-qLg7as) (25min) | Empresa AI-native: world model, dados e contexto na operação | intermediário | baixa |
| [Codar é Barato, Pensar é Caro ( A nova Hierarquia )](https://www.youtube.com/watch?v=dlzIcIFzgAI) (20min) | Codar barato, pensar caro: integridade conceitual e sistema de verdade | iniciante | média |
| [What do profitable AI engineers do differently?](https://www.youtube.com/watch?v=P5IUdBTgyt4) (23min) | Erros de carreira do engenheiro de IA e foco em sistema | iniciante | baixa |
| [How to Build an AI Business on Your Own](https://www.youtube.com/watch?v=-IEaWZQhRYo) (27min) | Construir negócio de IA sozinho (sem capítulos no catálogo) | iniciante | baixa |
| [How to EXCEL in AI in 2026 (Build)](https://www.youtube.com/watch?v=gm4JJUyBNRM) (27min) | Estratégia para se destacar em IA em 2026 construindo | iniciante | baixa |
| [A Bolha da IA Estourou? Para onde o Dinheiro VAI em 2026 (Dados Reais)](https://www.youtube.com/watch?v=iNOgebx83Ns) (20min) | Mercado/bolha de IA e para onde vai o dinheiro | iniciante | baixa |
| [The Framework for Finding Your Niche in AI](https://www.youtube.com/watch?v=p2ssjLLi3mM) (25min) | Framework para encontrar nicho vertical em IA | iniciante | baixa |
| [AG-UI: Transforme Agentes em Produtos de IA](https://www.youtube.com/watch?v=XpRIRJo6i9I) (14min) | AG-UI: protocolo para transformar agente em produto com interface | intermediário | média |
| [A diferença entre a IA de 10K e a IA de 1 milhão](https://www.youtube.com/watch?v=4yCPWc8VQQ8) (15min) | Solução isolada vs integrada, long-running tasks e agente de voz | iniciante | média |
| [IA Vertical: Como Fazer Parte dos 5% que Lucram com a Tecnologia.](https://www.youtube.com/watch?v=pycGSwv7oN4) (17min) | IA vertical e produto para lucrar | iniciante | baixa |
| [Como fazer dinheiro com IA se você tem mais de 30 anos](https://www.youtube.com/watch?v=gkwRtWdqZOM) (17min) | Ganhar dinheiro com IA após os 30 | iniciante | baixa |
| [How to LEAD Generative AI and Automation Projects (A Practical Guide)](https://www.youtube.com/watch?v=x4ZYrtpndvM) (27min) | Liderar projetos GenAI com framework RICE | intermediário | baixa |
| [Quer fazer Dinheiro com GenAI? PARE de cometer esses ERROS](https://www.youtube.com/watch?v=6C7XqfR2Qek) (19min) | Erros ao tentar ganhar dinheiro com GenAI | iniciante | baixa |
| [COMO CRIAR IMAGENS COM INTELIGÊNCIA ARTIFICIAL (Google Gemini)](https://www.youtube.com/watch?v=fnBNIZPkInc) (18min) | Gerar imagens com Gemini e automatizar criativos | iniciante | baixa |
| [AUTOMAÇÃO em 2025: DOMINE o Novo Jogo](https://www.youtube.com/watch?v=EKGypMLzD3M) (22min) | Automação 2025: habilidades técnicas e de negócio | iniciante | baixa |

---

# Apêndice 2 — curadoria complementar PT-BR (lacunas do canal)

Vídeos fora do canal base, verificados (título/canal/duração) para cobrir o que a trilha não cobre: MCP/tool use, guardrails/prompt injection, sandbox, contexto/memória, embeddings/pgvector, structured outputs, TDD/CI, Git/PR, filas/workers e Docker.


Vídeos em PT-BR (idioma verificado nos metadados) para as lacunas do canal base.
Todos verificados via yt-dlp (título, canal, duração, idioma reais).

## 1) MCP e function calling/tool use na prática → Módulo 3 (ferramentas/MCP)

| Vídeo | Canal | Duração | Conceito que cobre |
|---|---|---|---|
| [NÃO ESPERE! Aprenda a Criar Seu Próprio Servidor MCP](https://www.youtube.com/watch?v=NUOzYPSNaNk) | Código Fonte TV | 18 min | Criar servidor MCP do zero; MCP como padrão cliente↔ferramentas |
| [Crie seu primeiro servidor MCP em 30 minutos e desbloqueie o poder das tools](https://www.youtube.com/watch?v=NodiwrRbbFc) | Felipe Rocha • Full Stack Club | 38 min | Tutorial prático completo de servidor MCP e tools |
| [MCP: Porque todo mundo está falando disso + Como usar na prática](https://www.youtube.com/watch?v=fd1yJKgSOEg) | Fernanda Kipper | 26 min | Conceito + uso prático, visão de dev |
| [IA na Prática 03 - Function Calling / Tool Calling - IA Chamando funções](https://www.youtube.com/watch?v=LZVjg2NTlJE) | Code4Delphi | 18 min | Function calling com código-fonte aberto; schema e chamada |
| [Como LLMs Usam APIs e Tools \| Tool Calling na Prática – Aula 5 - Parte 1](https://www.youtube.com/watch?v=x7o82JfWots) | daves technology | 8 min | Tool calling/APIs, base conceitual curta |

## 2) Guardrails, prompt injection e segurança de agentes → Módulo 8 (guardrails)

| Vídeo | Canal | Duração | Conceito que cobre |
|---|---|---|---|
| [GuardRails: 8 Camadas de Segurança que Todo Agente de IA Precisa](https://www.youtube.com/watch?v=d4nTB8Vui3o) | Breno Vieira LionLab | 28 min | Defesa em camadas para agentes (entrada/ferramenta/saída) |
| [Prompt Injection: Entenda o ataque e a remediação](https://www.youtube.com/watch?v=JENUuD1RjoE) | Guardsi Cybersecurity | 10 min | Ataque de injeção e remediação, visão de segurança |
| [Prompt injection em agentes de IA: ataques e defesas em Rust](https://www.youtube.com/watch?v=sA3QsXF8b1c) | Rustando | 5 min | Injeção via documento e via resultado de ferramenta, com defesa |
| [OWASP Top 10 for LLM Applications 2026: recomendações para uma maior segurança em projetos de IA!](https://www.youtube.com/watch?v=8mpPzFWgR54) | Canal dotNET | 26 min | Taxonomia OWASP de riscos LLM para checklist do módulo |

## 3) Sandbox/confinamento de execução de código → Módulo 8 (guardrails) e Módulo 13 (deploy)

| Vídeo | Canal | Duração | Conceito que cobre |
|---|---|---|---|
| [Pare de expor seu SO para IA. Solução docker pronta!](https://www.youtube.com/watch?v=wqe0VU5L5aU) | Otávio Miranda | 30 min | Rodar agentes de código em containers em vez do host |
| [O que é gVisor? Entenda o isolamento de containers no Kubernetes](https://www.youtube.com/watch?v=uOm7ZniXsf4) | Mateus Muller | 27 min | Isolamento além do container comum (kernel de usuário) |
| [O mínimo que você precisa saber sobre Docker!](https://www.youtube.com/watch?v=ntbpIfS44Gw) | Diolinux | 14 min | Base de containers para quem nunca usou |
| [Meu container tem vulnerabilidades, o que preciso fazer?](https://www.youtube.com/watch?v=Wm-bzo7ETu4) | Docker | 34 min | Vulnerabilidades de imagem e remediação |
| [AWS Nitro Sandboxes Explicado: Um Campo, Sem Custo Extra (Parte 1/4)](https://www.youtube.com/watch?v=2Jg7dVnhpO8) | my2cents ai Brasil | 7 min | Sandbox tipo microVM gerenciado (série em 4 partes) |

## Ressalvas

- Sandbox é o tema mais fino em PT-BR: não há tutorial PT-BR de Firecracker/seccomp/namespaces
  de qualidade encontrado; a trilha usa Docker→gVisor→microVM como progressão e o laboratório
  do curso cobre o confinamento na prática.
- Vídeos de jailbreak "grátis/ilimitado" foram descartados como hype sem conteúdo defensivo.


Verificado com yt-dlp em 2026-12-19: título, canal, duração e idioma (`language=pt/pt-BR`, legendas PT) conferidos nos metadados de cada vídeo. Títulos abaixo são os exatos retornados (alguns localizados pelo YouTube).

## 1) Engenharia de contexto e memória de agentes → M4 (contexto) e M5 (memória)

| Vídeo | Canal | Duração | Conceito | Módulo |
|---|---|---|---|---|
| [Context Engineering: a habilidade MAIS importante para programar com IA (RIP Prompt Engineering)](https://www.youtube.com/watch?v=qcvXSMKpVww) | Rafael Quintanilha – QuantBrasil | 34 min | Contexto como disciplina de programação com IA; o que entra/sai da janela | M4 |
| [Graph, Loop, Harness, Context e Prompt Engineering [EXPLICADO]](https://www.youtube.com/watch?v=cUjl-xoSztw) | Hashtag Programação | 37 min | Mapa das "engenharias" e onde o contexto se encaixa no harness | M4 |
| [Prompt vs Context vs Harness Engineering: O que muda na prática.](https://www.youtube.com/watch?v=PXpI0AsS-RE) | Full Cycle | 12 min | Diferença prática prompt/contexto/harness | M4 |
| [O ERRO que faz seu Agente de IA ESQUECER (memória de verdade em 2026)](https://www.youtube.com/watch?v=iGPcP5tDe_4) | Breno Vieira LionLab | 25 min | Por que agentes esquecem; memória persistente além da sessão | M5 |
| [Como Criar Agentes de IA com Memória: as 3 Camadas](https://www.youtube.com/watch?v=dU3ZnZDh_MM) | Maestros.mp4 | 7 min | Camadas de memória (curta/longa/externa) em visão rápida | M5 |
| [Como fazer qualquer agente revisar a própria memória entre as sessões (Dreaming)](https://www.youtube.com/watch?v=PhiOQQbpCF8) | Rafael Quintanilha – QuantBrasil | 31 min | Consolidação/revisão de memória entre sessões (compactação aplicada) | M5 |

## 2) Embeddings e busca vetorial (pgvector) → M6 (RAG)

| Vídeo | Canal | Duração | Conceito | Módulo |
|---|---|---|---|---|
| [Bytes de Dados \| Entenda o Conceito de Embedding](https://www.youtube.com/watch?v=NqL-sirSg2g) | Luan Moreno \| Engenharia Agêntica | 4 min | O que é um embedding, intuição vetorial | M6 |
| [Embeddings e Vector Search para IA Generativa - O que são, como gerar e usar](https://www.youtube.com/watch?v=fvRyziDmvoA) | Samuel Matioli | 12 min | Gerar embeddings e buscar por similaridade | M6 |
| [Descubra o poder dos Embeddings: Integrando IA com seu código](https://www.youtube.com/watch?v=RSpZ9y8JkzA) | #balta | 25 min | Embeddings integrados a código/aplicação | M6 |
| [Como usar Postgres como VectorDB! Aprenda PgAI e PgVector - Video 1](https://www.youtube.com/watch?v=80w4GVlp_qY) | DataWay | 49 min | pgvector na prática: Postgres como banco vetorial | M6 |
| [RAG na Prática com pgvector e Node.js (Passo a Passo)](https://www.youtube.com/watch?v=6H4IEYt11-0) | JohnnyDev | 6 min | RAG ponta a ponta com pgvector (exemplo curto) | M6 |

## 3) Structured outputs / saída estruturada JSON → M2–M3 (loop e ferramentas)

Oferta PT-BR escassa neste tema: um vídeo direto de structured output, dois de tool/function calling (a outra face do contrato estruturado) e o fundamento de validação com Pydantic.

| Vídeo | Canal | Duração | Conceito | Módulo |
|---|---|---|---|---|
| [LLMs- Saída Estruturada (Structured Output)](https://www.youtube.com/watch?v=_YUzLZP5wrw) | Jose Carlos Macoratti | 24 min | Structured output em LLMs, JSON confiável | M2 |
| [IA na Prática 03 - Function Calling / Tool Calling - IA Chamando funções](https://www.youtube.com/watch?v=LZVjg2NTlJE) | Code4Delphi | 18 min | Function/tool calling: o modelo emite chamadas estruturadas | M3 |
| [Como LLMs Usam APIs e Tools \| Tool Calling na Prática – Aula 5 - Parte 1](https://www.youtube.com/watch?v=x7o82JfWots) | daves technology | 9 min | Tool calling na prática, contrato de argumentos | M3 |
| [Pydantic - Resolvendo um problemão do Python - Validação de Tipo de Dados](https://www.youtube.com/watch?v=xcUugzK3nT8) | Hashtag Programação | 11 min | Validação de schema com Pydantic (base do structured output em Python) | M2 |

## Lacunas que continuam sem bom vídeo PT-BR

- Compactação de contexto e janela (context rot, sumarização incremental) em profundidade: só coberto indiretamente (Dreaming, context engineering).
- Structured outputs com JSON Schema/PydanticOutputParser em PT-BR: praticamente inexistente; manter laboratório próprio ou vídeo EN legendado.
- Índices vetoriais (HNSW vs IVFFlat) e busca híbrida em PT-BR: não encontrado vídeo sólido; o pgvector do DataWay cobre o uso, não o tuning.


Vídeos reais verificados via yt-dlp (título, canal e duração do YouTube). Preferência PT-BR; hype descartado.

## 1) Testes automatizados, TDD e CI em Python — Módulo 2 (loop/verificação) e Módulo 13 (deploy)

| Vídeo | Canal | Duração | Conceito | Módulo |
|---|---|---|---|---|
| [O mínimo que você deveria saber sobre testes unitários - #30diasdepython](https://www.youtube.com/watch?v=pZvhZ-Lr-PE) | Eduardo Mendes | 45 min | Base de testes unitários em Python: o que testar e como estruturar | M2 |
| [Testes Automatizados - Introdução ao pytest #16](https://www.youtube.com/watch?v=iu06CbqYx4k) | Análise e Desenvolvimento de Sistemas | 18 min | pytest na prática: descoberta, asserts, fixtures | M2 |
| [TDD (Test Driven Development) // Programmer's Dictionary](https://www.youtube.com/watch?v=bLdEypr2e-8) | Código Fonte TV | 8 min | Ciclo red-green-refactor explicado de forma direta | M2 |
| [TDD na prática - (Live Coding) com Diego Fernandes e Rodrigo Manguinho](https://www.youtube.com/watch?v=sg1zFpNM5Jw) | Rocketseat | 120 min | TDD aplicado em código real, decisões de design guiadas por teste | M2 |
| [Criando um Workflow AUTOMATIZADO de CI com o Github Actions](https://www.youtube.com/watch?v=F51HlrEeedw) | Fernanda Kipper | 15 min | Pipeline de CI: testes rodando a cada push/PR | M13 |
| [O que é CI e CD? Pra vc aprender e nunca mais esquecer! \| Como usar GitHub Actions?](https://www.youtube.com/watch?v=IKjcdYQvcDo) | Mario Souto - Dev Soutinho | 20 min | Conceitos de CI/CD e GitHub Actions sem enrolação | M13 |

## 2) Git/GitHub: fluxo profissional — Módulo 2 (verificação) e Módulo 13 (deploy)

| Vídeo | Canal | Duração | Conceito | Módulo |
|---|---|---|---|---|
| [Pull request e code review explicado do zero \| Git e GitHub do zero #2](https://www.youtube.com/watch?v=Pb_KdogzJZc) | Eddwan Hallen | 5 min | PR e code review do zero, fluxo de revisão | M2 |
| [git e github - branches, merge e pull request](https://www.youtube.com/watch?v=LtdE9M8x2TQ) | +1 dev | 16 min | Branches, merge e PR na prática | M2 |
| [Git Flow // Programmer's Dictionary](https://www.youtube.com/watch?v=oweffeS8TRc) | Código Fonte TV | 9 min | Modelo de branches Git Flow e quando usar | M13 |
| [Git - git flow na prática](https://www.youtube.com/watch?v=wzxBR4pOTTs) | Angelo Luz | 26 min | Git Flow executado passo a passo | M13 |
| [Curso gratuito Git e Github #9 - Criando branches](https://www.youtube.com/watch?v=lq3nawUnpEI) | Tiago Matos | 11 min | Criação e gestão de branches | M2 |

## 3) Filas/workers, assíncrono e Docker — Módulo 13 (deploy/always-on)

| Vídeo | Canal | Duração | Conceito | Módulo |
|---|---|---|---|---|
| [Live de Python #159 - Celery](https://www.youtube.com/watch?v=ig9hbt-yKkM) | Eduardo Mendes | 143 min | Celery completo: filas, workers, tarefas assíncronas em Python | M13 |
| [Mensageria Pub/Sub na prática com Redis](https://www.youtube.com/watch?v=-KH5w-cUdhw) | Full Cycle | 36 min | Pub/Sub com Redis, base para filas de eventos do agente always-on | M13 |
| [Como funciona o RabbitMQ](https://www.youtube.com/watch?v=2YWHtbZJ0QI) | Full Cycle | 23 min | Broker de mensagens: filas, exchanges, consumidores | M13 |
| [The least you need to know about Docker!](https://www.youtube.com/watch?v=ntbpIfS44Gw) | Diolinux | 14 min | Docker essencial: imagem, container, volume | M13 |
| [APRENDA DOCKER DO ZERO \| O MÍNIMO QUE VOCÊ PRECISA SABER](https://www.youtube.com/watch?v=DdoncfOdru8) | Fernanda Kipper | 44 min | Docker do zero com deploy | M13 |
| [Docker Compose é fácil \| Aprenda Docker Compose em 15 minutos](https://www.youtube.com/watch?v=D_ha0g9yS2E) | Fernanda Kipper | 14 min | Compose para subir agente + Postgres + Redis juntos | M13 |

## Notas

- Lacuna real: filas/workers em PT-BR é escasso; Celery (Eduardo Mendes) e mensageria (Full Cycle) são as referências sólidas encontradas. Postgres como fila (SKIP LOCKED) não tem vídeo PT-BR de qualidade localizado — fica como laboratório próprio do curso.
- Títulos em inglês de canais brasileiros (Fernanda Kipper, Diolinux) são vídeos em português com título otimizado para busca.


---

# Apêndice 3 — curadoria EN com dublagem/legenda PT-BR (lacunas restantes)

Status de idioma verificado nos metadados de cada vídeo (faixa de áudio pt-BR = dublagem).


Vídeos em inglês verificados via yt-dlp (título/canal/duração reais). Status de idioma conferido nos metadados: **dublagem PT-BR** = faixa de áudio `pt-BR` (áudio multilíngue do YouTube); **legenda PT** = sem dublagem, com legenda automática PT disponível.

## 1) Compactação de contexto / context management → M4

- [How we solved Context Management in Agents — Sally-Ann Delucia](https://www.youtube.com/watch?v=esY99nYXxR4) — AI Engineer, 16 min — **dublagem PT-BR** (+ legenda PT automática). Gestão de contexto em agentes em produção: o que manter, resumir e descartar.
- [Quit Tokenmaxxing: 4 Context Engineering Techniques for AI Agents](https://www.youtube.com/watch?v=-q_u6nrVdgo) — AWS Developers, 22 min — **dublagem PT-BR** (+ legenda PT automática). Técnicas práticas de engenharia de contexto e economia de tokens.
- [Context Engineering for Agents](https://www.youtube.com/watch?v=4GiqzUHD5AA) — LangChain, 22 min — **legenda PT** (sem dublagem PT-BR; dublagens em outros idiomas). Referência oficial LangChain de context engineering para agentes.
- [Context Engineering for AI Agents: 4 Failure Modes to Avoid](https://www.youtube.com/watch?v=BwXremQ-i6I) — IBM Technology, 10 min — **legenda PT** (só áudio EN). Modos de falha de contexto: envenenamento, distração, confusão e choque.

## 2) Structured outputs com JSON Schema/Pydantic → M2/M3

- [OpenAI Structured Output - All You Need to Know](https://www.youtube.com/watch?v=fuMKrKlaku4) — Dave Ebbelaar, 25 min — **dublagem PT-BR** (+ legenda PT automática). Structured outputs completos: schema, Pydantic, casos e limites.
- [Pydantic AI - Structured Output Types (Pydantic Models)!](https://www.youtube.com/watch?v=MfRSkBTNoQU) — BugBytes, 8 min — **dublagem PT-BR** (+ legenda PT automática). Tipos de saída estruturada com modelos Pydantic.
- [Structured Output from LLMs: Grammars, Regex, and State Machines](https://www.youtube.com/watch?v=xpvFinvqRCA) — Efficient NLP, 17 min — **dublagem PT-BR** (+ legenda PT automática). Como a restrição de schema funciona por baixo: gramáticas e constrained decoding.
- [OpenAI Structured Outputs + Pydantic: Type-Safe JSON from Any LLM Call](https://www.youtube.com/watch?v=Ibno_G3tCZM) — ByteBuilder, 9 min — **legenda PT** (só áudio EN). JSON tipado e seguro a partir de qualquer chamada LLM.

## 3) MCP avançado (auth, transporte, segurança) → M3

- [Hardening MCP: Advanced Security and Scale for Enterprise AI Hubs | THR978](https://www.youtube.com/watch?v=Hyx12qdA0D0) — Microsoft Events, 26 min — **dublagem PT-BR** (+ legenda PT automática). Endurecimento de MCP em escala enterprise: segurança e governança.
- [Tutorial: Auth for Remote MCP Servers (Step by Step) | OAuth 2.1 with ScaleKit](https://www.youtube.com/watch?v=gl6U8s3zStI) — Alejandro AO, 39 min — **dublagem PT-BR** (+ legenda PT automática). Autenticação OAuth 2.1 em servidor MCP remoto, passo a passo.
- [Intro to OAuth for MCP Servers with Aaron Parecki, Okta](https://www.youtube.com/watch?v=mYKMwZcGynw) — Agentic AI Foundation, 19 min — **legenda PT** (só áudio EN). OAuth para MCP pela referência do tema (Aaron Parecki).
- [MCP Authentication: The Confusing parts Explained](https://www.youtube.com/watch?v=oVHuxXSxr8U) — Arcade, 8 min — **legenda PT** (só áudio EN). As partes confusas da autenticação MCP explicadas de forma direta.

## Resumo de dublagem

- **Dublagem PT-BR (7/12):** AI Engineer (contexto), AWS Developers (contexto), Dave Ebbelaar (structured), BugBytes (structured), Efficient NLP (structured), Microsoft Events (MCP), Alejandro AO (MCP).
- **Legenda PT automática, sem dublagem (5/12):** LangChain, IBM Technology, ByteBuilder, Agentic AI Foundation, Arcade.
- Nenhum vídeo ficou "só EN": todos têm ao menos legenda automática PT.


Verificação por vídeo com `yt-dlp --dump-json`: faixa de áudio `pt-BR` = dublagem PT-BR (áudio multilíngue); legenda automática `pt` = legenda PT gerada; sem faixa PT = só EN com legenda automática PT.

## 1) pgvector HNSW vs IVFFlat, tuning e busca híbrida (BM25+vetor, RRF) → M6

- [Speed vs Accuracy - IVFFlat vs HNSW Benchmark in PGVector (PostgreSQL) | Python Tutorial](https://www.youtube.com/watch?v=UV0R6yG42I4) — Sunny Solanki - CoderzColumn, 19 min — **dublagem PT-BR** + legenda automática PT. Benchmark prático IVFFlat vs HNSW: latência x recall, parâmetros de índice.
- [PostgreSQL Hybrid Search Course – Keyword (BM25) + Vector Retrieval](https://www.youtube.com/watch?v=kT7nXO32L-Q) — freeCodeCamp.org, 60 min — **dublagem PT-BR** + legenda automática PT. Curso completo de busca híbrida no Postgres: BM25 + vetor, fusão de rankings.
- [The Complete Guide to Hybrid Search in RAG (BM25 + Embeddings + Reranker)](https://www.youtube.com/watch?v=XvKiTfd6Xvo) — Dave Ebbelaar, 59 min — **dublagem PT-BR** + legenda automática PT. Híbrida em RAG com reranker e avaliação.
- [Hybrid Search in RAG Explained | BM25 + Semantic Search + RRF (Complete Guide)](https://www.youtube.com/watch?v=D8LmsEOJvPI) — Yash Patil, 29 min — **dublagem PT-BR** + legenda automática PT. RRF explicado e aplicado.
- [pgvector HNSW vs IVFFlat Indexing: Cut Latency and Cost in Python](https://www.youtube.com/watch?v=6pRQ6_aHR8E) — Professor Py: Information Retrieval with Python, 8 min — só EN, legenda automática PT. Comparação curta e direta dos índices.

## 2) Postgres como fila: SKIP LOCKED / job queue → M13

- [Using your Database as a Queue? Good or bad idea?](https://www.youtube.com/watch?v=DOaDpHh1FsQ) — CodeOpinion, 10 min — **dublagem PT-BR** + legenda automática PT. Quando banco-como-fila faz sentido e seus limites.
- [Use Postgres as a job queue (no Redis or RabbitMQ): SKIP LOCKED, retries and pgmq](https://www.youtube.com/watch?v=Ueajcl39p60) — Prepare-sh, 12 min — só EN, legenda automática PT. SKIP LOCKED, retries e pgmq na prática.
- [Postgres Job Queue in Go: SKIP LOCKED, Leases, Retries, Dead Letters](https://www.youtube.com/watch?v=IHZNAaFg57g) — The Failure Mode, 8 min — só EN, legenda automática PT. Leases, retries e dead-letter: o desenho completo de fila confiável.

## 3) Embeddings: fundamentos profundos → M6

- [Transformers, the tech behind LLMs | Deep Learning Chapter 5](https://www.youtube.com/watch?v=wjZofJX0v4M) — 3Blue1Brown, 27 min — **dublagem PT-BR** + legenda PT (manual). Embeddings dentro do transformer, visual e profundo.
- [Understanding Embeddings in RAG and How to use them - Llama-Index](https://www.youtube.com/watch?v=v6g8eo86T8A) — Prompt Engineering, 16 min — **dublagem PT-BR** + legenda automática PT. Embeddings aplicados a RAG.
- [Embeddings Deep Dive | How AI Converts Meaning into Vectors | AI System Design Masterclass #8](https://www.youtube.com/watch?v=a3sRnXbWS-A) — CareerClust, 23 min — só EN (sem faixa PT-BR), legenda automática PT. Significado→vetor em profundidade.

Nota: a maioria dos canais grandes já tem áudio multilíngue com faixa pt-BR no YouTube; canais menores de nicho (fila Postgres) seguem só EN com legenda automática PT — registrado por vídeo acima, sem exceção inventada.


Vídeos em inglês verificados via yt-dlp (título/canal/duração e faixas de áudio/legenda conferidos nos metadados). Status honesto por vídeo: **dublagem PT-BR** = faixa de áudio `pt-BR` (áudio multilíngue do YouTube); **legenda PT automática** = sem dublagem, só legenda automática em português.

## 1) Sandbox de execução de código para agentes → M8/M13

- [E2B Agent Sandboxes: The Space to Place your Claude Agents](https://www.youtube.com/watch?v=1ECn5zrVUB4) — IndyDevDan, 26 min — **dublagem PT-BR** — sandbox gerenciado (E2B) para agentes de código na prática: isolar execução, arquivos e ferramentas fora da máquina do usuário.
- [Which Sandbox Can Actually Hold an AI Agent? (Docker, gVisor, Firecracker)](https://www.youtube.com/watch?v=B0oDptfLqKc) — Cloud Codes, 13 min — legenda PT automática — comparativo Docker × gVisor × Firecracker: nível de isolamento, custo e quando cada um segura um agente.
- [The Enemy Within: Running Untrusted Code with gVisor - Ian Lewis, Google](https://www.youtube.com/watch?v=sV8HKlwsFag) — The Linux Foundation, 35 min — legenda PT automática — gVisor por dentro (Sentry/Gofer, interceptação de syscalls) direto da fonte.
- [Container Security Fundamentals - Seccomp](https://www.youtube.com/watch?v=A8fUTO8vY4Q) — Datadog, 7 min — legenda PT automática — seccomp como camada de confinamento: filtrar syscalls do processo do agente.

## 2) Segurança de agentes / prompt injection avançado → M8

- [OWASP's Top 10 Ways to Attack LLMs: AI Vulnerabilities Exposed](https://www.youtube.com/watch?v=gUNXZMcd2jU) — IBM Technology, 25 min — legenda PT automática — OWASP Top 10 para LLMs como mapa de ameaças do módulo de guardrails.
- [Securing AI Agents: How to Prevent Hidden Prompt Injection Attacks](https://www.youtube.com/watch?v=5ZA1lTxTH3c) — IBM Technology, 10 min — legenda PT automática — injeção indireta/oculta em conteúdo que o agente lê (repo, web, resultado de ferramenta) e defesas.
- [Ultimate Guide to Prompt Injection: Step by Step Tutorial](https://www.youtube.com/watch?v=oI4Ud6Jk3IM) — Aikido Security, 19 min — legenda PT automática — tutorial prático de ataques e remediação, bom para montar as sondas adversariais do laboratório.
- [AI Security & Guardrails | Prompt Injection, Jailbreaks & Safe Tool Use | FDE Full Course #19](https://www.youtube.com/watch?v=xptmzzALBto) — Coder Army, 66 min — legenda PT automática — aula longa: guardrails, jailbreaks e uso seguro de ferramentas (aprovação, menor privilégio).

## 3) Evals de agentes em profundidade → M9

- [How to Systematically Setup LLM Evals (Metrics, Unit Tests, LLM-as-a-Judge)](https://www.youtube.com/watch?v=a3SMraZWNNs) — Dave Ebbelaar, 55 min — **dublagem PT-BR** — sistema de evals: métricas, testes unitários de comportamento, LLM-as-judge e regressão.
- [How to Write Your First AI Eval - SallyAnn DeLucia, Arize AI](https://www.youtube.com/watch?v=gv4w23xYj-0) — AI Engineer, 35 min — **dublagem PT-BR** — escrever o primeiro eval: dataset, grader e critério de aprovação.
- [How to Evaluate AI Agents: Benchmark Design | Stanford CS329Z Lecture 12 with John Yang](https://www.youtube.com/watch?v=_iVIugwpiUI) — Stanford Online, 81 min — **dublagem PT-BR** — desenho de benchmark de agentes: tarefas, ambiente, métrica e validade.
- [How SWE-bench Was Built | Stanford CS329Z Guest Lecture with Carlos Jimenez, Alex Wettig & John Yang](https://www.youtube.com/watch?v=heiGKFgvJvk) — Stanford Online, 82 min — **dublagem PT-BR** — como construir benchmark de agente de programação a partir de issues reais; base do capstone.

## Resumo de acessibilidade

- Com **dublagem PT-BR**: 5 de 12 (E2B/IndyDevDan e os 4 de evals).
- Com **legenda PT automática** (sem dublagem): 7 de 12 (sandbox comparativo/gVisor/seccomp e os 4 de segurança).
- Nenhum finalista ficou só em inglês sem legenda PT automática.

