# Data Plan

No external data sources: the artifact is populated by user input and its own actions.

Course content provenance: Capítulo 1 material from the user's course files
(`~/workspace/curso-arquitetura-ia/`), including the three reference-video URLs
already in the client. The seven architectural patterns (fundamentos
workflow vs. agente, encadeamento de prompts, roteamento, paralelização,
orquestrador-trabalhadores, avaliador-otimizador, agente autônomo), the four
insights and the six-item review checklist were supplied verbatim by the user
in chat on 2026-12-19 and adapted into interactive simulations.

Attribution correction (2026-12-19, verified against the video transcripts
by the parent agent): the seven patterns are content of video 1 only,
"COMO CONSTRUIR AGENTES DE IA (sem hype)" (chapters Blocos Fundamentais,
Padrões, Princípios Fundamentais; source Anthropic "Building Effective
Agents"), and now live entirely in video 1's block with their simulations,
insights, quiz and checklist. Videos 2 and 3 carry their own real content,
supplied in the same correction: video 2 "Engenharia de IA: O Manual para
Parar de Brincar" (problema do iniciante, dois pilares vender/construir,
sistemas não modelos, métrica 70%→75% e retenção, método/filtro de ideias)
and video 3 "3 Lies About AI Systems | Avoid or Fail" (marketing e
desinformação, estágio de consciência do cliente, mentiras do agente
isolado/frameworks como SO/infraestrutura, sistemas vs. plataformas,
engenharia para pivotar, constância e fundamentos), each as resumo
executivo, explorable concepts with simulations, insights, quiz and
checklist saved in progress. The earlier 3+2+2 distribution of the patterns
across the three videos was wrong and was removed.

Capítulo 2 (Módulo 1 — Especificação e arquitetura: harness, framework,
runtime), added 2026-12-19 at the user's request ("Construa o Capítulo 2 no
mesmo molde"): content from `~/workspace/curso-arquitetura-ia/CURSO.md`
(Módulo 1: objetivo, conceitos, peça SPEC.md, laboratório de specs atômicas,
critério de aceite) and `METODOLOGIA.md` (fixed lesson mould). Four main
videos with per-video blocks, URLs supplied in the build request:
https://www.youtube.com/watch?v=DJE0LL0CuUQ (SDD),
https://www.youtube.com/watch?v=2AGkhMnh4ZU (arquitetura/camadas),
https://www.youtube.com/watch?v=fVdXQR4ctTo (harness),
https://www.youtube.com/watch?v=95P8eGRAeGg (LangChain/LangGraph);
concepts per video as supplied in the request. The module's other four
videos from CURSO.md are listed as complementares (not required):
https://www.youtube.com/watch?v=j3Hg_GrUhRA,
https://www.youtube.com/watch?v=KqPUG2wfLDg,
https://www.youtube.com/watch?v=3T-0zaHdxok,
https://www.youtube.com/watch?v=BLgkYCNLSCs.
Progress is stored per chapter in one JSON document; the legacy
Capítulo-1-only document is read as chapter 1 state, preserving saved
progress.

