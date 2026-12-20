# Laboratórios

Cada capítulo tem um laboratório corrigido no app e, aqui, o corretor
executável com as mesmas regras — para rodar no terminal e em CI.

```bash
python3 labs/corretores.py --listar
python3 labs/corretores.py --capitulo 3 --arquivo minha-entrega.md
python3 capitulo-01/lab/corretor.py capitulo-01/gabarito/FICHA.exemplo.md
```

## Formato da entrega (capítulos 2–15)

```markdown
# Entrega do laboratório

## Desenho
Como a peça do capítulo foi implementada (mín. 40 caracteres úteis).

## Evidência
Teste, número ou métrica executável (ex.: 5/5 cenários verdes, recall@5 0.84).

## Limites
O que a peça não faz e quando ela para/declara bloqueio.

## Riscos
- Risco 1: ... Mitigação: ...
- Risco 2: ... Mitigação: ...
```

Padrões por capítulo (aceite completo em `app/data/chapters.json` e no app):
loop com mock e `blocked` honesto (3), contrato de ferramenta com escape
bloqueado (4), orçamento de contexto medido (5), memória com recall/delete
(6), RAG híbrido com recall@5 (7), delegação com verificador (8), aprovação
de uso único sem efeito em sonda (9), evals com golden set e judge calibrado
(10), diagnóstico só pelo trace (11), A/B de roteamento (12), tarefa completa
pela UI (13), deploy de um comando com tenants isolados (14) e benchmark
final em 2 rodadas verdes (15).
