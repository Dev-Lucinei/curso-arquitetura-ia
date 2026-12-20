# Curso local fiel — igual ao espaço, rodando na sua máquina

Esta é a versão principal do curso: o mesmo código do espaço interativo
(15 capítulos, 8 estações por capítulo, bloco por vídeo com o conteúdo dele
abaixo, diagramas clicáveis, laboratórios corrigidos, tela de conclusão),
adaptado para rodar fora da plataforma Muse. O clone original intacto
continua em `../espaco/` como referência byte a byte.

## Como rodar

Requisitos: [Bun](https://bun.sh) (ou Node 20+) e Python 3.11+.

```bash
cd curso-local
bun install
bun run build
python3 servir.py
```

Abra **http://127.0.0.1:8766**. Para parar: `Ctrl+C`.
O progresso fica salvo no navegador (localStorage), por capítulo.

## Os 4 pontos do SDK, adaptados

| Ponto no espaço | Equivalente local |
|---|---|
| `client/src/api.ts` via `createActionClient` (POST `./actions`) | `src/api.ts` sobre `localStorage`, mesma interface `getProgress/saveProgress/resetProgress` e mesmo limite de 200 mil caracteres |
| `main.tsx` com `spaceQueryClient` + `SafeAreaTopScrim` no `App.tsx` | `src/main.tsx` com `new QueryClient()`; scrim removido do `App.tsx` (única alteração no arquivo, além disso idêntico) |
| `client/build.mjs` via `buildClient()` do SDK | `build.mjs` com `Bun.build` + Tailwind CLI → `dist/` estático |
| `server/src/actions.ts` com `defineAction`/`ctx.db` (SQLite) | Sem servidor de dados: progresso no navegador; `servir.py` (stdlib) só serve os arquivos |

`src/theme.css` perdeu apenas o `@import "tailwindcss-safe-area"`.
Fontes Archivo/JetBrains Mono continuam via Google Fonts (precisa de
internet para a fonte exata; sem ela, cai para fontes do sistema).
