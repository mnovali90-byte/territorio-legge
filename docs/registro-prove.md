# Registro delle prove

Ogni prova fatta sui dati, in ordine di data: come è costruita, che cosa è uscito e che cosa abbiamo deciso.
Serve a non rifare prove già fatte. I dati di fonti commerciali usati per controllare (per esempio Google Maps)
non si conservano: qui resta solo il nostro giudizio.

## 09/11/2026 — Prova sul campo su 30 comuni

30 comuni estratti a caso (seme 20261109: 10 sotto i 3.000 abitanti, 10 tra 3.000 e 20.000, 10 sopra i 20.000).
Domanda: il comune ha almeno una vera libreria, e i nostri dati dicono lo stesso?
- 27 giusti, 2 sbagliati (un negozio di regali contato come libreria; una libreria vera non classificata), 1 incerto.
- Circa due nomi su tre sono librerie vere: il dato serve per dire se nel comune c'è una libreria e quanto è lontana, non per contare i negozi.
- Biblioteche corrispondenti, tranne Terracina (temporaneamente chiusa nell'anagrafe).
- Decisione: nasce la regola N5 (librerie riconoscibili dal nome o confermate su OpenStreetMap). Dettaglio in `sito/campione.json`.

## 28/11/2026 — Audit dopo il censimento ALI

Dati: commit 563bd64 (9 nov 2026), Overture 2026-10-21.

### Controlli automatici (scripts/verifica_dati.py)
Tutti OK. Avvisi noti: 9 comuni senza tempi, 71 librerie senza nome.

### Prova 1 — Le librerie contate esistono? (stato «non indicato»)
10 librerie estratte a caso tra quelle senza stato. Verifica su Google Maps solo in chat, nulla salvato.
Esito: 9 esistono e sono aperte, 1 dubbia (Rupture, Venezia: recensioni dicono «sempre chiusa»).
3 su 10 sono edicola + libri (Lanusei, Cordenons, San Vito di Cadore).

### Prova 2 — I nomi sono librerie vere?
60 nomi estratti a caso (seme 20261128) tra le librerie contate.
Esito: 57 plausibili, 3 dubbi (un software gestionale a Roma, «Libreria Comunale» da OSM forse biblioteca, «Carta & Book»).

### Prova 3 — I comuni «senza libreria» lo sono davvero?
10 comuni sopra i 10.000 abitanti senza libreria (seme 1128), cercati su Google Maps.
Esito: 7 confermati, 3 hanno una libreria che non contiamo:
- Gussago e Argenta: la libreria esiste ma manca da Overture e da OSM → limite della fonte (da aggiungere su OpenStreetMap).
- Alzano Lombardo (Libreria Homo Ludens): presente ma classificata «videogiochi» da Overture.

### Prova 4 — Regola dei nomi
268 punti hanno «libreria» o simili nel nome ma sono in altre categorie (edicola 71, fumetteria 53, musica e video 29…).
Se fossero contati: 35 comuni in meno senza libreria (356.000 abitanti). Quota nazionale da 83,0% a circa 82,5%.

### Prova 5 — Sensibilità alla definizione
Solo librerie certe 83% dei comuni / 20,8 M abitanti; + possibili 78% / 17,7 M; + cartolibrerie 70% / 13,0 M; + edicole 61% / 9,5 M.

### Conclusioni
- Il dato nazionale (83%) è solido: cambia di poco con le correzioni.
- Il numero dei comuni medi (10-20 mila) senza libreria è sovrastimato: probabile errore di 2-3 su 10.
- Da correggere: recupero per nome dalle altre categorie; avviso in pagina sui comuni medi.

### Verifica comuni sopra i 10.000 abitanti senza libreria — blocco 1 (i 30 più popolosi)
Metodo: ricerca «libreria <comune>» su Google Maps in chat (nulla salvato), poi conferma su fonti indipendenti.
- 21 comuni: assenza confermata (solo cartolibrerie, edicole, biblioteca). Tra questi Ercolano, Cesano Maderno, Monreale, Pioltello, Corsico, Villaricca, Castel Volturno, Giussano, Lainate, Niscemi, Biancavilla, Casal di Principe.
- 9 comuni con un possibile negozio da confermare: Poggiomarino, Mentana, San Miniato, Putignano, Alatri, Aci Catena, Sant'Antimo, Mascalucia, Bagno a Ripoli.
- Capoterra: il possibile negozio è una casa editrice → assenza confermata.
- Conferma su fonti indipendenti con ricerca web: provati 4 candidati (Poggiomarino, Mentana, San Miniato, Putignano), nessuno confermato. I piccoli negozi vivono su Instagram e Facebook, che la ricerca web non vede: il metodo conferma bene le assenze, quasi mai le presenze.
- Decisione di Marco (28/11): lasciare così. I 9 comuni restano senza libreria finché qualcuno non porta una prova valida (regola C4).

### Esito della correzione (28/11/2026)
Regola N4 e registro delle correzioni: 166 punti cambiano gruppo (80 tornano librerie, 74 cartolibrerie, 11 negozi misti, 1 a possibile).
Effetto sui comuni senza libreria: da 83,0% a 82,9%; sopra i 10.000 abitanti da 389 a 385. L'errore che resta è fatto di
librerie che le mappe aperte non contengono, non di regole sbagliate.
