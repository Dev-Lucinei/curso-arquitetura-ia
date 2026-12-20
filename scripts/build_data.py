#!/usr/bin/env python3
"""Gera app/data/chapters.json a partir de CURSO.md (fonte única da trilha).

Uso: python3 scripts/build_data.py
Os vídeos, objetivos, conceitos, peças, exercícios e critérios vêm do
CURSO.md; diagramas, quizzes, cenários e laboratórios seguem o molde de
METODOLOGIA.md (8 estações, vídeo com o conteúdo dele logo abaixo).
"""
import json
import re
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
CURSO = ROOT / "CURSO.md"
OUT = ROOT / "app" / "data" / "chapters.json"

# Diagrama de fluxo (nós clicáveis) e laboratório por módulo.
DIAGRAMS = {
    0: ["Usuário", "Harness", "Modelo", "Ferramentas", "Verificação", "Entrega"],
    1: ["Especificação", "Harness", "Framework", "Runtime", "Modelo"],
    2: ["Perceber", "Decidir", "Agir", "Observar", "Verificar", "Encerrar tipado"],
    3: ["Agente", "Schema da ferramenta", "Guardrail", "Ferramenta/MCP", "Observação"],
    4: ["Histórico", "Compactação", "Seleção", "Janela de contexto", "Cache", "Modelo"],
    5: ["Sessão", "Memória de thread", "Postgres", "Memória cross-thread", "Recall/Delete"],
    6: ["Pergunta", "BM25", "Vetor pgvector", "Fusão RRF", "Reranker", "Resposta citada"],
    7: ["Orquestrador", "Explorador", "Implementador", "Revisor", "Verificador", "Síntese"],
    8: ["Ação proposta", "Classe A/B/C", "Aprovação humana", "Execução", "Log de decisão"],
    9: ["Golden dataset", "Execução", "Graders", "Judge calibrado", "Relatório", "Gate"],
    10: ["Sessão", "Trace", "Spans", "Custo/Latência", "Redação", "Trace vira eval"],
    11: ["Tarefa", "Roteador", "Modelo barato", "Modelo forte", "Fallback", "Medição"],
    12: ["Usuário", "UI streaming", "Card de aprovação", "API", "Agente", "Estado salvo"],
    13: ["Evento/Agenda", "Fila", "Worker", "Sandbox", "Pull request", "Revisão humana"],
    14: ["Benchmark", "Rodada 1", "Rodada 2", "Traces/Evals", "Melhoria", "Defesa"],
}
LAB_FIELDS = ["desenho", "evidencia", "limites", "riscos"]
LAB_LABELS = {
    "desenho": "Desenho da peça construída (como você implementou)",
    "evidencia": "Evidência executável (teste, número, métrica ou comando)",
    "limites": "Limites e casos de bloqueio (o que não faz / quando para)",
    "riscos": "Riscos e mitigações (pelo menos 2, específicos)",
}


def parse_modules(text):
    mods = []
    for m in re.finditer(r"^### Módulo (\d+) — (.+)$", text, re.M):
        start = m.end()
        nxt = re.search(r"^### Módulo \d+ — |^## ", text[start:], re.M)
        body = text[start:start + nxt.start()] if nxt else text[start:]
        def field(name):
            f = re.search(rf"\*\*{name}:\*\* (.+)", body)
            return f.group(1).strip() if f else ""
        videos = [
            {"title": t, "url": u, "minutes": int(mins)}
            for t, u, mins in re.findall(r"- \[(.+?)\]\((https://www\.youtube\.com/watch\?v=[\w-]+)\) \((\d+) min\)", body)
        ]
        mods.append({
            "module": int(m.group(1)), "title": m.group(2).strip(),
            "prereq": field("Pré-requisitos"), "objective": field("Objetivo"),
            "concepts": [c.strip() for c in field("Conceitos").split(";") if c.strip()],
            "videos": videos, "piece": field("Peça do agente construída"),
            "exercise": re.sub(r"^\(laboratório, ~[\d,]+ h\): ", "", field("Exercício")),
            "acceptance": field("Critério de aceite verificável"),
        })
    return mods


