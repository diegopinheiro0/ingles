"""Gera a página de treino (cartões, ouvido, falsos cognatos, progresso) a partir da planilha.

Uso: python gerar_treino.py Guia_Ingles_Pronuncia.xlsx [treino.html]
Depois, publicar o HTML por cima do artifact do treino (link no CLAUDE.md do repositório ingles).
O progresso fica no banco do artifact, não no HTML: publicar de novo não apaga nada.
"""
import json
import os
import re
import sys
import unicodedata

from openpyxl import load_workbook

PRIORIDADE = {"Alta": 0, "Média": 1, "Pontual": 2}
AQUI = os.path.dirname(os.path.realpath(__file__))

def linhas(ws):
    cab = [c.value for c in ws[1]]
    return [{c: ("" if v is None else str(v).strip()) for c, v in zip(cab, r)}
            for r in ws.iter_rows(min_row=2, values_only=True) if any(v not in (None, "") for v in r)]

def ident(palavra, prefixo="p"):
    """Id estável do progresso: mudar esta regra faz o progresso salvo se perder."""
    s = unicodedata.normalize("NFKD", palavra.lower()).encode("ascii", "ignore").decode()
    return prefixo + "-" + re.sub(r"[^a-z0-9]+", "-", s).strip("-")

def dados(xlsx):
    wb = load_workbook(xlsx, data_only=True)
    d = {a: linhas(wb[a]) for a in ("Grupos", "Palavras", "Falsos cognatos", "Pares mínimos", "Contrastes")}
    prio = {g["Chave"]: PRIORIDADE.get(g["Prioridade"], 2) for g in d["Grupos"]}
    palavras = {}
    for w in d["Palavras"]:
        i = ident(w["Palavra"])
        x = palavras.setdefault(i, {"id": i, "t": "p", "w": w["Palavra"], "r": w["Pronúncia"], "i": w["IPA (EUA)"],
                                    "g": [], "p": 2, "dom": True})
        x["g"].append(w["Grupo"])
        x["p"] = min(x["p"], prio.get(w["Grupo"], 2))
        x["dom"] = x["dom"] and w["Status"] == "dominada"
    falsos = []
    for f in d["Falsos cognatos"]:
        falsos.append({"id": ident(f["Palavra"], "f"), "t": "f", "w": f["Palavra"], "r": f["Pronúncia"], "i": f["IPA (EUA)"],
                       "sig": f["Significa"], "par": f["Parece"], "diz": f["Para dizer o que parece"], "f": f["Frase"],
                       "op": sorted({f["Significa"], f["Parece"]}), "p": 0, "dom": f["Status"] == "dominada"})
    dicas = {c["Contraste"]: c["Dica"] for c in d["Contrastes"]}
    pares = [{"c": r["Contraste"], "d": dicas.get(r["Contraste"], ""),
              "p": [[r[f"Palavra {k}"], r[f"Pronúncia {k}"]] for k in "ABC" if r[f"Palavra {k}"]]} for r in d["Pares mínimos"]]
    grupos = [{"k": g["Chave"], "n": g["Nome"], "s": g["Som"], "e": g["Erro comum"], "f": g["Frase de treino"]} for g in d["Grupos"]]
    return {"grupos": grupos, "palavras": list(palavras.values()), "falsos": falsos, "pares": pares}

if __name__ == "__main__":
    if len(sys.argv) < 2:
        sys.exit(__doc__)
    d = dados(sys.argv[1])
    saida = sys.argv[2] if len(sys.argv) > 2 else "treino.html"
    with open(os.path.join(AQUI, "treino_modelo.html"), encoding="utf-8") as f:
        modelo = f.read()
    texto = json.dumps(d, ensure_ascii=False, separators=(",", ":")).replace("<", "\\u003c")
    with open(saida, "w", encoding="utf-8") as f:
        f.write(modelo.replace("/*DADOS*/", texto))
    print(f"{saida}: {len(d['palavras'])} palavras, {len(d['falsos'])} falsos cognatos, {len(d['pares'])} pares mínimos")