Capítulos 3, 4 e 5 (Módulos 2, 3 e 4), added 2026-12-19 at the user's
request ("prossiga construindo cada capitulo no mesmo molde dos dois
primeiros"), scoped by the parent agent to this batch: content from
`~/workspace/curso-arquitetura-ia/CURSO.md` (Módulos 2–4: objetivo,
conceitos, peça construída, laboratório, critério de aceite),
`METODOLOGIA.md` (8-station mould) and per-video chapters in
`catalogo.json`/`meta/` for concept attribution — each video block
carries only that video's content. Main videos: Capítulo 3
https://www.youtube.com/watch?v=1B1KHOeEpAQ,
https://www.youtube.com/watch?v=9bSzZ-9eUkM,
https://www.youtube.com/watch?v=ObX84gnxdHM,
https://www.youtube.com/watch?v=ij9a55_rib4; Capítulo 4
https://www.youtube.com/watch?v=ZqlpCliftQg,
https://www.youtube.com/watch?v=cCJtjjKyZ7M,
https://www.youtube.com/watch?v=zzhEz8jkM1s; Capítulo 5
https://www.youtube.com/watch?v=aMJUnOeOs2k,
https://www.youtube.com/watch?v=iXZ8xZeKKng,
https://www.youtube.com/watch?v=65oPW7pf0VE. Complementary videos from
the CURSO.md appendices (PT-BR curation and EN with PT-BR dubbing/
subtitles) are listed per module: structured outputs/Pydantic/TDD/
pytest/PR (Cap. 3), MCP/function calling/MCP hardening/OAuth (Cap. 4),
context engineering/compactação (Cap. 5), URLs copied verbatim from
CURSO.md. Labs are deterministic in-app simulations (mock loop in 5
scenarios incl. blocked; tool-contract battery incl. path escape;
simulated token budget vs. naive context), graded in the app.
Progress is stored per chapter in the same JSON document (cap3/cap4/
cap5 added; chapters 1–2 state read unchanged). Chapters 6–15 remain
for later batches.

Capítulos 6, 7 e 8 (Módulos 5, 6 e 7), added 2026-12-19 in the next
batch of the same request ("prossiga construindo cada capitulo no
mesmo molde"): content from `~/workspace/curso-arquitetura-ia/CURSO.md`
(Módulos 5–7: objetivo, conceitos, peça construída, laboratório,
critério de aceite), `METODOLOGIA.md` (8-station mould) and per-video
chapters in `catalogo.json` for concept attribution — each video block
carries only that video's content. Main videos: Capítulo 6
https://www.youtube.com/watch?v=1OEkjwmEOi8,
https://www.youtube.com/watch?v=ODzB91DWYPg,
https://www.youtube.com/watch?v=m-SqTgZDiAc; Capítulo 7
https://www.youtube.com/watch?v=0tnjqwBiWik,
https://www.youtube.com/watch?v=LZoLvV7p25A,
https://www.youtube.com/watch?v=KFk_WtdAigY,
https://www.youtube.com/watch?v=hgLpzI85-cs (the module's other two
videos, https://www.youtube.com/watch?v=o2QbQ7ilQ5Q and
https://www.youtube.com/watch?v=m6Q9x678myU, listed as complementares);
Capítulo 8 https://www.youtube.com/watch?v=4Vam2NJLFrw,
https://www.youtube.com/watch?v=JAz0jPetSjI,
https://www.youtube.com/watch?v=YLVvZDip27s,
https://www.youtube.com/watch?v=maxMAHJZ0tg (the module's fifth video,
https://www.youtube.com/watch?v=t_io814HKHQ, listed as complementar).
Complementary videos from the CURSO.md appendices (PT-BR curation and
EN with PT-BR dubbing) are listed per module: memória/camadas/
consolidação (Cap. 6), embeddings/pgvector/busca híbrida com
BM25+vetor+RRF+reranker e HNSW/IVFFlat (Cap. 7), URLs copied verbatim
from CURSO.md. Labs are deterministic in-app simulations graded in the
app: memória/sessões in 5 scenarios (recall cross-thread, delete,
curadoria, isolamento por projeto, migração), pipeline RAG with
simulated recall@5 on a 20-question golden set (híbrida vs. isolados,
citação arquivo:linha), delegação a subagentes in 5 scenarios
(contrato, verificação independente, conflito detectado, orçamento e
contexto isolado). Progress is stored per chapter in the same JSON
document (cap6/cap7/cap8 added; chapters 1–5 state read unchanged).
Chapters 9–15 remain for later batches.

Capítulos 9, 10 e 11 (Módulos 8, 9 e 10), added 2026-12-19 in the next
batch of the same request ("prossiga construindo cada capitulo no
mesmo molde"): content from `~/workspace/curso-arquitetura-ia/CURSO.md`
(Módulos 8–10: objetivo, conceitos, peça construída, laboratório,
critério de aceite), `METODOLOGIA.md` (8-station mould) and per-video
chapters in `catalogo.json` for concept attribution — each video block
carries only that video's content. Main videos: Capítulo 9
https://www.youtube.com/watch?v=gGY1vn94rV8,
https://www.youtube.com/watch?v=FV_P03nn_Vk; Capítulo 10
https://www.youtube.com/watch?v=ME8J4iBWVIo,
https://www.youtube.com/watch?v=Xr-IWF4GIiU,
https://www.youtube.com/watch?v=zzhEz8jkM1s,
https://www.youtube.com/watch?v=etB9YIeIc7Q,
https://www.youtube.com/watch?v=5g5rqrsqOZQ; Capítulo 11
https://www.youtube.com/watch?v=OpO9z12XgOk (the module's only
reference video; no complementary curation for observability, so the
block carries all six of its concepts and depth comes from the lab).
Complementary videos from the CURSO.md appendices are listed per
module: guardrails/prompt injection/OWASP/sandbox PT-BR and EN with
PT-BR dubbing/subtitles (Cap. 9), evals in depth EN with PT-BR
dubbing (Cap. 10), URLs copied verbatim from CURSO.md. Labs are
deterministic in-app simulations graded in the app: approval policy
under adversarial probes (classes A/B/C, replay, swapped arguments
and cross-session must fail with zero effect, rejection logged),
eval-suite design with simulated metrics (golden set, combined
graders, calibrated judge, regression gate, model decision by
report), and tracing/instrumentation with a planted-failure
diagnosis (end-to-end spans, cost/latency per step, secret
redaction, trace converted into an eval case). Progress is stored
per chapter in the same JSON document (cap9/cap10/cap11 added;
chapters 1–8 state read unchanged). Chapters 12–15 remain for the
final batch.

Capítulos 12, 13, 14 e 15 (Módulos 11, 12, 13 e 14 — leva final, curso
completo), added 2026-12-19 in the final batch of the same request
("prossiga construindo cada capitulo no mesmo molde"): content from
`~/workspace/curso-arquitetura-ia/CURSO.md` (Módulos 11–14: objetivo,
conceitos, peça construída, laboratório, critério de aceite e o
capstone), `METODOLOGIA.md` (8-station mould) and per-video chapters in
`catalogo.json` for concept attribution — each video block carries only
that video's content. Main videos: Capítulo 12
https://www.youtube.com/watch?v=F5A5VHAbBbQ,
https://www.youtube.com/watch?v=3nM_gAVnOBo,
https://www.youtube.com/watch?v=HwvGUNgIvO4,
https://www.youtube.com/watch?v=kBh5HL46oq0,
https://www.youtube.com/watch?v=WTm1yJhuoVU (the module's sixth video,
https://www.youtube.com/watch?v=R466cydxUJ8, listed as complementar);
Capítulo 13 https://www.youtube.com/watch?v=XpRIRJo6i9I,
https://www.youtube.com/watch?v=mGowCtQ-nnY,
https://www.youtube.com/watch?v=t_io814HKHQ (no complementary curation
for interface); Capítulo 14 https://www.youtube.com/watch?v=uezD0dRdz9Q,
https://www.youtube.com/watch?v=GO6KZ2sooGY,
https://www.youtube.com/watch?v=Psue1dCqop0,
https://www.youtube.com/watch?v=i0SuV9yTv7o (the module's other four
videos and the filas/Docker/sandbox curation from the CURSO.md
appendices listed as complementares, URLs copied verbatim); Capítulo 15
https://www.youtube.com/watch?v=VHAWV5JY5Ug,
https://www.youtube.com/watch?v=q7DcWtTsLTc,
https://www.youtube.com/watch?v=dJmT-qLg7as. Labs are deterministic
in-app simulations graded in the app: routing A/B with simulated
quality/cost/latency vs. single-model baseline plus fallback/budget/
cache probes; interface design under 5 usage scenarios (external user
via UI only, approval card, refresh, typed outcome, three surfaces);
always-on deploy under 5 operational scenarios (offline event,
redelivery idempotency, redeploy from zero, two tenants, sandbox);
final capstone benchmark integrating all chapters (unseen repo,
bugfix/feature/refactor, 2 consecutive green rounds, declared budget,
trace→eval→fix→re-eval cycle, evidence-based defense). A course
conclusion screen shows progress across all 15 chapters and the course
acceptance checklist. Progress is stored per chapter in the same JSON
document (cap12/cap13/cap14/cap15 added; chapters 1–11 state read
unchanged; chapter 16 is the conclusion view).
