# Arquitetura do sistema do curso

O curso é um sistema, não uma pilha de arquivos: fonte única de conteúdo,
gerador de dados, app interativo sem dependências, corretores executáveis e
testes. Tudo roda com Python 3.11+ (stdlib) e navegador.

## Contexto

```mermaid
flowchart LR
    Aluno[Aluno] --> App[App interativo app/]
    App --> Dados[(app/data/chapters.json)]
    App --> LS[(localStorage: progresso)]
    App -.->|links| YT[Vídeos de referência]
    Aluno --> Labs[Corretores labs/]
    Fonte[CURSO.md + METODOLOGIA.md] --> Gerador[scripts/build_data.py]
    Gerador --> Dados
    Gerador --> Labs
```

## Componentes

```mermaid
flowchart TD
    subgraph Conteudo[Fonte de verdade]
        CURSO[CURSO.md: 15 módulos, vídeos, peças, aceite]
        MET[METODOLOGIA.md: molde de 8 estações]
        CUR[Curadorias PT-BR/EN]
    end
    subgraph Build
        GEN[scripts/build_data.py]
        JSON[app/data/chapters.json]
    end
    subgraph Runtime
        SRV[app/server.py stdlib]
        UI[app/index.html + styles.css + app.js]
    end
    subgraph Verificacao
        COR[labs/corretores.py + capitulo-01/lab/corretor.py]
        TST[tests/ unittest]
    end
    CURSO --> GEN --> JSON --> UI
    SRV --> UI
    JSON --> COR
    TST --> JSON
    TST --> COR
    TST --> SRV
```

| Componente | Responsabilidade | Não faz |
|---|---|---|
| `CURSO.md` | Trilha, vídeos linkados, peça e aceite por módulo | Lógica de UI |
| `scripts/build_data.py` | Parse da trilha + enriquecimento pedagógico → JSON | Rede, dependências |
| `app/` | 15 capítulos × 8 estações, diagrama clicável, vídeos em blocos, quizzes, cenário, laboratório corrigido, progresso | Backend/contas |
| `labs/` | Mesmas regras de correção no terminal/CI | Duplicar regras à mão (lê do JSON) |
| `tests/` | Dados íntegros, corretores, rotas do servidor | Testar vídeo externo |

## Fluxo de uma estação

```mermaid
flowchart TD
    R[Recuperação] --> D[Objetivo + diagrama clicável]
    D --> V[Vídeos: bloco por vídeo, conteúdo abaixo dele]
    V --> E[Exemplo resolvido] --> L[Lacunas] --> C[Cenário de decisão]
    C --> LAB[Laboratório corrigido no app]
    LAB -->|reprovado| LAB
    LAB -->|aprovado| A[Aceite + quiz de saída]
    A --> P[(Progresso salvo por capítulo/estação)]
```

## Modelo de dados

`chapters.json`: `{course, chapters[15]}`; cada capítulo tem `id`, `title`,
`objective`, `concepts[]`, `piece`, `exercise`, `acceptance`, `stations[8]`,
`recovery`, `diagram[]` (nós clicáveis), `videos[]` (título, URL, minutos,
resumo, conceitos, insights, checklist, quiz — o conteúdo de cada vídeo
viaja com ele), `example`, `gaps`, `scenario`, `lab` (campos + regras de
correção), `exit_quiz[]`, `checklist[]`.

Progresso (localStorage, chave `curso-arquitetura-ia-progresso-v1`):

```mermaid
erDiagram
    PROGRESSO ||--o{ ESTACAO : "done[cap:estacao]"
    PROGRESSO ||--o{ RESPOSTA : "answers[quiz/diagrama/checklist/diario]"
    PROGRESSO ||--o{ ENTREGA : "lab[capitulo] campos + resultado"
```

## Como rodar

```bash
python3 scripts/build_data.py   # regenera os dados a partir do CURSO.md
python3 app/server.py           # http://127.0.0.1:8766
python3 -m unittest discover -s tests -v
```

## Como adicionar um capítulo

1. Adicione o módulo em `CURSO.md` no mesmo formato (`### Módulo N — título`,
   objetivo, conceitos, vídeos linkados com minutos, peça, exercício, aceite).
2. Registre o diagrama do módulo em `DIAGRAMS` de `scripts/build_data.py`.
3. Rode o gerador e os testes — eles falham se faltar vídeo, estação,
   diagrama, quiz ou regra de laboratório.
4. O app e os corretores passam a enxergar o capítulo sem tocar em UI.

## Decisões

- **Sem dependências**: stdlib + HTML/CSS/JS puro; o curso roda offline
  (exceto os vídeos linkados) e em qualquer máquina com Python.
- **Fonte única**: conteúdo nasce no `CURSO.md`; JSON é artefato gerado,
  nunca editado à mão.
- **Regra de correção única**: app e terminal aplicam as mesmas regras,
  lidas do JSON.
- **Progresso local**: sem conta nem backend; exportar/importar é trabalho
  futuro consciente, não lacuna escondida.

## Versão fiel local (`curso-local/`)

Uma versão só, a fiel: `curso-local/` é o clone do espaço (`espaco/`,
intacto como referência) com os 4 pontos do `@hatch/space-sdk` trocados
por equivalentes locais — `api.ts` sobre localStorage, `main.tsx` com
QueryClient próprio e sem SafeAreaTopScrim, `build.mjs` com Bun.build +
Tailwind CLI, e as ações de progresso sem servidor. Build gera `dist/`
estático servido por `servir.py` (stdlib) em 127.0.0.1:8766. O `app/`
stdlib é legado simplificado.
