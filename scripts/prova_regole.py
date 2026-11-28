"""
Il territorio legge — prova delle regole.

Ricontrolla i casi di data/casi_riferimento.json con le regole di scripts/regole.py e controlla il registro
delle correzioni a mano (data/librerie/correzioni.csv). Esce con errore se qualcosa non torna.
"""

import csv
import json
import sys

sys.path.insert(0, "scripts")
from regole import classifica_nome, libreria_certa, LIBRERIE, NEGOZI_MISTI, GRUPPI  # noqa: E402

errori = []
casi = json.load(open("data/casi_riferimento.json", encoding="utf-8"))["nome"]
for c in casi:
    g, _ = classifica_nome(c["nome"], c["categoria"])
    g, _ = libreria_certa(g, c["nome"], c["su_osm"])
    if g != c["atteso"]:
        errori.append(f"caso «{c['nome']}»: atteso «{c['atteso']}», ora «{g}» ({c['caso']})")

# Registro delle correzioni: gruppo valido, prova e data sempre presenti, nessuna prova presa da mappe commerciali.
validi = set(LIBRERIE) | set(NEGOZI_MISTI) | set(GRUPPI.values()) | {
    "cartolibreria o cartoleria", "possibile libreria (non verificabile dal nome)", "altro"}
for i, r in enumerate(csv.DictReader(open("data/librerie/correzioni.csv", encoding="utf-8")), start=2):
    if r["gruppo_corretto"] not in validi:
        errori.append(f"correzioni.csv riga {i}: gruppo «{r['gruppo_corretto']}» sconosciuto")
    if not r["prova"].strip() or not r["data_verifica"].strip():
        errori.append(f"correzioni.csv riga {i}: manca la prova o la data")
    if "google" in r["prova"].lower():
        errori.append(f"correzioni.csv riga {i}: Google non è una prova pubblicabile (docs/criteri.md, regola C1)")

print(f"Prova regole: {len(casi)} casi, {len(errori)} errori")
for e in errori:
    print("  ERRORE", e)
sys.exit(1 if errori else 0)
