# Espaço clonado — Curso Interativo de Arquitetura de IA

Cópia fiel, arquivo a arquivo, do código-fonte que roda no espaço Muse
`curso-interativo-de-arquitetura-de-ia` (clonado em 2026-12-19). Nada foi
reconstruído, resumido ou reescrito: cada arquivo é byte a byte idêntico ao
original — confira em [`MANIFESTO.md`](./MANIFESTO.md), que traz tamanho e
SHA-256 de cada arquivo clonado.

## O que tem aqui

```
espaco/
├── client/
│   ├── index.html            # entrada HTML (carrega ./src/main.tsx)
│   ├── build.mjs             # bundle do cliente (via SDK do Muse)
│   ├── tsconfig.json
│   └── src/
│       ├── App.tsx           # o curso inteiro: 15 capítulos, 8 estações por
│       │                     # capítulo, bloco por vídeo com o conteúdo dele
│       │                     # abaixo, diagramas clicáveis, quizzes, cenários
│       │                     # de decisão, laboratórios corrigidos no app,
│       │                     # tela de conclusão (Cap. 1 e 2 dedicados;
│       │                     # Cap. 3–15 no registro GEN_CHAPTERS)
│       ├── api.ts            # cliente RPC tipado das ações do servidor
│       ├── main.tsx          # bootstrap React + React Query
│       ├── theme.css         # tema blueprint (claro/escuro) + Tailwind v4
│       └── globals.d.ts
├── server/
│   ├── tsconfig.json
│   └── src/
│       ├── actions.ts        # 3 ações: getProgress, saveProgress, resetProgress
│       └── schema.ts         # tabela progress (Drizzle/SQLite)
├── drizzle/
│   ├── 0001_initial.sql
│   ├── 0002_progresso_do_capitulo.sql   # cria a tabela progress
│   └── meta/_journal.json
├── package.json              # dependências e scripts (typecheck/build)
├── bun.lock / bunfig.toml    # lockfile e config do Bun
├── tsconfig.base.json
├── space.json                # metadados do espaço no Muse
└── DATA-PLAN.md              # proveniência do conteúdo (vídeos por capítulo)
```

Os dados dos 15 capítulos (textos, conceitos por vídeo, quizzes, laboratórios,
URLs dos vídeos) vivem dentro de `client/src/App.tsx` — não há arquivo de
dados separado. São 105 URLs de vídeo únicas (principais + complementares).

## O que ficou de fora, de propósito

- `app.db`, `app.db-wal`, `app.db-shm` — o banco com o **progresso pessoal**
  da aluna. O clone começa do zero, como na primeira visita.
- Segredos: não há nenhum no código (verificado por busca); o app não usa
  chaves de API.
- Artefatos de build e da plataforma: `node_modules/`, `dist/`, auditorias,
  `.harness/`, ícone do espaço e `*.tsbuildinfo` — tudo regenerável.

## Como roda hoje (dentro do Muse)

A plataforma Muse compila o cliente (`client/build.mjs`), executa
`server/src/actions.ts` como backend e fornece o SQLite (`ctx.db`) onde a
tabela `progress` guarda o estado do curso. Scripts em `package.json`:
`bun run typecheck`, `bun run build`.

## Como rodar fora do Muse — o que precisa ser adaptado

O único acoplamento é o pacote **`@hatch/space-sdk`**, que não é público
(no `package.json` ele aponta para um caminho local da plataforma:
`file:/opt/hatch/...`). São quatro pontos de contato, todos pequenos:

1. **`client/src/api.ts`** — `createActionClient` faz POST de
   `{ action, args }` para `./actions`. Substitua por um `fetch` próprio
   para o seu servidor, mantendo a mesma interface
   (`api.getProgress({})`, `api.saveProgress({ stateJson })`,
   `api.resetProgress({})`).
2. **`client/src/main.tsx` e `App.tsx`** — troque `spaceQueryClient` por
   `new QueryClient()` de `@tanstack/react-query` e remova/substitua o
   `SafeAreaTopScrim` (proteção de safe-area do app Muse) por uma `div`.
3. **`client/build.mjs`** — `buildClient()` do SDK empacota React +
   Tailwind. Fora do Muse, use Vite (com `@tailwindcss/vite`) ou
   `Bun.build` com o plugin do Tailwind; a entrada continua
   `client/index.html` → `./src/main.tsx`.
4. **`server/src/actions.ts`** — `defineAction`/`ctx.db` são da plataforma.
   Reimplemente as três ações num servidor próprio (Bun.serve, Express,
   Hono…) sobre SQLite: o schema está em `server/src/schema.ts` e as
   migrações em `drizzle/`. A lógica é mínima: uma linha (`id = 1`) com o
   JSON do progresso e `updated_at`.

Dependências públicas usadas: React 19, `@tanstack/react-query`,
`drizzle-orm`, `zod`, Tailwind CSS 4 (e `recharts`, presente no
`package.json`). As fontes (Archivo e JetBrains Mono) são carregadas do
Google Fonts em `client/src/theme.css` — para rodar offline, hospede as
fontes localmente.

## Persistência do progresso

Todo o progresso (respostas, diário, ficha, SPEC, laboratórios e checklists
dos 15 capítulos) é **um único documento JSON** salvo via `saveProgress`
(limite de 200 mil caracteres) e lido via `getProgress` (`null` na primeira
visita). É um desenho de **um aluno só** (linha única `id = 1`, sem login).

Adaptações possíveis, da menor para a maior:

- **Só frontend, sem servidor:** implemente `api.ts` sobre `localStorage`
  com a mesma interface — o curso roda como página estática e o progresso
  fica no navegador.
- **Servidor próprio, um aluno:** as três ações sobre SQLite, como acima.
- **Vários alunos:** adicione autenticação e uma coluna `user_id` na tabela
  `progress` (chave primária composta), filtrando cada ação pelo usuário
  logado. O formato do JSON não muda.
