# Metodologia didática e interativa do curso

Como construir este curso para ser didático e interativo, com as técnicas de maior evidência no mercado e na ciência da aprendizagem, aplicadas ao agente de programação que o aluno constrói módulo a módulo. Diagramas de fluxo (Mermaid, versionáveis no Git) são a ferramenta padrão de abstração para contexto complexo.

## 1. Princípios (evidência → decisão de design)

| Princípio | O que a evidência diz | Decisão neste curso |
|---|---|---|
| Carga cognitiva (Sweller) | Memória de trabalho é limitada; carga estranha (design ruim) rouba a aprendizagem | Um conceito novo por aula; divulgação progressiva; diagrama antes do código |
| Multimídia (Mayer) | Palavras + imagem relevante aprendem melhor que palavras só; rótulo junto ao diagrama | Todo conceito complexo abre com diagrama de fluxo rotulado, texto curto ao lado |
| Dual coding | Canal visual + verbal codificam melhor juntos | Vídeo de referência + diagrama + código, nunca só um dos três |
| Aprendizagem ativa | Passivo tem a menor retenção; decidir e ver consequência fixa | Cenários de decisão, simulações, hotspots em diagramas |
| Retrieval practice | Recuperar da memória fortalece mais que reler | Quiz de recuperação no início de cada módulo, sem consultar |
| Espaçamento | Prática distribuída vence concentrada (10–30%) | Revisões espaçadas: 1 dia, 1 semana, 1 mês após cada módulo |
| Interleaving | Misturar tipos de problema melhora discriminação e transferência | Exercícios misturam módulos anteriores, não só o atual |
| Worked examples + fading | Novato aprende mais de exemplo resolvido; andaime some aos poucos | Exemplo completo → exemplo com lacunas (Parsons) → problema aberto |
| Project-based incremental | Um projeto só, crescendo, motiva e documenta progresso | O agente de programação é o projeto único; commit por módulo |
| Feedback imediato | Autograder com teste visível acelera correção | Testes do módulo rodam na hora; critério de aceite é executável |
| Autonomia | Escolha real aumenta motivação mais que técnicas isoladas | Aluno escolhe stack dentro de trilhas e o repo do capstone |

Fontes consultadas: Adobe eLearning (design engajante e interativo), San Diego Online (12 práticas de design instrucional), eSkilled (carga cognitiva, Mayer, Bloom), EchoPo (ADDIE/SAM, Gagné, dual coding), revisões de retrieval/spacing/interleaving, ACM CHI'21 (Faded Parsons Problems), Berkeley EECS (Parsons com autograder), guias de Mermaid/C4. Links no fim.

## 2. Anatomia de cada aula (molde fixo)

```mermaid
flowchart TD
    A[Recuperação: 3 perguntas do módulo anterior] --> B[Objetivo mensurável da aula]
    B --> C[Diagrama de fluxo do conceito]
    C --> D[Vídeo de referência linkado]
    D --> E[Exemplo resolvido comentado]
    E --> F[Exemplo com lacunas: completar o código]
    F --> G[Laboratório no projeto do agente]
    G --> H{Testes do critério de aceite}
    H -->|falhou| I[Feedback específico + dica em camadas]
    I --> G
    H -->|passou| J[Commit + registro no diário de bordo]
    J --> K[Quiz de saída + agendar revisão espaçada]
```

Regras do molde:
- Vídeo nunca é a aula inteira: é a referência teórica entre o diagrama e a prática.
- Interação só quando reforça o objetivo; clique decorativo é carga estranha.
- Dica em camadas (conceito → pista → trecho) antes de mostrar a solução.
- Toda aula termina com artefato no repositório do aluno.

## 3. Diagramas como abstração padrão

Um diagrama por pergunta. Tipos e uso no curso:

| Pergunta | Diagrama | Onde |
|---|---|---|
| Como o sistema se encaixa? | Contexto/arquitetura (C4) | M0, M1, M13 |
| Qual a ordem e as decisões? | Fluxograma | Loop do agente, guardrails, roteamento |
| Quem chama quem, quando? | Sequência | Tool calling, MCP, aprovação HITL |
| Quais estados e transições? | Estados | Sessão, tarefa, aprovação |
| Quais dados e relações? | ER | Memória, RAG, filas |
| Como os conceitos se ligam? | Mapa conceitual | Abertura de cada módulo |

