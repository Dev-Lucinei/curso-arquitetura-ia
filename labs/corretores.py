#!/usr/bin/env python3
"""Corretores executáveis dos laboratórios (mesmas regras do app).

Uso:
  python3 labs/corretores.py --capitulo 3 --arquivo entrega.md
  python3 labs/corretores.py --listar

A entrega é um Markdown com seções: ## Desenho, ## Evidência, ## Limites,
## Riscos (cada risco com "Mitigação:"). O Capítulo 1 tem corretor próprio
em capitulo-01/lab/corretor.py, reaproveitado aqui.
"""
import argparse
import json
import re
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
sys.path.insert(0, str(ROOT / "capitulo-01" / "lab"))
import corretor as corretor_cap1  # noqa: E402

SECOES = ["Desenho", "Evidência", "Limites", "Riscos"]
VAGOS = ["parece funcionar", "respostas boas", "usuários em geral"]


def secoes(texto):
    out = {}
    for p in re.split(r"^##\s+", texto, flags=re.M)[1:]:
        titulo, _, corpo = p.partition("\n")
        out[titulo.strip()] = re.sub(r"<!--.*?-->", "", corpo, flags=re.S).strip()
    return out


def corrigir_entrega(texto, regras=None):
    regras = regras or {"min_chars": 40, "evidence_needs_number_or_test": True, "min_risks": 2}
    s = secoes(texto)
    erros = []
    for nome in SECOES:
        corpo = next((v for k, v in s.items() if k.lower().startswith(nome.lower())), "")
        if len(corpo) < regras["min_chars"]:
            erros.append(f"Seção '{nome}' vazia ou curta (mín. {regras['min_chars']} caracteres úteis).")
    evid = next((v for k, v in s.items() if k.lower().startswith("evid")), "")
    if regras["evidence_needs_number_or_test"] and evid and not re.search(r"\d|teste|verde|%|exit|recall", evid, re.I):
        erros.append("Evidência sem número/teste: precisa ser verificável.")
    riscos = next((v for k, v in s.items() if k.lower().startswith("riscos")), "")
    if riscos.count("Mitigação") < regras["min_risks"]:
        erros.append(f"Riscos: pelo menos {regras['min_risks']}, cada um com 'Mitigação:'.")
    for vago in VAGOS:
        if vago in texto.lower():
            erros.append(f"Termo vago: '{vago}'. Concretize.")
    return erros


def regras_do_capitulo(n):
    data = json.loads((ROOT / "app/data/chapters.json").read_text(encoding="utf-8"))
    cap = next(c for c in data["chapters"] if c["id"] == n)
    return cap["lab"]["rules"], cap


def main():
    p = argparse.ArgumentParser()
    p.add_argument("--capitulo", type=int)
    p.add_argument("--arquivo")
    p.add_argument("--listar", action="store_true")
    args = p.parse_args()
    if args.listar:
        data = json.loads((ROOT / "app/data/chapters.json").read_text(encoding="utf-8"))
        for c in data["chapters"]:
            print(f"Capítulo {c['id']}: {c['lab']['title']} — aceite: {c['acceptance']}")
        return 0
    if not args.capitulo or not args.arquivo:
        p.error("informe --capitulo e --arquivo (ou --listar)")
    if args.capitulo == 1:
        erros = corretor_cap1.corrigir(args.arquivo)
    else:
        regras, _ = regras_do_capitulo(args.capitulo)
        erros = corrigir_entrega(Path(args.arquivo).read_text(encoding="utf-8"), regras)
    if erros:
        print("REPROVADO:")
        [print(f" - {e}") for e in erros]
        return 1
    print(f"APROVADO: laboratório do Capítulo {args.capitulo}.")
    return 0


if __name__ == "__main__":
    sys.exit(main())
