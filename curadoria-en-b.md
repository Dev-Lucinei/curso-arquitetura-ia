# Curadoria EN (dublagem PT-BR quando disponível) — pgvector, fila Postgres, embeddings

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
