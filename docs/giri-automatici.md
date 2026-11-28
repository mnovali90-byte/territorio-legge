# Giri automatici

Che cosa gira da solo su GitHub, quando, e che cosa lo fa partire. Ogni giro che cambia i dati finisce con i
controlli di `scripts/verifica_dati.py`: se un controllo dà ERRORE, il giro si ferma e non si pubblica nulla.

| Giro | Quando | Che cosa fa |
|---|---|---|
| Scarica fonti ufficiali (`scarica.yml`) | il 2 di ogni mese, ore 4:37 UTC | Scarica ISTAT (comuni, abitanti, tempi di percorrenza), ICCU (biblioteche), MEF (redditi). Registra tutto in `data/grezzi/registro.json`. |
| Librerie dalle mappe aperte (`librerie.yml`) | il 3 di ogni mese, ore 4:17 UTC; anche quando cambia lo script di scarico | Scarica Overture e OpenStreetMap, poi applica le regole (`unifica_librerie.py`). |
| Calcola schede dei comuni (`schede.yml`) | dopo ciascuno dei due giri sopra; anche quando cambiano regole, registro delle correzioni, script di calcolo o pagina | Rifà la classificazione delle librerie, calcola schede e confronti, prepara la pagina, esegue i controlli, salva. |
| Lettura (`lettura.yml`) e istruzione (`istruzione.yml`) | solo a mano o quando cambia lo script | ISTAT pubblica i dati sulla lettura una volta l'anno: si lanciano quando esce la nuova edizione. |
| Esplora fonti (`esplora.yml`), confini (`geo.yml`) | solo a mano | Strumenti di servizio. |

I giri che salvano dati non girano mai in contemporanea: uno aspetta la fine dell'altro.

## Quando escono i dati delle fonti

| Fonte | Ogni quanto cambia |
|---|---|
| Overture Places | circa ogni mese (una release al mese) |
| OpenStreetMap | ogni giorno; noi lo leggiamo una volta al mese |
| Anagrafe ICCU delle biblioteche | continuamente; noi la leggiamo una volta al mese |
| ISTAT popolazione | una volta l'anno (1° gennaio) |
| ISTAT tempi di percorrenza | raramente (lo scenario attuale è il 2020) |
| ISTAT lettura | una volta l'anno |
| MEF redditi | una volta l'anno |

## Lanciare un giro a mano

Su GitHub: **Actions → nome del giro → Run workflow**.
