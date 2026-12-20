# Capítulo 1 — Sistema, não modelo: enquadrando o agente de programação

> Módulo 0 do curso. Ao final deste capítulo você terá o repositório do projeto final iniciado, com o problema, o usuário, a métrica de sucesso e os riscos escritos e verificados por um corretor automático. Nenhuma chamada a LLM ainda — de propósito.

**Tempo estimado:** 3 h (vídeos ~50 min + laboratório ~2 h)
**Pré-requisitos:** Python intermediário, Git, linha de comando
**Peça do agente construída:** `README.md` do projeto + `ADR-001.md` (primeira decisão de arquitetura)

---

## 1. Recuperação (5 min, sem consultar)

Responda de memória, depois confira no gabarito ao fim:

1. Qual a diferença entre "modelo" e "sistema" num produto de IA?
2. Por que um agente de programação precisa de verificação (testes), e não só de um modelo bom?
3. O que acontece se a métrica de sucesso for "respostas que parecem boas"?

## 2. Objetivo mensurável

Ao terminar, você será capaz de **especificar** um agente de programação como sistema: problema, usuário, tarefa, entrada/saída, métrica verificável e riscos — em documento versionado que passa no corretor do laboratório.

## 3. O conceito em um diagrama

Um agente útil não é o modelo. É o sistema ao redor dele:

```mermaid
flowchart TD
    U[Usuário com uma tarefa] --> H[Harness: loop, ferramentas, limites]
    H --> M[Modelo: propõe ações]
    M --> H
    H --> F[Ferramentas: ler, editar, testar]
    F --> R[Repositório]
    H --> V{Verificação: testes e critérios}
    V -->|passou| E[Entrega com evidência]
    V -->|falhou| H
```

Leia o diagrama assim: o modelo só **propõe**. Quem executa, limita e verifica é o harness. Se o sistema falha, quase sempre a falha está numa dessas caixas — não "na IA".

### Sistema vs. modelo

| | Modelo | Sistema |
|---|---|---|
| O que é | LLM que prevê texto/ações | Modelo + harness + ferramentas + dados + verificação |
| Falha típica | Alucina, erra formato | Sem limite, sem teste, sem aprovação |
| Você controla | Escolha e prompt | Tudo o resto — é onde está o trabalho |

### Problema → pessoa → tarefa

Antes de qualquer framework, responda nesta ordem:

```mermaid
flowchart LR
    P[Problema real] --> PE[Pessoa que sofre o problema]
    PE --> T[Tarefa concreta e repetível]
    T --> ME[Métrica verificável]
    ME --> S[Sistema mínimo que move a métrica]
```

Se você começar pelo sistema ("quero usar LangGraph"), constrói solução procurando problema. O curso inteiro segue a seta da esquerda para a direita.

## 4. Vídeos de referência

Assista nesta ordem; cada um cobre um conceito do capítulo:

1. [COMO CONSTRUIR AGENTES DE IA (sem hype)](https://www.youtube.com/watch?v=o1BqdXblTeo) (27 min) — o enquadramento anti-hype do sistema.
2. [Engenharia de IA: O Manual para Parar de Brincar](https://www.youtube.com/watch?v=qJeDPgTEfp0) (23 min) — engenharia aplicada vs. brincar com modelo.
3. Complementar: [3 Lies About AI Systems | Avoid or Fail](https://www.youtube.com/watch?v=CmAKg5DrHhM) (19 min) — mentiras que quebram sistemas.

Enquanto assiste, anote no diário de bordo: **uma decisão** que você tomaria igual e **uma** que faria diferente no seu agente, com o porquê.

## 5. Exemplo resolvido (leia, não copie)

Ficha de um agente de programação, preenchida:

- **Problema:** correções pequenas em repositórios Python consomem horas de contexto de um dev sênior.
- **Pessoa:** tech lead de time pequeno, revisa PRs.
- **Tarefa:** dado um issue e um repo, produzir um PR com correção mínima e testes verdes.
- **Entrada:** descrição da tarefa + caminho do repo. **Saída:** diff + evidência de testes, ou declaração de bloqueio.
- **Métrica:** % de tarefas com testes verdes sem edição humana (meta inicial: 50% em tarefas simples).
- **Riscos:** (1) editar fora do escopo → confinamento e diff mínimo; (2) loop infinito/custo → limite de iterações e orçamento; (3) "parece certo" sem prova → aceite só com teste executado.

Repare: a métrica é **executável**. Dá para medir sem opinião. É isso que separa sistema de demonstração.

## 6. Exemplo com lacunas (complete)

Complete as lacunas mentalmente ou no papel antes do laboratório:

> Meu agente ajuda **[pessoa]** a **[tarefa]** em **[contexto]**. Ele recebe **[entrada]** e entrega **[saída]**. Sei que funciona quando **[métrica verificável]**. Os três maiores riscos são **[r1]**, **[r2]** e **[r3]**, mitigados por **[mitigação de cada um]**.

Se alguma lacuna só aceitar resposta vaga ("usuários", "ajudar a programar", "respostas boas"), o enquadramento ainda não está pronto.

## 7. Cenário de decisão

Um colega propõe: "Vamos começar ligando o modelo mais forte e depois vemos o resto."

Escolha e justifique em 3 linhas no diário:

- **A)** Aceitar: modelo forte resolve a maior parte.
- **B)** Recusar: primeiro problema, métrica e verificação; modelo é peça trocável.
- **C)** Meio-termo: protótipo rápido com modelo, sem métrica, para "sentir".

