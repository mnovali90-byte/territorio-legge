"""
Il territorio legge — unione dei punti vendita di libri da Overture e OpenStreetMap.

Legge i file prodotti da librerie_mappe_aperte.py e scrive:
  data/librerie/punti_vendita.csv   un punto per riga, con tipo, fonte, affidabilità e stato: niente viene scartato
  data/librerie/per_comune.csv      conteggi per comune e per gruppo di negozio
I filtri (cosa conta come "libreria") si applicano dopo, sulla mappa.
"""

import csv
import math
import re
from collections import Counter, defaultdict

D = "data/librerie"
from regole import (GRUPPI, LIBRERIE, STATI_ESCLUSI, RAGGIO_STESSO_NOME_M as RAGGIO_M, RAGGIO_NOME_SIMILE_M,
                    LUNGHEZZA_MINIMA_SIMILE, primario, classifica_nome, libreria_certa)


def gruppo(r):
    """Gruppo dalle regole sul nome (scripts/regole.py, regole N1-N4)."""
    return classifica_nome(r.get("nome"), primario(r["tassonomia"]), r["motivo"])[0]


def regola(r):
    return classifica_nome(r.get("nome"), primario(r["tassonomia"]), r["motivo"])[1]


def cartoleria(nome):
    n = (nome or "").lower()
    return "sì" if ("cartol" in n) else "no"


def cella(lat, lon):
    return (round(lat * 100), round(lon * 100))


ov = [r for r in csv.DictReader(open(f"{D}/overture_candidati.csv", encoding="utf-8")) if r["pro_com"]]
osm = [r for r in csv.DictReader(open(f"{D}/osm_librerie.csv", encoding="utf-8")) if r["pro_com"]]

griglia = defaultdict(list)
for i, r in enumerate(ov):
    griglia[cella(float(r["lat"]), float(r["lon"]))].append(i)


def vicino(lat, lon):
    k = cella(lat, lon)
    best, best_d = None, RAGGIO_M
    for a in (-1, 0, 1):
        for b in (-1, 0, 1):
            for i in griglia[(k[0] + a, k[1] + b)]:
                r = ov[i]
                if gruppo(r) not in ("libreria", "libreria dell'usato", "libreria universitaria", "fumetteria",
                                     "libri, musica e video (generico)", "altro, con 'libreria' nel nome",
                                     "cartolibreria o cartoleria", "edicola", "giocattoli e giochi"):
                    continue
                dy = (float(r["lat"]) - lat) * 111_000
                dx = (float(r["lon"]) - lon) * 111_000 * math.cos(math.radians(lat))
                d = math.hypot(dx, dy)
                if d < best_d:
                    best, best_d = i, d
    return best


in_osm = set()
solo_osm = []
for r in osm:
    i = vicino(float(r["lat"]), float(r["lon"]))
    if i is None:
        solo_osm.append(r)
    else:
        in_osm.add(i)

CAMPI = ["id", "nome", "gruppo", "regola", "tipo_originale", "cartoleria_nel_nome", "fonte", "anche_in_osm",
         "affidabilita", "stato", "pro_com", "comune", "regione", "lon", "lat", "licenza"]
righe = []
for i, r in enumerate(ov):
    righe.append({
        "id": f"overture:{r['id']}", "nome": r["nome"], "gruppo": gruppo(r), "regola": regola(r),
        "tipo_originale": primario(r["tassonomia"]) or r["categoria"],
        "cartoleria_nel_nome": cartoleria(r["nome"]), "fonte": "Overture",
        "anche_in_osm": "sì" if i in in_osm else "no",
        "affidabilita": r["affidabilita"], "stato": r["stato"] or "non indicato",
        "pro_com": r["pro_com"], "comune": r["comune"], "regione": r["regione"],
        "lon": r["lon"], "lat": r["lat"], "licenza": r["licenze"],
    })
for r in solo_osm:
    righe.append({
        "id": f"osm:{r['id']}", "nome": r["nome"],
        "gruppo": "libreria dell'usato" if r.get("usato") in ("only", "yes") else gruppo({"tassonomia": "'primary': bookstore,", "motivo": "categoria", "nome": r["nome"]}),
        "regola": "osm" if r.get("usato") in ("only", "yes") else regola({"tassonomia": "'primary': bookstore,", "motivo": "categoria", "nome": r["nome"]}),
        "tipo_originale": "shop=books", "cartoleria_nel_nome": cartoleria(r["nome"]),
        "fonte": "OpenStreetMap", "anche_in_osm": "sì", "affidabilita": "",
        "stato": "non indicato", "pro_com": r["pro_com"], "comune": r["comune"],
        "regione": r["regione"], "lon": r["lon"], "lat": r["lat"], "licenza": "ODbL-1.0",
    })

