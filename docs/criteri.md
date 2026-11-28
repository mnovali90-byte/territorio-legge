# Criteri (un posto solo)

Questo documento è la fonte dei criteri del progetto. **Una regola non cambia senza aggiornare qui** (data, motivo,
caso che l'ha fatta nascere) e senza aggiungere un caso in `data/casi_riferimento.json`, che
`scripts/prova_regole.py` ricontrolla a ogni giro: se un caso non torna, il giro si ferma e non si pubblica nulla.
Il codice delle regole è in `scripts/regole.py`. Quando qui si cita una regola (per esempio N4), nel codice ha lo
stesso nome.

## Librerie

**Che cosa vogliamo contare.** Una libreria è un negozio aperto al pubblico la cui attività principale è vendere
libri. Le mappe aperte (Overture e OpenStreetMap) non lo dicono sempre bene: le regole qui sotto correggono gli
errori più frequenti. Ogni punto, anche quando non conta, resta in `data/librerie/punti_vendita.csv` con il suo
gruppo e la regola che lo ha deciso (colonna `regola`).

| Regola | Data | Che cosa fa | Motivo | Caso |
|---|---|---|---|---|
| N1 | 08/11/2026 | Correzioni dal nome di un punto registrato come libreria o come negozio generico: biblioteche, cartolibrerie, edicole, fumetterie, giochi, forniture per ufficio e mercatini vanno nel loro gruppo | molte cartolibrerie e biblioteche sono registrate come «bookstore» | Cartolibreria Nani (Alzano Lombardo) |
| N1 | 28/11/2026 | Aggiunti «software» e «gestionale» tra i nomi che non sono librerie | un'azienda di software contava come libreria | Mr.Book (Roma), audit del 28/11 |
| N2 | 08/11/2026 | Editori, agenzie, distributori, legatorie, uffici e punti di ritiro Amazon non sono librerie, a meno che il nome non dica «librer» | una «Libreria Editrice» è un negozio vero, un'agenzia di un editore no | Libreria Editrice Fiorentina |
| N3 | 08/11/2026 | Un punto generico con un nome da libreria (libreria, Mondadori, Feltrinelli, Giunti…) diventa libreria | catene registrate come negozi generici | — |
| N4 | 28/11/2026 | Recupero da edicole, fumetterie, musica, videogiochi e giochi: se il nome dice libreria (o è una catena) il punto torna libreria; se dice anche cartoleria va tra le cartolibrerie; se dice edicola o tabacchi va tra i **negozi misti con libri**; le fumetterie restano fumetterie | 268 punti con «libreria» nel nome erano finiti in altre categorie | Libreria Homo Ludens (Alzano Lombardo), classificata «videogiochi» |
| N5 | 09/11/2026 | Conta come libreria solo un punto il cui nome dice che si vendono libri, oppure segnato come libreria su OpenStreetMap. Gli altri restano «possibile libreria» e non contano | prova sul campo del 09/11: tra i punti senza nome riconoscibile c'erano negozi di regali | Peter Pan (Alanno) |
| M1 | 28/11/2026 | I **negozi misti con libri** (edicola-libreria) si contano a parte e non si sommano mai alle librerie senza dirlo | secondo livello onesto, per confronti con chi usa definizioni più larghe (AIE) | Edicola Libreria Stella (Santa Sofia) |
| X1 | 09/11/2026 | Doppioni: stesso nome a meno di 150 metri, oppure nome che inizia con l'altro (almeno 8 caratteri) nello stesso comune a meno di 300 metri. Si tiene il punto più affidabile, gli altri restano nel file con stato «doppione» | la stessa libreria segnata due volte | «Mondadori Point» e «Mondadori Point Ostuni» |
| X2 | 08/11/2026 | Non si contano i punti chiusi definitivamente né i doppioni | — | — |

### Correzioni a mano

| Regola | Data | Che cosa fa |
|---|---|---|
| C1 | 28/11/2026 | Una correzione a mano entra solo nel registro `data/librerie/correzioni.csv`, con la prova e la data. Vince sulle regole automatiche. |
| C2 | 28/11/2026 | Prove valide: verifica sul posto di una persona, sito o pagina social del negozio, elenco ufficiale dei negozi di una catena, articolo di giornale. **Google e le mappe commerciali servono a trovare dove guardare, non sono una prova**: le loro condizioni d'uso non permettono di ripubblicarne i dati. La prova automatica blocca una correzione che cita Google. |
| C3 | 28/11/2026 | Una libreria che manca del tutto dalle mappe aperte non si aggiunge nel nostro registro: si aggiunge su OpenStreetMap da chi la conosce, e il mese dopo entra da sola. Si segna in `docs/da-decidere.md` finché non è aggiunta. |
| C4 | 28/11/2026 | Un candidato senza una prova valida resta fuori dai conti: il comune risulta senza libreria finché qualcuno non porta la prova. |

## Biblioteche

| Regola | Data | Che cosa fa | Motivo | Caso |
|---|---|---|---|---|
| B1 | 08/11/2026 | Contano le biblioteche dell'anagrafe ICCU attive e con accesso non riservato: tutte quelle di pubblica lettura; le altre aperte a tutti (di conservazione, importante non specializzata, nazionale) solo se gestite da un ente pubblico | restavano fuori biblioteche civiche vere registrate come «di conservazione» | Biblioteca provinciale di Matera |
| B2 | 08/11/2026 | Le biblioteche «temporaneamente chiuse» o «non più esistenti» nell'anagrafe non contano | il dato ufficiale è quello dell'anagrafe | Terracina (prova sul campo del 09/11) |

## Distanze

| Regola | Data | Che cosa fa |
|---|---|---|
| D1 | 08/11/2026 | I minuti sono quelli delle matrici ISTAT dei tempi di percorrenza in auto, da municipio a municipio, giorno feriale alle 8:30 (scenario 2020, confini 2021). Chi ha una libreria nel proprio comune ha 0 minuti. |
| D2 | 08/11/2026 | Soglie: **vicino** entro 15 minuti, **lontano** oltre 30 minuti (`VICINO_MIN`, `LONTANO_MIN`). |
| D3 | 08/11/2026 | La distanza dentro un comune grande (centro e periferie) non si misura: è un limite dichiarato. |

## Lettura e confronti tra regioni

| Regola | Data | Che cosa fa |
|---|---|---|
| L1 | 08/11/2026 | «Lettori» = chi ha letto almeno un libro nel tempo libero negli ultimi 12 mesi (ISTAT: solo tempo libero + anche tempo libero). La definizione larga («ha letto per qualsiasi motivo») si cita solo con il suo nome. |
| R1 | 08/11/2026 | I legami tra regioni si misurano con la correlazione di Spearman sulle 20 regioni, e con la correlazione parziale quando si toglie l'effetto di reddito e laureati. |
| R2 | 09/11/2026 | **Niente correlazioni presentate come cause.** Un legame si scrive «vanno insieme», mai «fa leggere». |

## Pagina

| Regola | Data | Che cosa fa |
|---|---|---|
| P1 | 09/11/2026 | Nessun numero scritto a mano nella pagina: ogni numero viene dai dati (`scripts/prepara_sito.py`) e `scripts/verifica_pagina.py` blocca la pubblicazione se ne trova uno. |
| P2 | 09/11/2026 | I numeri presi da studi esterni stanno in `sito/citazioni.json`, ciascuno con il link alla fonte. |
| P3 | 09/11/2026 | Ogni dato mostra fonte, licenza e data dell'ultimo aggiornamento. |
| P4 | 09/11/2026 | Scrittura semplice, non da istituto di statistica: regole di dettaglio nella sezione «Scrittura». |

## Scrittura

Si scrive come un giornalista, non come un rapporto statistico. I testi non li inventa nessuno durante la visita:
sono scritti una volta, con i numeri lasciati in bianco, e lo script li riempie dai dati ogni mese (regola P1).

| Regola | Data | Che cosa fa | Controllo |
|---|---|---|---|
| S1 | 28/11/2026 | Prima la notizia, poi la spiegazione: ogni blocco si apre con il fatto, non con il contesto | rilettura |
| S2 | 28/11/2026 | Un numero per frase, al massimo due, detto anche a parole quando aiuta («quasi 9 italiani su 10») | rilettura |
| S3 | 28/11/2026 | Frasi corte, verbi attivi: «mancano le librerie», non «si rileva un'assenza di punti vendita» | automatico in parte (parole vietate) |
| S4 | 28/11/2026 | Parole di tutti i giorni: niente «indicatore», «correlazione», «unità territoriale», «popolazione residente», «incidenza», «tasso di», «variabile», «pertanto», «nonché» | automatico: `PAROLE_VIETATE` in `scripts/regole.py`, controllate da `scripts/verifica_pagina.py` su tutto il racconto prima del Metodo |
| S5 | 28/11/2026 | Comuni con nome e cognome: un esempio vero vale più di una media | rilettura |
| S6 | 28/11/2026 | Il dubbio si dice una volta, chiaro, nel punto giusto; non sparso in ogni frase | rilettura |
| S7 | 28/11/2026 | Niente aggettivi che giudicano («drammatico», «preoccupante», «allarmante»): il giudizio lo dà il numero | automatico: parole vietate |
| S8 | 28/11/2026 | Ogni frase deve reggere da sola: condivisa senza il resto della pagina non deve diventare falsa | rilettura |
| S9 | 28/11/2026 | Nel Metodo i nomi tecnici sono ammessi (per esempio «correlazione per ranghi»), sempre spiegati a parole | — |