Regras de desenho: no máximo ~9 caixas por diagrama (limite de memória de trabalho); rótulo na seta, não em legenda distante; uma cor por papel (entrada, decisão, ação, erro); diagrama versionado em Mermaid no mesmo PR do código que ele descreve.

### 3.1 Loop do agente (M2)

```mermaid
flowchart TD
    T[Tarefa] --> P[Planejar]
    P --> A[Ação: ferramenta]
    A --> O[Observar resultado]
    O --> V{Verificação: testes passam?}
    V -->|não| C[Corrigir com base no erro]
    C --> P
    V -->|sim| E[Entregar com evidência]
    O --> L{Limite de iterações/custo}
    L -->|estourou| B[Declarar bloqueado, sem inventar]
```

### 3.2 Tool calling e aprovação (M3 + M8)

```mermaid
sequenceDiagram
    participant U as Usuário
    participant Ag as Agente
    participant G as Guardrail
    participant F as Ferramenta
    U->>Ag: tarefa
    Ag->>G: ação proposta (ferramenta + argumentos)
    G->>G: classe de risco A/B/C
    alt classe C
        G->>U: pedir aprovação da ação exata
        U-->>G: aprova / rejeita
    end
    G->>F: executar se permitido
    F-->>Ag: observação estruturada
    Ag-->>U: resultado + evidência
```

### 3.3 Contexto e memória (M4 + M5)

```mermaid
flowchart LR
    S[Sessão atual] --> W[Janela de contexto]
    H[Histórico longo] -->|compactar| R[Resumo]
    R --> W
    M[Memória longa Postgres] -->|recuperar relevante| W
    W --> LLM[Modelo]
    LLM -->|fato novo importante| M
```

### 3.4 RAG híbrido do repositório (M6)

```mermaid
flowchart TD
    Q[Pergunta] --> B1[Busca lexical BM25]
    Q --> B2[Busca vetorial pgvector]
    B1 --> F[Fusão RRF]
    B2 --> F
    F --> RR[Reranker]
    RR --> CTX[Contexto com fontes]
    CTX --> RESP[Resposta citando arquivo:linha]
```

### 3.5 Subagentes (M7)

```mermaid
flowchart TD
    ORQ[Orquestrador] --> D1[Subagente: explorar repo]
    ORQ --> D2[Subagente: implementar]
    ORQ --> D3[Subagente: revisar]
    D1 --> ORQ
    D2 --> ORQ
    D3 --> ORQ
    ORQ --> V{Verificador independente}
    V -->|reprovou| D2
    V -->|aprovou| FIM[Entrega]
```

### 3.6 Evals e observabilidade (M9 + M10)

```mermaid
flowchart LR
    RUN[Execução do agente] --> TR[Trace Langfuse]
    TR --> EV[Evaluators: regra + LLM-as-judge]
    EV --> DS[Dataset de regressão]
    DS --> CI[CI: roda evals a cada PR]
    CI -->|regressão| AL[Alerta + bloquear merge]
```

### 3.7 Roteamento e custo (M11)

```mermaid
flowchart TD
    T[Tarefa] --> R{Roteador por etapa}
    R -->|simples| MB[Modelo barato/local]
    R -->|complexa| MF[Modelo forte]
    MB --> CACHE[Prompt caching]
    MF --> CACHE
    CACHE --> MED[Medição: tokens, custo, latência]
```

### 3.8 Deploy always-on (M13)

```mermaid
flowchart LR
    EV[Evento: issue, agenda, webhook] --> FILA[Fila Postgres SKIP LOCKED]
    FILA --> W[Worker]
    W --> AG[Agente em sandbox]
    AG --> PR[Pull request com evidência]
    PR --> HUM[Revisão humana]
```

## 4. Interatividade por tipo (e onde usar)

