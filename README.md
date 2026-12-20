# Curso de Arquitetura de IA Agêntica

Curso completo e **interativo** de arquitetura de IA: 15 capítulos que constroem,
peça a peça, um agente de programação funcional. Cada conceito é linkado ao vídeo
de referência (canal Ronnald Hawk | Engenharia de IA + curadoria complementar
PT-BR e EN dublada/legendada) e cada capítulo segue o molde de 8 estações:
recuperação, diagrama de fluxo clicável, vídeos com o conteúdo de cada um logo
abaixo dele, exemplo resolvido, lacunas, cenário de decisão, laboratório
corrigido e aceite com quiz de saída. Progresso salvo por capítulo.

## Como rodar local (versão fiel, igual ao espaço)

Requisitos: Bun (ou Node 20+) e Python 3.11+.

```bash
cd curso-local
bun install
bun run build
python3 servir.py                    # abra http://127.0.0.1:8766
```

Progresso salvo no navegador (localStorage), sem servidor de dados.
Detalhes e os 4 pontos de adaptação do SDK: `curso-local/README.md`.

## Versão simplificada (legado, só Python)

```bash
python3 scripts/build_data.py
python3 app/server.py                # http://127.0.0.1:8766
python3 -m unittest discover -s tests -v
```

## Arquitetura

Fonte única de conteúdo (`CURSO.md`) → gerador (`scripts/build_data.py`) →
dados estruturados (`app/data/chapters.json`) → app interativo (`app/`,
HTML/CSS/JS puro servido por servidor stdlib) + corretores executáveis
(`labs/`, mesmas regras do app) + testes (`tests/`). Diagramas, fluxo de
dados, modelo de progresso e como adicionar capítulo: `docs/ARQUITETURA.md`.

## Estrutura

- `curso-local/` — **versão principal**: clone do espaço adaptado para rodar local, fiel ao original
- `app/` — versão simplificada legada (stdlib, conteúdo gerado do CURSO.md)
- `scripts/build_data.py` — gera os dados do curso a partir do `CURSO.md`
- `labs/` — corretores dos laboratórios por capítulo
- `docs/ARQUITETURA.md` — arquitetura do sistema com diagramas Mermaid
- `tests/` — testes automatizados (dados, corretores, rotas)
- `CURSO.md` — trilha completa: módulos, vídeos, peças, critérios, curadorias
- `METODOLOGIA.md` — metodologia didática e padrão da etapa de vídeo
- `capitulo-01/` — Capítulo 1 em texto, com laboratório e corretor
- `curadoria-*.md`, `catalogo.json`, `classificacao.md` — análise e curadoria
- `espaco/` — clone fiel do espaço interativo (fonte completo; ver `espaco/README.md`)
- `INVENTARIO.md` — inventário de publicação: arquivos, endpoints, schema, o que ficou fora e busca de segredos

Sem variáveis de ambiente obrigatórias; `.env.example` documenta o único nome opcional.
