# Inventário de publicação — Curso de Arquitetura de IA Agêntica

Levantado em 2026-12-19 antes da exportação, conforme o passo a passo da usuária.

## 1. Arquivos do app

### Conteúdo e documentação (raiz)
- `README.md`, `CURSO.md`, `METODOLOGIA.md`, `arquitetura-curso.md`, `classificacao.md`
- `catalogo.json` (78 vídeos do canal analisados)
- `curadoria-a.md`, `curadoria-b.md`, `curadoria-c.md`, `curadoria-en-a.md`, `curadoria-en-b.md`, `curadoria-en-c.md`
- `capitulo-01/` — capítulo em texto, template de ficha, corretor e gabarito
- `docs/ARQUITETURA.md` — arquitetura com diagramas Mermaid
- `INVENTARIO.md` (este arquivo), `.env.example`, `.gitignore`

### App executável stdlib (`app/`, `scripts/`, `labs/`, `tests/`)
- `app/server.py` — servidor local Python stdlib
- `app/index.html`, `app/styles.css`, `app/app.js` — interface interativa
- `app/data/chapters.json` — dados estruturados dos 15 capítulos (66 vídeos)
- `scripts/build_data.py` — gera `chapters.json` a partir do `CURSO.md`
- `labs/corretores.py`, `labs/README.md` — corretores dos laboratórios
- `tests/test_curso.py` — testes automatizados

### Clone fiel do espaço interativo (`espaco/`, 20 arquivos do fonte + README/MANIFESTO)
- `espaco/client/` — `index.html`, `build.mjs`, `tsconfig.json`, `src/App.tsx` (15 capítulos), `src/api.ts`, `src/main.tsx`, `src/theme.css`, `src/globals.d.ts`
- `espaco/server/` — `src/actions.ts`, `src/schema.ts`, `tsconfig.json`
- `espaco/drizzle/` — migrations `0001_initial.sql`, `0002_progresso_do_capitulo.sql`, `meta/_journal.json`
- `espaco/package.json`, `espaco/bun.lock`, `espaco/bunfig.toml`, `espaco/tsconfig.base.json`, `espaco/space.json`, `espaco/DATA-PLAN.md`, `espaco/MANIFESTO.md`, `espaco/README.md`

## 2. Ações e endpoints

### App stdlib (`app/server.py`, somente GET)
- `/` — interface do curso (arquivos estáticos de `app/`)
- `/data/chapters.json` — dados dos capítulos
- `/api/health` — `{"ok": true, "app": "curso-arquitetura-ia"}`
- `/api/chapters` — lista id/título/nº de vídeos dos 15 capítulos

### Espaço interativo (`espaco/server/src/actions.ts`, via `@hatch/space-sdk`)
- `getProgress` — retorna o progresso salvo (JSON) ou null
- `saveProgress` — salva o progresso completo (JSON, até 200.000 caracteres)
- `resetProgress` — apaga o progresso salvo

## 3. Banco de dados e schema

- App stdlib: sem banco; progresso no `localStorage` do navegador.
- Espaço: SQLite via Drizzle. Tabela única `progress` (`id` INTEGER PK, `state_json` TEXT NOT NULL, `updated_at` INTEGER timestamp_ms NOT NULL), definida em `espaco/server/src/schema.ts`.
- Migrations em `espaco/drizzle/`: `0001_initial.sql` (tabelas template `entries`/`entry_details`) e `0002_progresso_do_capitulo.sql` (remove o template e cria `progress`). Recriar do zero = aplicar as duas em ordem num SQLite vazio. Seed: nenhum necessário; a linha `id=1` nasce no primeiro `saveProgress` (upsert).

## 4. Jobs e integrações

- Jobs agendados: nenhum dentro do app.
- Integrações externas: links para vídeos do YouTube (somente links, sem API nem chave); fontes do Google Fonts no espaço (com fallback de sistema).
- Dependência de plataforma no clone: `@hatch/space-sdk` (arquivo local da plataforma, ver `espaco/README.md` para os 4 pontos de adaptação fora do Muse).

## 5. Variáveis de ambiente (só nomes)

Nenhuma variável de ambiente é lida pelo código (`process.env`/`os.environ` sem ocorrências em `app/`, `espaco/client/src`, `espaco/server/src`, `scripts/`, `labs/`). `.env.example` documenta apenas nomes opcionais de conveniência local (`CURSO_PORT`), sem segredo algum.

## 6. O que o workspace guarda fora do código (não exportado)

- Progresso pessoal da aluna no espaço: banco `app.db` da plataforma — **fora do pacote, de propósito** (dado pessoal, não código).
- Progresso do app stdlib: `localStorage` do navegador de quem usa — não é arquivo do repo.
- Transcrições brutas dos vídeos, logs de download e ambiente virtual de análise: fora do pacote (material de trabalho, não do curso).
- Cache `__pycache__/`, `node_modules/`, `.venv/`: fora, cobertos pelo `.gitignore`.

## 7. Busca de segredos

Busca executada em todos os arquivos do pacote por `api_key|secret|password|passwd|token|private_key|BEGIN PRIVATE` (exceto `.git` e `bun.lock`): **nenhum segredo encontrado**. Os únicos acertos são conteúdo do curso (título do vídeo "The Secret of Claude Code…" e a palavra "tokens" no sentido de tokens de LLM).

## Adendo 2026-12-19 — curso-local (versão fiel executável)

- `curso-local/src/App.tsx` e `theme.css` — copiados do clone `espaco/`, sem SDK
- `curso-local/src/api.ts` — progresso em localStorage, mesma interface das ações
- `curso-local/src/main.tsx` — QueryClient próprio, sem SafeAreaTopScrim
- `curso-local/build.mjs` — Bun.build + Tailwind CLI → `dist/` (ignorado no Git)
- `curso-local/servir.py` — servidor stdlib em 127.0.0.1:8766
- `curso-local/package.json`/`bun.lock` — dependências públicas (React, React Query, Tailwind)
- `espaco/` permanece intacto como referência byte a byte do espaço
