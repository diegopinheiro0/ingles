"""Muda células de uma palavra que já está na planilha (status, pronúncia, IPA, fonte...).

Uso:
  python editar.py Guia_Ingles_Pronuncia.xlsx "work" Status=dominada
  python editar.py Guia_Ingles_Pronuncia.xlsx "data" "Pronúncia=DÊI-ɾâ" "IPA (EUA)=ˈdeɪ.ɾə" --grupo TAP
  python editar.py Guia_Ingles_Pronuncia.xlsx "actually" Status=dominada --aba "Falsos cognatos"

Mostra antes → depois de cada célula. Sem --grupo, vale para todas as linhas da palavra (a mesma palavra
pode estar em mais de um grupo). Palavra, coluna ou status inexistente: nada é gravado.
"""
import argparse
import sys

from openpyxl import load_workbook

STATUS = {"treinar", "dominada"}

def main():
    ap = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    ap.add_argument("xlsx")
    ap.add_argument("palavra")
    ap.add_argument("mudancas", nargs="+", metavar="Coluna=valor")
    ap.add_argument("--aba", default="Palavras", choices=["Palavras", "Falsos cognatos"])
    ap.add_argument("--grupo")
    a = ap.parse_args()

    wb = load_workbook(a.xlsx)
    ws = wb[a.aba]
    cab = {c.value: c.column for c in ws[1]}
    if a.grupo and "Grupo" not in cab:
        sys.exit(f"A aba {a.aba} não tem grupos: tire o --grupo.")
    mudancas = {}
    for m in a.mudancas:
        col, sep, valor = m.partition("=")
        if not sep or col not in cab:
            sys.exit(f"Mudança inválida '{m}'. Usar Coluna=valor com uma destas colunas: {', '.join(cab)}")
        if col == "Status" and valor not in STATUS:
            sys.exit(f"Status '{valor}' inválido: usar treinar ou dominada")
        mudancas[col] = valor

    def igual(x, y):
        return str(x or "").strip().lower() == y.strip().lower()

    linhas = [r for r in range(2, ws.max_row + 1) if igual(ws.cell(r, cab["Palavra"]).value, a.palavra)
              and (not a.grupo or igual(ws.cell(r, cab["Grupo"]).value, a.grupo))]
    if not linhas:
        sys.exit(f"'{a.palavra}' não encontrada na aba {a.aba}" + (f", grupo {a.grupo}" if a.grupo else "") + ": nada gravado.")
    for r in linhas:
        for col, valor in mudancas.items():
            cel = ws.cell(r, cab[col])
            print(f"{a.aba} linha {r} · {a.palavra} · {col}: {cel.value} → {valor}")
            cel.value = valor or None
    wb.save(a.xlsx)

if __name__ == "__main__":
    main()
