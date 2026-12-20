# Scelta e verifica del materiale

## Vincoli prima della selezione

1. Identifica il filamento disponibile, inclusi marca, formulazione e finitura se note. Se l'utente dispone solo di un materiale, valuta prima una geometria compatibile. Quando un limite rimane irrisolto, spiega il compromesso prima di suggerire un acquisto.
2. Descrivi il caso d'uso in termini misurabili. Distingui rigidezza richiesta, flessione ripetuta, urti, tenuta prolungata, attrito, temperatura locale, esposizione al sole e umidità. Per un incastro stabilisci se deve aprirsi una volta oppure regolarmente.
3. Usa la scheda tecnica della formulazione per proprietà e condizioni di stampa, la scheda di sicurezza per la manipolazione e il manuale della macchina per i limiti hardware. Distingui provini stampati in XY e Z, materiale massivo e dati mancanti. Se i dati non sono confrontabili, tratta il calcolo come analisi di sensibilità.

## Confronto iniziale

La [guida ai filamenti di Prusa](https://help.prusa3d.com/filament-material-guide) aiuta a confrontare famiglie e requisiti hardware. I profili specifici prevalgono sugli intervalli generici. Apri la scheda pertinente quando la scelta dipende da una proprietà.

| Famiglia | Dove valutarla | Verifica prima di confermare |
|---|---|---|
| [PLA](https://help.prusa3d.com/article/pla_2062) | Prototipi dimensionali, dettagli e parti rigide in ambiente moderato | Rottura alla radice, urto e deformazione al caldo. Per una clip riduci la deformazione richiesta e verifica il ritorno |
| [PETG](https://help.prusa3d.com/article/petg_2059) | Pezzi tenaci e giunti che richiedono un po' di cedevolezza | Freccia sotto carico, fili nelle guide e adesione alla superficie di stampa. Controlla se serve uno strato separatore |
| [ASA](https://help.prusa3d.com/article/asa_1809) | Applicazioni esposte a sole e intemperie | Ritiro, sollevamento degli angoli, necessità di ambiente controllato, ventilazione e compatibilità della macchina |
| [PA, nylon](https://help.prusa3d.com/article/polyamide-nylon_167188) | Parti tecniche in cui contano tenacità e durata | Condizionamento, assorbimento d'acqua, dimensioni e rigidezza a secco e all'umidità d'uso |
| [TPU e altri flessibili](https://help.prusa3d.com/article/flexible-materials_2057) | Piedini, inserti senza spigoli e rivestimenti deformabili | Durezza effettiva, alimentazione, deformazione sotto compressione, attrito anche da bagnati e ritenzione dell'inserto |

Per compositi e formulazioni speciali verifica abrasività, ugello richiesto, diametro minimo e limiti del percorso di alimentazione. Non trasferire al materiale caricato le impostazioni del polimero di base senza riscontro.

## Verificare il profilo effettivo

- Confronta materiale assegnato a ciascun oggetto e interfaccia di supporto, ugello e diametro, superficie del piatto, temperature del primo strato e successive, raffreddamento, velocità e limiti di portata. Controlla eventuali sovrascritture locali. Un nome di profilo simile può nascondere parametri diversi.
- Se il progetto emette un avviso sulla temperatura, identifica il parametro e la sorgente. Distingui temperatura del piano di stampa, transizione vetrosa, temperatura di deformazione sotto carico e limite d'uso dichiarato. Evita di cambiare il dato del materiale per far sparire l'avviso. Verifica prima la combinazione tra scheda del filamento, tipo di piano e profilo della macchina. Se irrisolto, riporta l'avviso e limita la consegna a progetto da confermare.
- Se la bobina è umida o mostra estrusione instabile, verifica prima lo stato del filamento. Segui le indicazioni specifiche per temperatura e durata di asciugatura e per il supporto della bobina. Vedi [guida all'asciugatura](https://help.prusa3d.com/article/drying-filament_332086).
- Verifica il controllo delle emissioni nell'ambiente previsto. Una camera che stabilizza la temperatura non garantisce di per sé la rimozione di particelle e vapori. Consulta le [indicazioni NIOSH per la stampa 3D](https://www.cdc.gov/niosh/bulletin/2024/safe-3d-printing.html).

## Provino, misura e decisione

Riproduci orientamento, raccordi, pareti, profilo, controparte e vincoli della zona reale. Registra forma e dimensioni iniziali a pezzo raffreddato. Usa almeno una condizione di riferimento per confrontare le varianti. Cambia una variabile per prova quando possibile.

| Fenomeno | Condizione mantenuta | Misura che decide |
|---|---|---|
| Deformazione viscosa nel tempo | Forza costante su un braccio o una mensola | Spostamento iniziale, dopo il tempo di servizio previsto e residuo dopo scarico |
| Rilassamento | Corsa fissa su una molla o un serraggio | Forza iniziale e finale, confrontate con la forza minima necessaria |
| Fatica o usura | Stessa escursione durante i cicli di servizio | Variazione di corsa, ritenzione, gioco, cricche e perdita di forma |
| Deriva ambientale | Stesso montaggio nella condizione d'uso più sfavorevole riproducibile in sicurezza | Accoppiamento, forza e deformazione rispetto alla misura di riferimento |

La distinzione tra deformazione a sforzo costante e perdita di forza a deformazione imposta è discussa nello [studio sul rilassamento del PLA stampato](https://www.mdpi.com/1996-1944/15/10/3509). Orientamento, temperatura e tensione influenzano le prove di [scorrimento viscoso del PLA FDM](https://www.sciencedirect.com/science/article/pii/S1751616123003788). I risultati di una singola formulazione non autorizzano estrapolazioni di durata.

Definisci prima della prova quando una variazione rende il pezzo inutilizzabile. Esempio: se una guida dispone di 0,40 mm di margine utile in una direzione e la deriva relativa misurata nella stessa direzione è 0,30 mm, restano 0,10 mm prima di considerare altri errori indipendenti. Non sottrarre di nuovo scostamenti già compresi nella misura. Se mancano misure, lascia il risultato come ipotesi e specifica la prova necessaria.
