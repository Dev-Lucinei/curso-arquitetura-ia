#!/usr/bin/env python3
"""Corretor do Capítulo 1: verifica a ficha do agente.

Uso: python3 corretor.py FICHA.md
Exit 0 = aprovado; exit 1 = reprovado com motivos.
"""
import re
import sys
from pathlib import Path

SECOES = ["Problema", "Pessoa", "Tarefa", "Entrada", "Saída", "Métrica", "Riscos"]
VAGOS = ["usuários", "desenvolvedores", "ajudar a programar", "respostas boas", "melhorar a produtividade"]


def secoes(texto: str) -> dict[str, str]:
    partes = re.split(r"^##\s+", texto, flags=re.M)
    out = {}
    for p in partes[1:]:
        titulo, _, corpo = p.partition("\n")
        corpo = re.sub(r"<!--.*?-->", "", corpo, flags=re.S).strip()
        out[titulo.strip()] = corpo
    return out


def corrigir(caminho: str) -> list[str]:
    texto = Path(caminho).read_text(encoding="utf-8")
    s = secoes(texto)
    erros = []
    for nome in SECOES:
        corpo = next((v for k, v in s.items() if k.lower().startswith(nome.lower())), "")
        if len(corpo) < 20:
            erros.append(f"Seção '{nome}' vazia ou curta demais (mín. 20 caracteres úteis).")
    metrica = next((v for k, v in s.items() if k.lower().startswith("métrica")), "")
    if metrica and not re.search(r"\d|teste|verde|taxa|%", metrica, re.I):
        erros.append("Métrica sem número/teste: precisa ser verificável por script.")
    riscos = next((v for k, v in s.items() if k.lower().startswith("riscos")), "")
    if riscos.count("Mitigação") < 3:
        erros.append("Riscos: são necessários pelo menos 3, cada um com 'Mitigação:'.")
    for vago in VAGOS:
        if vago in texto.lower():
            erros.append(f"Termo vago encontrado: '{vago}'. Concretize quem/o quê.")
    return erros


if __name__ == "__main__":
    if len(sys.argv) != 2:
        print(__doc__)
        sys.exit(2)
    erros = corrigir(sys.argv[1])
    if erros:
        print("REPROVADO — corrija e rode de novo:")
        for e in erros:
            print(f" - {e}")
        sys.exit(1)
    print("APROVADO: ficha completa, métrica verificável, riscos mitigados.")
