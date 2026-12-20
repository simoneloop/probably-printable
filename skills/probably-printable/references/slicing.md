# Verifica di stampa e progetti multipiatto

## Prima dello slicing

- Su una copia temporanea riapri il 3MF come progetto completo nello slicer di destinazione. Registra versione dello slicer, macchina, ingombro utile, piastra, ugello, materiale per estrusore e profilo. Se manca un profilo, indica il limite della prova. Evita sostituzioni silenziose di materiale e macchina.
- Raccogli per ciascun piatto identificatore interno, nome, parti e quantità, modificatori, trasformazioni, colori e impostazioni effettive. Controlla istanze disattivate, oggetti fuori area, assegnazioni di estrusore, unità e altezza minima. Un modificatore può estendersi oltre il pezzo, il suo effetto dipende dall'intersezione reale.
- Confronta il progetto aggiornato col precedente, incluse risorse condivise. Se cambiano impostazioni globali, verifica tutti i piatti che le ereditano. Se la richiesta riguarda un singolo piatto, isola i cambiamenti prima di procedere. Mantieni separati il progetto modificabile e l'esportazione affettata di verifica.

## Ottenere evidenza per piatto

Alla prima consegna affetta tutti i piatti. Per modifiche isolate affetta almeno quelli interessati e verifica la conservazione degli altri. Usa una cartella temporanea vuota per ogni esecuzione per evitare risultati obsoleti. Conserva codice d'uscita, log, riepilogo, percorsi e metadati associati allo stesso lavoro. Un errore di esportazione può lasciare file G-code validi ma nessun progetto affettato utilizzabile.

Per Bambu Studio verifica le opzioni della build locale. Esempio verificato con la CLI 02.07.01.62 in una directory temporanea vuota, usando il nome semplice per l'export relativo a outputdir. Sostituisci i percorsi tra parentesi angolari. Il primo comando usa l'eseguibile locale e il secondo richiede Python.

```text
<bambu-studio> --slice 0 --outputdir . --export-3mf sliced.3mf "<progetto-assoluto.3mf>"
python "<cartella-skill>/scripts/check_slice.py" result.json sliced.3mf --plates 1 2 3 4
```

In questo esempio 0 richiede tutti i piatti e 1 2 3 4 è l'elenco atteso del progetto di prova. Per il solo secondo piatto usa `--slice 2` e `--plates 2`. Verifica gli indici reali nei report, senza dedurli dagli ID degli oggetti. Se l'applicazione si avvia in modalità grafica, attendi il completamento effettivo prima di leggere gli output. Per altri slicer usa i riepiloghi e le anteprime native equivalenti.

Il controllo in sola lettura legge il codice di ritorno JSON, i campi di avviso noti, i nodi XML warning ed error, gli oggetti saltati e il flag outside. Incrocia gli indici dei piatti e riporta tempo, peso e uso dei supporti se presenti. Interpreta i codici di uscita dello script così:

- **0** — nessuna segnalazione nei campi esaminati. Il controllo non interpreta tutti i formati, non confronta le mesh e non certifica i percorsi.
- **1** — avvisi da esaminare. Riporta piatto, sorgente e messaggio. Confronta profilo effettivo, materiale, piastra e istruzioni del produttore prima di cambiare temperature. Ad esempio, `bed_temperature_too_high_than_filament` può apparire solo in `Metadata/slice_info.config` con `warning_message` vuoto nel JSON. Non trasformare il valore di una proprietà del materiale nella temperatura del piatto.
- **2** — errore, dati mancanti, formato non gestito o insieme dei piatti incoerente. Correggi la causa e ripeti. Se manca una sorgente di dati, controlla manualmente le altre e dichiara il limite.

Controlla anche il log e la UI. L'identità dei piatti da sola non dimostra che due report appartengano alla stessa esecuzione. Se restano avvisi che incidono sulla stampa, non dichiarare il progetto pronto senza riserve.

## Ispezione dei percorsi

1. Conferma per ciascun piatto che il G-code sia stato effettivamente prodotto, che gli oggetti attesi siano presenti nell'anteprima e che nessuna riparazione automatica abbia chiuso giochi, testi o sedi.
2. Controlla primo strato, contorni sottili, numero reale di pareti, adesione, copertura, transizioni di riempimento, supporti e superfici di accoppiamento. Verifica gli strati prima, durante e dopo ogni punto critico, annotando altezza o numero di strato e coordinate. Per giunti usa [paths.md](paths.md). Per le cavità usa [supports.md](supports.md).
3. Se cambi geometria o profilo dopo la verifica, riaffetta e ripeti i controlli toccati. Riapri il candidato finale verificando che profili, testi modificabili e assegnazioni siano stati effettivamente salvati.
4. Riporta piatti verificati, configurazione, consumo e durata stimati, supporti effettivi, avvisi aperti e prove fisiche ancora necessarie. Non inviare comandi alla stampante durante la verifica digitale.
