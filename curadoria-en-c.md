# Curadoria EN complementar C — sandbox, segurança de agentes, evals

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