def enrich(mod, prev):
    n = mod["module"] + 1
    concepts = mod["concepts"] or [mod["title"]]
    videos = []
    for i, v in enumerate(mod["videos"]):
        # Conceitos do capítulo associados a este bloco (rodízio determinístico).
        mine = [concepts[j] for j in range(len(concepts)) if j % max(1, len(mod["videos"])) == i] or [concepts[i % len(concepts)]]
        videos.append({**v,
            "summary": f"Neste vídeo: {'; '.join(mine)}. Relacione com o objetivo do capítulo — {mod['objective']}",
            "concepts": [{"name": c, "explain": f"Conceito do capítulo trabalhado neste vídeo. Ao assistir, anote como ele aparece na peça construída: {mod['piece']}"} for c in mine],
            "insights": [f"Aplique ao seu agente: {mod['piece']}", f"Critério que prova que funcionou: {mod['acceptance']}"],
            "checklist": [f"Consigo explicar: {c}" for c in mine] + ["Anotei uma decisão no diário de bordo"],
            "quiz": {"q": f"Qual conceito este vídeo ajuda a dominar para o capítulo {n}?",
                     "options": [mine[0], "Treinar um modelo do zero", "Ignorar verificação e métricas"],
                     "answer": 0, "why": f"O capítulo constrói: {mod['piece']}"}})
    nodes = DIAGRAMS.get(mod["module"], concepts[:6])
    return {
        "id": n, "module": mod["module"], "title": mod["title"],
        "prereq": mod["prereq"], "objective": mod["objective"], "concepts": concepts,
        "piece": mod["piece"], "exercise": mod["exercise"], "acceptance": mod["acceptance"],
        "stations": ["Recuperação", "Objetivo e diagrama", "Vídeos", "Exemplo resolvido",
                     "Lacunas", "Cenário de decisão", "Laboratório", "Aceite e quiz de saída"],
        "recovery": ({"q": f"Do capítulo anterior ({prev['title']}): qual era a peça construída?",
                      "options": [prev["piece"], "Um modelo treinado do zero", "Nenhuma, era só teoria"],
                      "answer": 0, "why": "Cada capítulo constrói uma peça do mesmo agente."}
                     if prev else
                     {"q": "Um agente útil é principalmente…",
                      "options": ["O sistema ao redor do modelo, com verificação", "Só o modelo mais forte", "Um prompt gigante"],
                      "answer": 0, "why": "O modelo propõe; o harness executa, limita e verifica."}),
        "diagram": [{"label": x, "explain": f"{x}: etapa do fluxo deste capítulo. Objetivo: {mod['objective']}"} for x in nodes],
        "videos": videos,
        "example": f"Exemplo resolvido — peça do capítulo: {mod['piece']} Exercício guiado: {mod['exercise']}",
        "gaps": {"prompt": f"Complete: neste capítulo eu construo ____ para atingir ____, e provo com ____.",
                 "answers": [mod["piece"], mod["objective"], mod["acceptance"]]},
        "scenario": {"q": f"Você precisa entregar a peça deste capítulo ({mod['piece']}) com prazo curto. O que faz?",
                     "options": [
                         {"label": "Entrego sem critério de aceite, parece funcionar",
                          "consequence": "Sem aceite executável, você não sabe se funciona — demonstração, não sistema."},
                         {"label": "Defino o aceite, construo o mínimo e provo com evidência",
                          "consequence": f"Correto: o aceite deste capítulo é — {mod['acceptance']}"},
                         {"label": "Troco para um framework novo e recomeço",
                          "consequence": "Framework não substitui especificação nem verificação; você perde o progresso."}],
                     "answer": 1},
        "lab": {"title": f"Laboratório do Capítulo {n}", "task": mod["exercise"],
                "acceptance": mod["acceptance"],
                "fields": [{"id": f, "label": LAB_LABELS[f]} for f in LAB_FIELDS],
                "rules": {"min_chars": 40, "evidence_needs_number_or_test": True, "min_risks": 2}},
        "exit_quiz": [
            {"q": f"Qual é o objetivo do Capítulo {n}?", "options": [mod["objective"], "Decorar comandos", "Evitar testes"], "answer": 0, "why": mod["objective"]},
            {"q": "Como você prova que a peça do capítulo funciona?", "options": [mod["acceptance"], "Parece boa na demo", "O modelo disse que sim"], "answer": 0, "why": "Aceite executável, sempre."}],
        "checklist": [mod["acceptance"], "Commit da peça do capítulo", "Diário de bordo atualizado",
                      "Revisão espaçada agendada (1d/7d/30d)"],
    }


def main():
    mods = parse_modules(CURSO.read_text(encoding="utf-8"))
    assert len(mods) == 15, f"esperados 15 módulos, achei {len(mods)}"
    chapters = [enrich(m, mods[i - 1] if i else None) for i, m in enumerate(mods)]
    data = {"course": "Curso de Arquitetura de IA Agêntica", "chapters": chapters}
    OUT.parent.mkdir(parents=True, exist_ok=True)
    OUT.write_text(json.dumps(data, ensure_ascii=False, indent=1), encoding="utf-8")
    print(f"{OUT}: {len(chapters)} capítulos, {sum(len(c['videos']) for c in chapters)} vídeos")


if __name__ == "__main__":
    main()
