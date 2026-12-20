# Curadoria complementar A — MCP/ferramentas, guardrails/segurança, sandbox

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
