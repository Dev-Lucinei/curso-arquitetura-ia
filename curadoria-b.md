# Curadoria complementar B — contexto/memória, embeddings/pgvector, structured outputs (PT-BR)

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
