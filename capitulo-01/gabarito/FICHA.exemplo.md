# Ficha do agente

## Problema
Correções pequenas em repositórios Python consomem horas de contexto de um dev sênior toda semana.

## Pessoa
Tech lead de time pequeno que revisa PRs e mantém três repositórios.

## Tarefa
Dado um issue e um repositório, produzir correção mínima com testes verdes, ou declarar bloqueio.

## Entrada
Descrição da tarefa em linguagem natural e caminho do repositório alvo.

## Saída
Diff mínimo com evidência de testes executados, ou declaração de bloqueio com motivo.

## Métrica
50% das tarefas simples com testes verdes sem edição humana, medido pela suíte do repo.

## Riscos e mitigações
- Risco 1: editar fora do escopo. Mitigação: confinamento ao workspace e diff mínimo revisado.
- Risco 2: loop infinito e custo alto. Mitigação: limite de iterações e orçamento por tarefa.
- Risco 3: entregar sem prova. Mitigação: aceite só com teste executado e evidência anexada.