<details>
<summary>Consequência de cada escolha</summary>

**A** — Você otimiza a caixa que menos controla; sem métrica, não sabe se melhorou. **B** — É a ordem do diagrama problema→métrica→sistema; o modelo entra como componente substituível. **C** — Protótipo sem métrica vira demonstração que impressiona e não prova nada; se fizer, timeboxe e defina o critério antes.
</details>

## 8. Laboratório (2 h)

Na pasta `lab/`:

1. Copie `FICHA.template.md` para `FICHA.md` e preencha **todos** os campos com o seu agente (pode ser o mesmo do exemplo, com suas palavras e seu contexto).
2. Rode o corretor:

```bash
python3 lab/corretor.py lab/FICHA.md
```

3. Corrija até o corretor aprovar. Ele verifica: campos presentes, métrica com número ou teste, riscos com mitigação, e ausência de termos vagos sem concretização.
4. Crie o repositório do seu projeto final (pode ser local), coloque a ficha como `README.md` e escreva `ADR-001.md`: a decisão "o agente é um sistema com verificação executável; o modelo é componente trocável", com contexto, decisão e consequências.
5. Faça o primeiro commit: `docs: enquadramento do agente (capítulo 1)`.

### Dicas em camadas (só abra se travar)

<details><summary>Dica 1 — métrica</summary>
Métrica boa responde "como um script saberia que deu certo?". Teste verde, tempo, custo, taxa — número ou booleano executável.
</details>

<details><summary>Dica 2 — risco</summary>
Risco bom é específico do domínio: apagar arquivo, vazar segredo, loop caro, diff gigante. "A IA errar" não é risco, é o ponto de partida.
</details>

<details><summary>Dica 3 — pessoa</summary>
Nomeie um papel real com contexto ("dev solo mantendo 3 repos"), não "desenvolvedores".
</details>

## 9. Critério de aceite do capítulo

- [ ] `FICHA.md` aprovada pelo corretor (exit 0)
- [ ] Repositório criado com `README.md` (ficha) e `ADR-001.md`
- [ ] Primeiro commit feito
- [ ] Diário de bordo com as 2 decisões dos vídeos e a justificativa do cenário
- [ ] Nenhuma chamada a LLM no projeto ainda

## 10. Quiz de saída

1. No diagrama do capítulo, quem executa e verifica: o modelo ou o harness?
2. Por que a métrica precisa ser executável?
3. Qual a ordem correta: sistema, problema, métrica — ou problema, métrica, sistema?
4. Cite um risco específico de agente de programação e sua mitigação.

## 11. Revisão espaçada

Agende: refazer o quiz de saída em **1 dia**, **7 dias** e **30 dias**, sem consultar. Errou alguma? Releia só a seção correspondente.

---

## Gabarito

**Recuperação:** 1) Modelo propõe texto/ações; sistema é modelo + harness + ferramentas + dados + verificação, com limites e responsabilidade. 2) Porque o modelo erra com confiança; só teste executado separa "parece certo" de "está certo". 3) Sem métrica executável, não há como saber se melhorou — vira opinião e demonstração.

**Quiz de saída:** 1) O harness. 2) Para medir sem opinião e automatizar o aceite. 3) Problema → métrica → sistema. 4) Ex.: editar fora do escopo → confinamento ao workspace e diff mínimo revisado.

**Próximo capítulo:** especificação e arquitetura — harness, framework, runtime, e a `SPEC.md` do seu agente.