- **Hotspots em diagrama**: clicar numa caixa do fluxo abre a explicação e o vídeo daquele passo (M1, M8).
- **Arrastar e ordenar (Parsons)**: reconstruir o loop do agente ou uma função com lacunas (M2, M3).
- **Cenário ramificado**: "o agente quer rodar `rm -rf` — aprovar, rejeitar, restringir?" com consequência imediata (M8).
- **Simulação segura**: agente roda em repo descartável; errar não quebra nada real (todos os labs).
- **Quiz de recuperação**: início e fim de módulo, feedback explicando o erro.
- **Laboratório com autograder**: testes visíveis + testes ocultos do critério de aceite.
- **Revisão entre pares**: PR do módulo revisado por outro aluno com rubrica.
- **Diário de bordo**: aluno registra decisão, erro e correção — vira material de revisão espaçada.

## 5. Avaliação

```mermaid
flowchart TD
    F[Formativa: quiz + lab com feedback] --> S[Somativa por módulo: critério executável]
    S --> CAP[Capstone: benchmark em repo não visto]
    CAP --> R1{Rodada 1 verde?}
    R1 -->|não| F
    R1 -->|sim| R2{Rodada 2 verde?}
    R2 -->|sim| CERT[Projeto final funcional + portfólio]
```

- Objetivos escritos com verbo de Bloom mensurável ("implementar", "avaliar"), nunca "entender".
- Rubrica pública desde o M0; aluno sabe como será avaliado antes de começar.
- Certificado só com capstone verde em duas rodadas — o mesmo critério do projeto.

## 6. Ritmo e retenção

- Aulas curtas (vídeo de referência recortado por capítulo quando longo; foco < 15 min por bloco).
- Sessões distribuídas: 3–4 sessões/semana vencem maratona de fim de semana.
- Revisão espaçada agendada por módulo (1d/7d/30d) com quiz de recuperação.
- Gamificação leve e honesta: progresso visível do agente (peças construídas), não pontos vazios.
- Acessibilidade: legenda/transcrição em todo vídeo, contraste, navegação por teclado, diagrama com texto alternativo descritivo.

## 7. Produção do curso (processo)

1. **ADDIE enxuto / SAM**: prototipar um módulo, testar com 3–5 alunos, ajustar, repetir.
2. Cada módulo nasce com: objetivo, diagrama, vídeo linkado, exemplo resolvido, lab, autograder, quiz.
3. Métricas por módulo: conclusão, tempo, taxa de acerto do lab, onde travam — e iterar onde o dado apontar.
4. Diagramas e código versionados juntos; vídeo de referência nunca é copiado, é linkado.

## Fontes

- https://elearning.adobe.com/2026/11/how-to-design-elearning-courses-that-keep-learners-engaged/
- https://elearning.adobe.com/2026/01/how-to-design-interactive-e-learning-experiences-that-truly-engage-modern-learners/
- https://onlinedegrees.sandiego.edu/instructional-design-best-practices/
- https://aicoursecreator.eskilled.io/pt-br/blog/desenvolvimento-de-e-learning-e-design-instrucional-construindo-melhores-cursos-digitais/
- https://echopo.com/training-program-design-best-practices
- https://learnings.n14n.dev/plans/learning-how-to-teach/02-memory-and-retrieval/
- https://walfer.ch/research/publication/WPID-2026-0008
- https://dl.acm.org/doi/fullHtml/10.1145/3411764.3445228
- https://www2.eecs.berkeley.edu/Pubs/TechRpts/2022/EECS-2022-173.html
- https://yvira.org/artigo/como-os-mapas-conceituais-podem-favorecer-a-compreensao-no-processo-de-ensino-aprendizagem/
- https://mermaidviewer.net/guides/software-architecture-with-mermaid

## Padrão da etapa de vídeo (definido pela usuária em 2026-12-19)

Cada vídeo da trilha ganha, na própria etapa interativa, os conceitos abordados neste padrão, adaptado para interação (não texto estático):
1. **Resumo executivo** curto do vídeo.
2. **Conteúdo detalhado** por conceito/padrão, cada um com diagrama de fluxo clicável, exemplo e mini-verificação (pergunta ou escolha com feedback) — ex.: workflow vs agente, encadeamento, roteamento, paralelização, orquestrador-trabalhadores, avaliador-otimizador, agente autônomo.
3. **Insights e conexões** com o projeto do aluno.
4. **Checklist de revisão** marcável e salvo, alimentando a revisão espaçada.
