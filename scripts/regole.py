"""
Il territorio legge — le regole in un posto solo.

Qui si decide che cosa conta come libreria, come si riconoscono i doppioni e quali biblioteche contano.
Tutti gli script leggono da qui. Il perché di ogni regola, con la data e il caso che l'ha fatta nascere,
è in docs/criteri.md: una regola non cambia senza aggiornare quel file e data/casi_riferimento.json,
che scripts/prova_regole.py ricontrolla a ogni giro.
"""

import re

# ------------------------------------------------------------------ librerie: gruppi di partenza
# Categoria principale di Overture -> gruppo nostro.
GRUPPI = {
    "bookstore": "libreria",
    "used_bookstore": "libreria dell'usato",
    "academic_bookstore": "libreria universitaria",
    "comic_books_store": "fumetteria",
    "newspaper_and_magazines_store": "edicola",
    "video_game_store": "videogiochi",
    "music_and_dvd_store": "musica e video",
    "vinyl_record_store": "musica e video",
    "video_and_video_game_rental": "musica e video",
    "books_music_and_video_store": "libri, musica e video (generico)",
    "book_magazine_distribution": "distribuzione libri e riviste",
    "bookbinding": "legatoria",
    "bookkeeper": "contabile (non è una libreria)",
}

# Gruppi che contano come libreria in tutti i numeri del sito.
LIBRERIE = ("libreria", "libreria dell'usato", "libreria universitaria")
# Secondo livello, contato a parte e mai sommato alle librerie senza dirlo.
NEGOZI_MISTI = ("negozio misto con libri",)
# Stati che non si contano mai.
STATI_ESCLUSI = ("permanently_closed", "doppione")

# ------------------------------------------------------------------ librerie: regole sul nome
# Regola N1. Correzioni dal nome: la prima che vale vince.
CORREZIONI = [
    (r"bibliotec", "biblioteca (non è una libreria)"),
    (r"cartolibr|cartoler|cartol|cartoleria|cancelleria|paper|papier|karta|stationery|buffetti", "cartolibreria o cartoleria"),
    (r"\bstampa\b|tipografi|collezionis|souvenir|software|gestional", "altro"),
    (r"edicol|giornal", "edicola"),
    (r"fumett|comix|comic|manga", "fumetteria"),
    (r"giocattol|\bgioc|toys|games", "giocattoli e giochi"),
    (r"registri|contabil|forniture per ufficio|modulistica", "forniture per ufficio"),
    (r"\bfiera\b|mercatino", "fiera o mercatino"),
]
# Regola N2. Attività che non sono negozi aperti al pubblico. Valgono solo se il nome non dice «librer».
NON_NEGOZI = [
    (r"editor|edizioni|editrice|agenzia|promozion|rappresentanz|distribuz|diffusione|giuffr|lefebvre"
     r"|\bs\.?p\.?a\.?\b|tipografi", "editore, agenzia o distributore (non è una libreria)"),
    (r"legatori", "legatoria"),
    (r"articoli religiosi", "articoli religiosi"),
    (r"dipartimento|\bufficio\b", "ente o ufficio (non è una libreria)"),
    (r"^amazon(?!.*counter)", "altro"),
]
# Regola N3. Un punto generico diventa libreria se il nome lo dice.
NOMI_DA_LIBRERIA = r"librer|mondadori|feltrinelli|giunti|ubik|libraccio|rizzoli|arion|bookstore|\blibri\b"
# Regola N4. Recupero da edicole, fumetterie, musica, videogiochi e giochi (28/11/2026).
NOMI_RECUPERO = r"librer|mondadori|feltrinelli|giunti al punto|ubik|libraccio|rizzoli|bookstore|book ?shop"
NEGOZI_DA_RECUPERARE = ("edicola", "fumetteria", "musica e video", "videogiochi", "giocattoli e giochi")
# Regola N5. Libreria «certa»: il nome dice che si vendono libri, oppure il punto è su OpenStreetMap.
NOME_CERTO = re.compile(r"librer|librai|libri|libro|book|mondadori|feltrinelli|giunti|ubik|libraccio|arion|"
                        r"librerie coop|rizzoli|paoline|san paolo|einaudi|bibli|lettur|letter|legg")
POSSIBILE = "possibile libreria (non verificabile dal nome)"

