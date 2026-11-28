# Il territorio legge

Quanto devi spostarti per incontrare un libro? Una mappa d'Italia, comune per comune, di biblioteche, librerie e
minuti di strada, messa accanto a quanto si legge, ai redditi e ai laureati. Solo dati ufficiali e aperti, con fonte,
licenza e data di aggiornamento per ogni numero.

Un progetto di Marco Novali.

## Cosa fa

- **Per ogni comune** (7.896): biblioteche aperte a tutti, librerie, minuti in auto dalla biblioteca e dalla libreria più vicine, abitanti, bambini 0-14, reddito medio.
- **Per ogni regione** (20): lettori nel tempo libero, laureati, reddito, quota di abitanti con una libreria vicina, e i legami fra queste misure.
- **Una pagina** (`sito/index.html`) che racconta i numeri in parole semplici. Ogni numero della pagina viene dai dati: nessuno è scritto a mano.

## Come funziona

Ogni mese, in ordine (calendario completo in [`docs/giri-automatici.md`](docs/giri-automatici.md)):

| Script | Cosa fa |
|---|---|
| `scarica_fonti.py` | Scarica comuni, abitanti, tempi di percorrenza (ISTAT), biblioteche (ICCU), redditi (MEF). |
| `librerie_mappe_aperte.py` | Scarica i punti vendita di libri da Overture e OpenStreetMap e li assegna al comune. |
| `unifica_librerie.py` | Unisce le due fonti e applica le regole: che cosa è una libreria, doppioni, correzioni a mano. |
| `calcola_schede.py` | Calcola la scheda di ogni comune. |
| `confronti_regioni.py` | Calcola gli indicatori per regione e i legami fra di essi. |
| `prepara_sito.py` | Prepara i file della pagina e scrive i testi con i numeri presi dai dati. |
| `verifica_dati.py` | Controlli automatici (copertura, totali, limiti, doppioni, casi di riferimento, numeri della pagina). Se uno dà ERRORE non si pubblica. |

`scarica_lettura.py` e `scarica_istruzione.py` scaricano i dati ISTAT sulla lettura e quelli Eurostat sui laureati:
escono una volta l'anno e si lanciano a mano.

## Le regole e i registri

Tutto quello che decide un numero sta scritto in un posto solo.

| Dove | Che cosa contiene |
|---|---|
| [`docs/criteri.md`](docs/criteri.md) | **Le regole**, in parole semplici, ciascuna con data, motivo e caso che l'ha fatta nascere. |
| `scripts/regole.py` | Le stesse regole nel codice. Tutti gli script le leggono da qui. |
| `data/casi_riferimento.json` | I casi veri che ogni regola deve rispettare. `scripts/prova_regole.py` li ricontrolla a ogni giro. |
| `data/librerie/correzioni.csv` | Il registro delle correzioni a mano: quale punto cambia, perché, con quale prova e in che data. |
| `data/grezzi/registro.json` | Da dove viene ogni file scaricato: indirizzo, ente, licenza, data. |
| `data/librerie/fonti.json` | Versione di Overture e data di OpenStreetMap usate. |
| `sito/citazioni.json` | I numeri presi da studi esterni, ciascuno con il link. |
| [`docs/registro-prove.md`](docs/registro-prove.md) | Ogni prova fatta sui dati, con il metodo e l'esito. |
| [`docs/da-decidere.md`](docs/da-decidere.md) | Le cose aperte. |
| `sito/verifica.md` | L'esito degli ultimi controlli automatici. |

I dati risultanti: `data/librerie/punti_vendita.csv` (un punto per riga, con gruppo e regola che lo ha deciso:
non si scarta niente), `data/schede/comuni.csv` (un comune per riga), `data/analisi/regioni.json` (una regione
per riga).

## Come si evitano gli errori

1. **Le mappe aperte sbagliano categoria**: cartolibrerie registrate come librerie, librerie registrate come edicole. Le regole sul nome (N1-N5 in `docs/criteri.md`) correggono gli errori più frequenti.
2. **Meglio perdere una libreria vera che contare un negozio di regali**: conta come libreria solo un punto il cui nome dice che vende libri o che è confermato su OpenStreetMap.
3. **Ogni regola ha un caso**: se una modifica alle regole cambia l'esito di un caso noto, il giro si ferma.
4. **Prove a campione**: prova sul campo su 30 comuni il 9/11/2026 (27 giusti, 2 sbagliati, 1 incerto), audit il 28/11/2026. Tutto in `docs/registro-prove.md`.
5. **Nessuna correlazione presentata come causa.**

## Limiti da conoscere

- Le mappe aperte non sono un censimento: una libreria che manca qui può esistere. Il dato è solido per dire **se** in un comune c'è una libreria e **quanto è lontana** la più vicina, meno per contare i negozi.
- Nei comuni medi (10-20 mila abitanti) l'errore è più alto: nell'audit del 28/11 circa 2-3 comuni su 10 «senza libreria» ne avevano una che le mappe aperte non contengono.
- I minuti sono da municipio a municipio: la distanza dentro un comune grande non si misura.
- I tempi di percorrenza ISTAT si riferiscono al 2020.

## Fonti e attribuzioni

- ISTAT: elenco dei comuni, popolazione residente (POSAS), matrici dei tempi di percorrenza, indagine sulla lettura, confini amministrativi (CC BY 4.0)
- ICCU, Anagrafe delle biblioteche italiane (CC0 1.0)
- MEF, dichiarazioni dei redditi per comune
- Eurostat, livello di istruzione (edat_lfse_04)
- © Overture Maps Foundation, licenze per singolo luogo (CDLA-Permissive-2.0, Apache-2.0, CC0-1.0)
- © OpenStreetMap contributors, ODbL 1.0

## Segnalare un errore

Se conosci una libreria che manca, aggiungila su [OpenStreetMap](https://www.openstreetmap.org) (negozio di libri,
`shop=books`): il mese dopo entra da sola. Per gli altri errori apri una segnalazione nel repository.
