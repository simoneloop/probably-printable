# Orientamento, continuità e consumo

## Confrontare alternative prima di fissare il piatto

1. Disegna sul pezzo i riferimenti in uso e in stampa. Segna il punto di applicazione della forza, il vincolo, la sezione più sottile e la faccia tesa in ciascun verso possibile. Riporta anche urti, rotazione e sollevamento dal lato libero. Se il pezzo lavora capovolto, ricontrolla quale faccia porta il carico.
2. Quando la scelta è incerta, prepara in area temporanea almeno due configurazioni plausibili, ad esempio in piano e sul fianco. Per ciascuna indica dove la trazione tende a separare gli strati, dove si interrompono i cordoni e quali fori cambiano asse. Un ribaltamento può spostare supporti e difetti di primo strato pur lasciando invariata la direzione degli strati.
3. Scarta subito alternative con collisioni, supporti irraggiungibili, instabilità o interfacce che perderebbero precisione. Verifica ingombri reali dopo la rotazione, compresi brim, torre, traiettorie ausiliarie e spazio per la testa in stampa sequenziale.
4. Affetta le alternative rimaste con stesso materiale, ugello, qualità e quantità. Cambia solo ciò che è richiesto dalla posa e annotalo. Confronta i dati sotto. Per una singola posa possibile riporta quale vincolo ha escluso le altre.

| Posa | Rischio alla radice e percorsi | Appoggio e finitura dei contatti | Supporti raggiungibili | g totali | Durata |
|---|---|---|---|---|---|
| A / B | direzione, strati esaminati | facce, ponti e fori | posizione e accesso | inclusi scarti | stessa base di stima |

Preferisci continuità e funzionamento. A parità di affidabilità scegli il compromesso peso, durata e facilità di pulizia richiesto. Evita una stima numerica di portata basata sul solo orientamento.

## Rinforzo continuo

- Per un perno con asse lungo Z di stampa e carico trasversale verifica la flessione alla radice e la trazione che tende a separare gli strati. Evita questa posa quando il carico è importante. Confronta perno nel piano del piatto, appoggio su due lati o riduzione dello sbalzo. Ricontrolla rotondità, ponti e giochi dopo la rotazione.
- Per clip e linguette elastiche preferisci, quando possibile, lunghezza e spostamento di flessione nel piano XY. Segui i cordoni dalla base alla punta sulla faccia tesa. Se ciò richiede supporti intrappolati o indebolisce un'altra sezione portante, confronta un orientamento alternativo o separa il componente. Verifica i cicli con un provino nella posa scelta.
- Nelle zone flesse confronta prima l'aumento dei perimetri continui sulle facce tese con l'aumento del riempimento. Verifica la nuova rigidezza e la corsa se la parte deve flettersi. Un aumento locale delle pareti può interrompere proprio quei contorni.

- Se una radice si rompe in piano, seziona il CAD prima, dentro e dopo il cambio di sezione. Cerca contatti solo tangenti, colli, spigoli e volumi duplicati. Unisci i solidi strutturali con sovrapposizione reale. Non fondere organi mobili o parti smontabili.
- Prolunga la sezione resistente oltre la zona caricata e raccorda gradualmente la nervatura ai due elementi. Mantieni libero il percorso di montaggio. Nella parte elastica verifica che il rinforzo non sposti la flessione in un nuovo intaglio o impedisca la corsa.
- Controlla in anteprima i primi strati di ciascun ramo, il primo incontro e gli strati adiacenti. Una parete sulla superficie di contatto oppure isole che si uniscono solo alla sommità richiedono un controllo dei cordoni. Segui i perimetri su entrambi i lati della radice e verifica se le giunzioni di inizio e fine linea si accumulano nella sezione tesa. Usa [paths.md](paths.md) per la verifica mirata.
- Se il percorso si interrompe al confine del modificatore, affetta una volta senza modificatore e una con sola densità locale, mantenendo costanti le pareti. Confronta la stessa sezione a pari altezza fisica. Se l'interruzione resta, cambia geometria o orientamento e ripeti. Un volume unico nel CAD può ancora produrre percorsi sfavorevoli.

## Ridurre il consumo senza perdere la funzione

Parti dal progetto funzionante. Rileva massa e tempo per la quantità completa, compresi supporti, spurghi e cambi materiale. Conserva una base di confronto nel temporaneo. Prova separatamente sezione e nervature, pareti, poi densità o trama nelle zone scariche. Controlla la copertura degli strati superiori e i ponti interni dopo ogni riduzione. Verifica i modificatori rispetto ai volumi reali dopo rotazioni o sostituzioni.

Calcola il risparmio percentuale come 100 × (valore iniziale − valore nuovo) / valore iniziale, per grammi e tempo separatamente e solo se il denominatore è positivo. Confronta stime ottenute con lo stesso slicer e profilo. Se il pezzo è strutturale, proponi un confronto fisico alla stessa leva prima di considerare equivalente la soluzione alleggerita. Conserva solo la configurazione scelta nel progetto consegnato.