# ------------------------------------------------------------------ librerie: doppioni
RAGGIO_STESSO_NOME_M = 150   # stesso nome a meno di 150 metri: stesso negozio
RAGGIO_NOME_SIMILE_M = 300   # nome che inizia con l'altro, stesso comune, meno di 300 metri
LUNGHEZZA_MINIMA_SIMILE = 8  # sotto gli 8 caratteri il confronto per inizio del nome non si fa


def primario(tassonomia):
    if "'primary': " not in (tassonomia or ""):
        return ""
    return tassonomia.split("'primary': ")[1].split(",")[0].strip()


def classifica_nome(nome, categoria, motivo="categoria"):
    """Gruppo di un punto dalle regole N1-N4. Restituisce (gruppo, regola)."""
    nome = (nome or "").lower()
    base = "altro, con 'libreria' nel nome" if motivo == "nome" else GRUPPI.get(categoria, "altro")
    if base in ("libreria", "libri, musica e video (generico)", "altro, con 'libreria' nel nome"):
        for regola, nuovo in CORREZIONI:
            if re.search(regola, nome):
                return nuovo, "N1"
        if "librer" not in nome:
            for regola, nuovo in NON_NEGOZI:
                if re.search(regola, nome):
                    return nuovo, "N2"
        if base != "libreria" and re.search(NOMI_DA_LIBRERIA, nome):
            return "libreria", "N3"
    elif base in NEGOZI_DA_RECUPERARE and re.search(NOMI_RECUPERO, nome):
        if re.search(r"fumett|comix|comic|manga", nome):
            return base, "categoria"
        if re.search(r"cartol", nome):
            return "cartolibreria o cartoleria", "N4"
        if re.search(r"edicol|giornal|tabacch", nome):
            return "negozio misto con libri", "N4"
        return "libreria", "N4"
    return base, "categoria"


def libreria_certa(gruppo, nome, su_osm):
    """Regola N5: una libreria resta tale solo se il nome lo dice o se è su OpenStreetMap."""
    if gruppo in LIBRERIE and not su_osm and not NOME_CERTO.search((nome or "").lower()):
        return POSSIBILE, "N5"
    return gruppo, None


# ------------------------------------------------------------------ biblioteche (ICCU)
# Regola B1. Contano le biblioteche attive, con accesso non riservato e di pubblica lettura; le altre aperte
# a tutti (conservazione, importante non specializzata, nazionale) solo se gestite da un ente pubblico.
TIPI_APERTI = {"Pubblica", "Di conservazione", "Importante non specializzata", "Nazionale"}
ENTI_PUBBLICI = {"Comune", "Provincia", "Città metropolitana", "Regione", "Ministero della Cultura",
                 "Direzione generale Biblioteche e istituti culturali",
                 "Consorzio e/o associazioni di regioni, province, comuni e comunità montane"}

# ------------------------------------------------------------------ distanze
# Regola D1. Soglie dei minuti in auto (matrici ISTAT, municipio-municipio, feriale ore 8:30).
VICINO_MIN = 15
LONTANO_MIN = 30


# ------------------------------------------------------------------ scrittura (regole S3, S4, S7)
# Parole da istituto di statistica o che giudicano: vietate nel racconto (tutto quello che sta prima del Metodo).
# Accanto, la parola di tutti i giorni da usare. Nel Metodo i nomi tecnici sono ammessi, spiegati.
PAROLE_VIETATE = {
    r"\bindicator[ei]\b": "misura, numero",
    r"\bcorrelazion[ei]\b": "vanno insieme, legame",
    r"\bunità territorial[ei]\b": "comuni, paesi",
    r"\bpopolazione residente\b": "persone, abitanti",
    r"\bsi rileva\b|\bsi evidenzia\b|\bsi registra\b": "dire il fatto",
    r"\bincidenza\b": "quanti su cento",
    r"\btasso di\b": "quanti su cento",
    r"\bvariabil[ei]\b": "misura",
    r"\bstatisticamente\b|\bsignificativ[oaie]\b": "dire il numero",
    r"\bpertanto\b|\bnonché\b|\bsuddett[oaie]\b": "quindi, e",
    r"\bdrammatic|\bpreoccupant|\ballarmant|\bsconvolgent|\bincredibil": "lasciare parlare il numero",
}
