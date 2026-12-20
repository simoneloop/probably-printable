# Un solo progetto per prodotto

## Dalla prima stampa alla versione condivisibile

- Scegli un nome breve e identificabile fuori cartella, per esempio «Supporto da tavolo.3mf». Usa lo stesso percorso per tutta la vita del prodotto. Evita nomi generici, date, numeri progressivi e suffissi come definitivo. Se il file esistente ha un nome diverso, evita di rompere collegamenti senza avvisare.
- Organizza i piatti per funzione e necessità di stampa. Controlla quantità per assieme, duplicati voluti, orientamento, filamenti, pause, materiale di interfaccia e ordine di assemblaggio. Le parti provate separatamente confluiscono nel progetto comune. Non aggiungere pezzi superati o provini fra gli elementi da stampare.
- Distingui assieme montato, disposizione sui piatti e sorgente modificabile. Tieni il CAD e le dipendenze in Sorgenti. Prova a riaprire da un altro percorso per scoprire riferimenti assoluti a file temporanei. Utilizza un'area di lavoro temporanea per candidati e rapporti, senza sovrascrivere i prototipi dell'utente o pubblicarli.
- Prima di riutilizzare uno STEP o uno script del progetto confronta la distinta con il 3MF attuale. Verifica se l'assieme usa fermi superati, manca una dipendenza o la rigenerazione scriverebbe un secondo progetto con un nome precedente. Segnala le differenze e non eseguire alla cieca i generatori.

## Aggiornamento selettivo

1. Identifica il master da nome, contenuto, oggetti e piatti. Se più file restano plausibili, chiedi quale contenga le ultime personalizzazioni. Rileva modifiche aperte e registra l'impronta del master. Lavora su una copia temporanea sullo stesso volume. Se una parte è già stampata, conserva le sue interfacce salvo richiesta contraria.
2. Crea un inventario per piatto. Includi nomi, ID, numero di istanze, risorsa geometrica con trasformazione, assegnazioni di estrusore, texture, modificatori, supporti dipinti, volumi negativi, testo e impostazioni effettive dopo ereditarietà. Controlla se una modifica globale si propagherebbe a oggetti di altri piatti. Se serve, rendi indipendente la risorsa o l'override sul solo piatto richiesto.
3. Per sole modifiche a pareti, densità, trama o abilitazione supporti a livello oggetto su file con Metadata/model_settings.config compatibile Bambu, dalla skill esegui `python scripts/check_plate.py originale.3mf candidato.3mf 2` usando plater_id. Confronta tutte le differenze elencate con l'incarico. Lo script segnala anche cambi estranei innocui come anteprime rigenerate. In caso di rifiuto ispezionali prima del salvataggio. Non copre la modifica della geometria né prova che lo slicer applichi gli override.
4. Per modifiche geometriche confronta inventario e geometria nelle coordinate del piatto, ignorando solo differenze giustificate come la rinumerazione degli ID. Controlla singolarmente gli accoppiamenti con i pezzi conservati. Una mesh nuova può invalidare la pittura delle facce. Non riutilizzare automaticamente indici di triangoli o G-code preesistente. Se lo slicer non conserva le funzionalità necessarie, riapri con quello di origine o segnala cosa impedisce la modifica.
5. Riapri come progetto intero, senza importare solo la mesh. Affetta tutti i piatti alla prima creazione e quelli coinvolti a ogni aggiornamento. Verifica anche gli altri se cambia il profilo condiviso o la dipendenza non è chiara. Riesamina gli avvisi, compresi quelli già presenti. Un problema preesistente va distinto da una regressione.
6. Se un controllo fallisce, preserva il master e correggi il candidato. Se il master è cambiato nel frattempo integra le modifiche concorrenti prima di sostituirlo. Dopo la verifica usa una sostituzione atomica ove disponibile e controlla il file finale. Non lasciare accanto al master copie di lavoro. Se il file è bloccato, non chiudere forzatamente applicazioni o perdere modifiche.

## Consegna per chi ha già stampato

Indica separatamente **da ristampare**, **da riutilizzare** e **da verificare prima del riuso**. Includi nome nel progetto, quantità, piatto e motivo. Distingui ricambi, pezzi aggiuntivi per una configurazione più lunga e parti da smontare e rimontare senza ristampa. Se basta cambiare il montaggio scrivi esplicitamente che non serve ristampare. Se è cambiato solo il profilo, valuta come sono stati prodotti i pezzi esistenti prima di scartarli. Indica come selezionare le sole istanze necessarie senza duplicare il progetto.

## Scritta personalizzabile e condivisione

Crea testo nativo dello slicer se richiesto. Per un guasto prova prima il valore esatto che sparisce e identifica la fase.

- Già nell'editor controlla font disponibile, glifi, visibilità, ancoraggio e trasformazione locale.
- Dopo riapertura verifica che testo nativo, ruolo sottrattivo o additivo e corpo padre siano rimasti associati. Modifica di nuovo senza appiattire in mesh.
- Solo nello slicing seziona lungo la normale della faccia. Per un'incisione il volume negativo di ogni glifo deve attraversare la superficie esterna anche dopo aver rigenerato il testo. Controlla che restino tratti leggibili e spazi interni aperti nei percorsi.

Per incisione verifica sottrazione e spessore residuo. Per rilievo verifica sovrapposizione e prima linea sostenuta. Un colore distinto richiede un'assegnazione o un cambio filamento esplicito solo se si desidera il contrasto. Prova l'editor con un valore breve e uno lungo, verifica font, accenti, orientamento sulla faccia inclinata e leggibilità delle linee. Salva, riapri e affetta il testo modificato, poi ripristina quello richiesto. Se l'editor non è disponibile, dichiara che la personalizzazione resta da confermare.

Quando viene richiesta la condivisione, identifica il 3MF esatto da contenuto e impronta. Distingui file sorgente e profilo di stampa. Usa foto reali per documentare il risultato e viste dall'assieme per illustrare la geometria. Distingui chiaramente render e fotografie. Evita percorsi personali, credenziali e file estranei. Pubblica solo con autorizzazione esplicita.
