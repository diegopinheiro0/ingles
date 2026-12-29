"""Acrescenta linhas aprovadas à planilha do guia, sem mexer no que já existe.

Uso: python adicionar.py Guia_Ingles_Pronuncia.xlsx novos.json [saida.xlsx]

novos.json — cada chave é o nome de uma aba; cada item usa os nomes das colunas do cabeçalho:
{
  "Grupos":   [{"Chave": "EA", "Seção": "Vogais com grafia traiçoeira", "Nome": "EA", "Som": "...", ...}],
  "Palavras": [{"Grupo": "EA", "Subgrupo": "", "Palavra": "bread", "Pronúncia": "BRÉD",
                "IPA (EUA)": "brɛd", "Fonte": "Vídeo X (out/2026)", "Status": "treinar"}],
  "Falsos cognatos": [...], "Pares mínimos": [...], "Contrastes": [...], "Teste": [...]
}
Coluna ausente no item fica vazia; Status vazio vira "treinar".
Item já cadastrado (mesma palavra no mesmo grupo, mesmo falso cognato, mesma chave de grupo) ou grupo
inexistente: nada é gravado. Palavra que já existe em OUTRO grupo entra, com aviso.
"""
import json
import sys
from copy import copy

from openpyxl import load_workbook

CHAVE = {"Palavras": ("Grupo", "Palavra"), "Falsos cognatos": ("Palavra",), "Grupos": ("Chave",), "Contrastes": ("Contraste",)}

def norm(v):
    return str(v or "").strip().lower()

def existentes(ws):
    cab = [c.value for c in ws[1]]
    return [dict(zip(cab, r)) for r in ws.iter_rows(min_row=2, values_only=True) if any(v not in (None, "") for v in r)]

def checar(wb, novos):
    """Problemas que impedem a gravação; avisos vão direto para a tela."""
    problemas = []
    for aba, campos in CHAVE.items():
        if aba not in novos or aba not in wb.sheetnames:
            continue
        vistos = {tuple(norm(l.get(c)) for c in campos) for l in existentes(wb[aba])}
        for it in novos[aba]:
            k = tuple(norm(it.get(c)) for c in campos)
            if not all(k):
                problemas.append(f"{aba}: item sem {' ou '.join(campos)}: {it}")
            elif k in vistos:
                problemas.append(f"{aba}: '{' / '.join(k)}' já existe ou está repetido no JSON")
            vistos.add(k)
    if novos.get("Palavras"):
        atuais = existentes(wb["Palavras"])
        grupos = {norm(l["Chave"]) for l in existentes(wb["Grupos"])} | {norm(g.get("Chave")) for g in novos.get("Grupos", [])}
        for it in novos["Palavras"]:
            if norm(it.get("Grupo")) and norm(it.get("Grupo")) not in grupos:
                problemas.append(f"Palavras: grupo '{it.get('Grupo')}' não existe (palavra '{it.get('Palavra')}')")
            for l in atuais:
                if norm(l["Palavra"]) == norm(it.get("Palavra")) and norm(l["Grupo"]) != norm(it.get("Grupo")):
                    print(f"AVISO: '{it['Palavra']}' já está no grupo {l['Grupo']} como {l['Pronúncia']}")
    return problemas

def main(xlsx, novos_json, out):
    wb = load_workbook(xlsx)
    with open(novos_json, encoding="utf-8") as f:
        novos = json.load(f)
    problemas = checar(wb, novos)
    if problemas:
        sys.exit("Nada foi gravado:\n  " + "\n  ".join(problemas))
    for aba, itens in novos.items():
        if aba not in wb.sheetnames:
            sys.exit(f"Aba inexistente: {aba}")
        ws = wb[aba]
        cab = [c.value for c in ws[1]]
        desconhecidas = {k for it in itens for k in it} - set(cab)
        if desconhecidas:
            sys.exit(f"{aba}: colunas desconhecidas {sorted(desconhecidas)}. Cabeçalho: {cab}")
        ultima = ws.max_row
        while ultima > 1 and all(c.value in (None, "") for c in ws[ultima]):
            ultima -= 1
        modelo = ws[ultima] if ultima > 1 else None
        for i, it in enumerate(itens, start=1):
            if "Status" in cab and not it.get("Status"):
                it = {**it, "Status": "treinar"}
            for j, col in enumerate(cab, start=1):
                cel = ws.cell(row=ultima + i, column=j, value=it.get(col, "") or None)
                if modelo is not None:
                    cel.alignment = copy(modelo[j - 1].alignment)
                    cel.font = copy(modelo[j - 1].font)
        print(f"{aba}: +{len(itens)} linha(s)")
    wb.save(out)
    print(f"Salvo: {out}")

if __name__ == "__main__":
    if len(sys.argv) < 3:
        sys.exit(__doc__)
    main(sys.argv[1], sys.argv[2], sys.argv[3] if len(sys.argv) > 3 else sys.argv[1])
