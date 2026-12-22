---
name: probably-printable
description: Progetta e verifica pezzi per stampa 3D a filamento (FDM/FFF) con SolidCraft via MCP. Usa per incastri, assiemi modulari, parti rotte, orientamento, supporti, stime di consumo, controlli del G-code e aggiornamenti di progetti 3MF multipiatto.
---

# Probably Printable

Usa SolidCraft via MCP per il CAD. Applica solo i punti pertinenti.

## 1. Meccanica

- Parti dal meccanismo più semplice che svolge la funzione.
- Segui le forze fino agli appoggi considerando gravità, torsione, flessione e strattoni.
- Verifica i giunti alla massima estensione. A parità di peso, una leva più lunga li sollecita di più.
- Tieni il carico principale lontano da linguette, dentini e piccoli perni.
- Orienta la chiusura perché il peso la mantenga in sede.
- Scarica il peso su battute e appoggi ampi.
- Varia gradualmente la sezione alla radice degli innesti.
- Raccorda gli spigoli interni dove si concentrano gli sforzi.
- Prova a sfilare il giunto e a farlo ruotare facendo leva da entrambi i lati.

## 2. Orientamento e supporti

- Scegli come appoggiare ogni pezzo sul piatto mentre lo disegni.
- Allinea gli sforzi principali al piano degli strati.
- Evita perni verticali caricati di traverso.
- Quando possibile, orienta clip e linguette perché flettano nel piano XY.
- Per tenere liberi fori, guide e cavità, valuta se il profilo in uso consente di stampare a ponte tra due appoggi.
- Preferisci smussi autoportanti e aperture accessibili. Le alette di supporto (*support fins*) restano sperimentali, solo su richiesta.
- Verifica subito gli ingombri sul piatto utile della stampante in uso.
- Considera la risposta del filamento in uso a urti e flessioni ripetute.

## 3. Resistenza e consumi

- Mantieni continui i perimetri lungo il pezzo e attraverso gli innesti.
- Aumenta le pareti dove il pezzo flette.
- Adatta il riempimento allo sforzo locale.
- Evita riempimenti elevati su tutto il modello.
- Controlla se i modificatori delle pareti interrompono i percorsi ai loro bordi.
- Se basta, modifica solo il riempimento per conservare i perimetri.
- Estendi il rinforzo oltre la zona critica e raccordalo gradualmente.
- Valuta il beneficio della modifica geometrica confrontando grammi e minuti a parità di profilo, orientamento, scala e copie. Misura a parte l’effetto del profilo.

## 4. Incastro e montaggio

- Preferisci innesti rapidi, intuitivi e senza attrezzi.
- Evita filettature stampate per gli smontaggi frequenti.
- Riduci i pezzi sciolti che si possono perdere.
- Integra i fermi e rendi prigionieri i cursori.
- Blocca lo sgancio accidentale con un ostacolo fisico.
- Evita chiusure affidate al solo attrito.
- Calibra il gioco per lato sui due assi con una prova sulla stampante reale.
- Ricalcola i giochi quando cambi scala. Ingrandendo entrambi i pezzi aumenti anche il gioco.
- Conserva gli accoppiamenti con i pezzi già stampati.

## 5. Modularità ed ergonomia

- Rendi ogni componente sostituibile singolarmente.
- Usa la stessa interfaccia sui moduli intercambiabili.
- Personalizza la lunghezza con tratti regolabili o modulari, limitando gli snodi.
- Controlla peso e bilanciamento dell’assieme in uso.
- Verifica la posizione naturale di mano e polso.
- Arrotonda l’impugnatura ed elimina gli spigoli che premono sulla mano.
- Valuta la presa nelle condizioni reali, anche in movimento, sul bagnato o con una mano.

## 6. Verifica e collaudo

- Uno slicing riuscito da solo non garantisce la stampabilità. Leggi anche gli avvisi.
- Controlla le sezioni critiche nel G-code del piatto, anche a pezzo disteso. Verifica che l’anteprima corrisponda all’ultima modifica. A stampa avviata dai precedenza al file inviato.
- Controlla primi strati, sbalzi e isole che si uniscono solo più in alto. Per ogni ponte verifica luce, direzione e strati sottostanti. Anche un tratto marcato “Bridge” può avere supporti sotto.
- Preferisci supporti esterni che si stacchino in un pezzo solo. Valuta «Solo dal piatto» per oggetto. Verifica nel G-code che gli sbalzi critici siano sostenuti e i passaggi interni liberi.
- Cerca interferenze lungo tutta la corsa nel CAD, inclusi montaggio e smontaggio.
- Simula sganci e cedimenti plausibili in più direzioni.
- Distingui la verifica degli ingombri da quella della resistenza.
- Se il risultato è incerto, prepara il provino più piccolo che riproduce il problema.
- Prima di correggere una rottura, esamina la frattura e confrontala con i percorsi di stampa.
- Distingui i controlli digitali dal collaudo fisico. Dichiara le prove ancora necessarie.

## 7. Progetto e consegna

- Mantieni un solo 3MF multipiatto per prodotto. Dai nomi chiari e stabili al file, ai piatti e ai pezzi.
- Aggiorna solo il piatto richiesto. Verifica prima di sostituire il file, senza copie numerate. Rimuovi i tuoi file temporanei.
- Salva orientamento, filamento e parametri nel 3MF. In Bambu Studio verifica che le differenze dal profilo siano registrate in `different_settings_to_system`. Se si perdono, salvale sugli oggetti interessati e riprova.
- Riapri il 3MF come progetto nello slicer di destinazione e rifai lo slicing. Verifica pareti, tipo e densità del riempimento, strati pieni e supporti per piatto e oggetto. Dopo uno spostamento ricontrolla fori e guide.
- Conserva il CAD modificabile e l’assieme STEP nella cartella dei sorgenti.
- Ricava le immagini tecniche dal CAD reale.
- Per i testi personalizzabili, riapri, modifica e verifica che la scritta resti visibile nello slicing.
- Indica per piatto quali pezzi ristampare, in che quantità e quali riutilizzare.

## 8. Metodo di lavoro

- Privilegia soluzioni pratiche e immediate.
- Usa la stampante e il filamento indicati dall’utente o dal suo profilo.
- Evita acquisti di ferramenta e componenti extra quando possibile.
- Per grammi, metri e tempi di ogni piatto dai priorità all’anteprima o al suo G-code. [Confronta i due G-code](scripts/check_consumption.py) se hai anche uno slicing di prova. Se disponi solo della stima da riga di comando, dichiaralo.
- Riduci al minimo pulizia e rifiniture.
- Mostra come funziona e si monta il modello prima della stampa.
- Limita la ristampa ai pezzi che devono cambiare.
- Cerca i difetti prima della consegna, correggili e ripeti la prova.
- Se una proposta dell’utente ha un difetto meccanico concreto, spiega il rischio e proponi una correzione.
- Conserva quote e impostazioni già collaudate dall’utente. Quando provi una modifica, cambia una variabile alla volta.
