"""Traz o progresso da página de treino para a planilha (Status treinar/dominada) e mostra um resumo.

Uso: python sincronizar_treino.py Guia_Ingles_Pronuncia.xlsx progresso.json
progresso.json: documentos da coleção "prog" do artifact (lista JSON ou um JSON por linha, com id e data).
Palavra que a página ainda não viu fica como está na planilha.
"""
import json
import sys

from openpyxl import load_workbook

from gerar_treino import ident

def ler(caminho):
    with open(caminho, encoding="utf-8") as f:
        texto = f.read()
    try:
        bruto = json.loads(texto)
        docs = bruto if isinstance(bruto, list) else bruto.get("docs") or bruto.get("documents") or [bruto]
    except ValueError:
        docs = [json.loads(l) for l in texto.splitlines() if l.strip().startswith("{")]
    return {d["id"].split("/")[-1]: d["data"] for d in docs if isinstance(d.get("data"), dict) and "id" in d}

def main(xlsx, progresso):
    prog = ler(progresso)
    if not prog:
        sys.exit("Nenhum progresso no arquivo: nada foi gravado.")
    wb = load_workbook(xlsx)
    mudou, achados = [], set()
    for aba, prefixo in (("Palavras", "p"), ("Falsos cognatos", "f")):
        ws = wb[aba]
        cab = {c.value: c.column for c in ws[1]}
        for r in range(2, ws.max_row + 1):
            palavra = ws.cell(r, cab["Palavra"]).value
            p = prog.get(ident(str(palavra), prefixo)) if palavra else None
            if not p:
                continue
            achados.add(ident(str(palavra), prefixo))
            novo, cel = "dominada" if p.get("dom") else "treinar", ws.cell(r, cab["Status"])
            if (cel.value or "treinar") != novo:
                mudou.append(f"{palavra} → {novo}")
                cel.value = novo
    if mudou:
        wb.save(xlsx)
    vistos = [prog[i] for i in achados]
    tent, erros = sum(p.get("n", 0) for p in vistos), sum(p.get("e", 0) for p in vistos)
    print(f"{len(vistos)} palavras treinadas, {sum(bool(p.get('dom')) for p in vistos)} dominadas, "
          f"{tent} respostas, {tent - erros} certas")
    dif = sorted((p for p in vistos if p.get("e")), key=lambda p: -p["e"])[:10]
    if dif:
        print("Mais difíceis:", ", ".join(f"{p['w']} ({p['e']})" for p in dif))
    print("Status mudado na planilha:", ", ".join(dict.fromkeys(mudou)) or "nenhum")
    if set(prog) - achados:
        print("Fora da planilha:", ", ".join(sorted(set(prog) - achados)))

if __name__ == "__main__":
    if len(sys.argv) < 3:
        sys.exit(__doc__)
    main(sys.argv[1], sys.argv[2])