# Librerie «certe» (regola N5 in scripts/regole.py): il nome dice che si vendono libri oppure il punto è su
# OpenStreetMap. Gli altri vanno in «possibile libreria» e non contano: meglio perdere qualche libreria vera
# che contare negozi che librerie non sono.
for r in righe:
    nuovo, n5 = libreria_certa(r["gruppo"], r["nome"], r.get("anche_in_osm") == "sì")
    if n5:
        r["gruppo"], r["regola"] = nuovo, n5

# Correzioni verificate a mano (registro pubblico data/librerie/correzioni.csv): ogni riga dice quale punto
# cambia gruppo, con quale prova e in che data. Vincono sulle regole automatiche.
CORRETTE = {c["id"]: c for c in csv.DictReader(open(f"{D}/correzioni.csv", encoding="utf-8"))}
for r in righe:
    if r["id"] in CORRETTE:
        r["gruppo"], r["regola"] = CORRETTE[r["id"]]["gruppo_corretto"], "registro correzioni"
print("Correzioni a mano applicate:", sum(1 for r in righe if r["id"] in CORRETTE), "su", len(CORRETTE))

# Doppioni: stesso nome (senza maiuscole e punteggiatura) a meno di RAGGIO_M metri. Si tiene il primo,
# gli altri restano nel file con stato «doppione» e non vengono contati.
def chiave(nome):
    return re.sub(r"[^a-z0-9]", "", (nome or "").lower())

visti = defaultdict(list)
doppioni = 0
for r in sorted(righe, key=lambda x: -float(x["affidabilita"] or 0)):
    if r["gruppo"] not in LIBRERIE or not r["nome"]:
        continue
    lat, lon = float(r["lat"]), float(r["lon"])
    k = chiave(r["nome"])
    dist = lambda a, b: math.hypot((lat - a) * 111_000, (lon - b) * 111_000 * math.cos(math.radians(lat)))
    stesso = any(dist(a, b) < RAGGIO_M for a, b, _ in visti[k])
    # nome quasi uguale (uno inizia con l'altro, es. «Mondadori Point» e «Mondadori Point Ostuni»)
    # nello stesso comune e a meno di 300 metri: è lo stesso negozio segnato due volte
    simile = not stesso and len(k) >= LUNGHEZZA_MINIMA_SIMILE and any(
        (k.startswith(k2) or k2.startswith(k)) and c2 == r["pro_com"] and dist(a, b) < RAGGIO_NOME_SIMILE_M
        for k2, lista in visti.items() if len(k2) >= LUNGHEZZA_MINIMA_SIMILE for a, b, c2 in lista)
    if stesso or simile:
        r["stato"] = "doppione"
        doppioni += 1
    else:
        visti[k].append((lat, lon, r["pro_com"]))
print("Doppioni segnati:", doppioni)

righe.sort(key=lambda x: (x["regione"], x["comune"], x["gruppo"], x["nome"] or ""))
with open(f"{D}/punti_vendita.csv", "w", newline="", encoding="utf-8") as f:
    w = csv.DictWriter(f, fieldnames=CAMPI)
    w.writeheader()
    w.writerows(righe)

# conteggi per comune: solo punti non chiusi, per gruppo
gruppi = sorted({r["gruppo"] for r in righe})
conti = defaultdict(Counter)
info = {}
for r in righe:
    if r["stato"] in STATI_ESCLUSI:
        continue
    conti[r["pro_com"]][r["gruppo"]] += 1
    info[r["pro_com"]] = (r["comune"], r["regione"])
with open(f"{D}/per_comune.csv", "w", newline="", encoding="utf-8") as f:
    w = csv.writer(f)
    w.writerow(["pro_com", "comune", "regione"] + gruppi)
    for pc in sorted(conti):
        w.writerow([pc, *info[pc]] + [conti[pc][g] for g in gruppi])

print(f"Punti totali: {len(righe)}  (Overture {len(ov)}, solo OSM {len(solo_osm)})")
print("Per gruppo:", Counter(r["gruppo"] for r in righe).most_common())
print("Stato:", Counter(r["stato"] for r in righe).most_common())
print("Comuni con almeno un punto:", len(conti))
