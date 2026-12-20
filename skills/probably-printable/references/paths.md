# Continuità dei perimetri attraverso una giunzione

## Scegli la sezione prima di leggere i percorsi

1. Individua in CAD dove si trasmette lo sforzo, da che lato lavorano le fibre esterne in trazione e dove il profilo cambia bruscamente. Se il carico può invertirsi, verifica entrambi i lati. Per un giunto smontabile analizza la radice di ogni elemento separatamente. Le facce di contatto fra pezzi diversi devono restare separate.
2. Nell'anteprima dello slicer usa le coordinate macchina del piatto affettato. Considera rotazioni, traslazioni e istanze. Definisci una fascia corta a cavallo della radice, con estremi dentro il materiale su entrambi i lati della transizione. Limita la larghezza alla porzione portante della singola parte. Escludi altri oggetti e pareti vicine. Ripeti con finestre più strette per i due bordi caricati, evitando di conteggiare un ramo estraneo.
3. Verifica separatamente le due estremità di ogni modificatore lungo il percorso del carico, anche se la radice sembra perfetta. Trasforma i limiti in coordinate di stampa e posiziona una fascia a cavallo di ciascun confine che taglia la parte. Controlla anche la transizione in Z. Se la fascia include una cucitura, verifica il percorso e ripeti sul bordo opposto.
4. Identifica gli strati in cui la parete deve attraversare la fascia. Ispeziona quelli immediatamente prima, durante e dopo l'inizio di un raccordo, di un foro, di una nervatura o di un modificatore. Segui la sequenza di deposizione in anteprima. Due isole separate che si uniscono solo negli ultimi strati richiedono un controllo della sezione effettiva alla radice.
5. Usa la sonda seguente quando compatibile. Per percorsi obliqui, archi o formati diversi usa l'anteprima per seguire le singole linee fino a entrambi i lati. Se manca il G-code o l'anteprima, registra la verifica come incompleta.

## Sonda di sola lettura

Dalla cartella della skill, con Python 3.10+ e G-code testuale esportato da Bambu Studio, adatta le coordinate dell'esempio al modello.

    python scripts/check_paths.py plate.gcode --axis X --band 73 77 --span 127.5 135.2 --z 0.2 20

- Tutte le quote sono in millimetri. Qui il percorso deve partire da X minore di 73 e arrivare oltre 77, o viceversa, restando nella finestra Y da 127,5 a 135,2 durante il passaggio. Per --axis Y scambia i ruoli degli assi. --z seleziona le altezze nominali incluse, senza questo argomento si considerano tutti gli strati.
- Leggi il CSV per strato. outer_crossings e inner_crossings contano passaggi, anche di ritorno, del centro delle linee. Un anello può produrne più di uno. skipped_wall_moves indica archi di parete con E o segmenti con posizione iniziale o Z non idonea, su tutto lo strato. Anche uno zero in questa colonna richiede verifica visiva.
- Uscita 0 se ogni riga ha almeno un passaggio interno o esterno. Con `--require-outer` occorre un passaggio esterno in ogni strato selezionato. Uscita 1 se qualche strato non soddisfa il criterio scelto. Uscita 2 per errore di input o formato rilevato. Confronta anche con un controllo negativo spostando la finestra nel vuoto. Un conteggio positivo nel vuoto richiede di ricontrollare le coordinate.
- La sonda considera G1 con estrusione positiva, XYZ assolute G90, millimetri G21, estrusione relativa M83, parole separate da spazi e marcatori Bambu CHANGE_LAYER, Z_HEIGHT e FEATURE Inner wall o Outer wall. Un cambio di funzione, uno spostamento a vuoto, una retrazione, un arco G2/G3 o una pausa interrompono il conteggio. Dopo una pulizia WIPE può riprendere la stessa funzione in una nuova linea.
- Usa un singolo piatto, stampa per strato e un solo materiale. Escludi file binari, G-code con macro personalizzate, cambi di riferimento, percorsi a spirale o dispositivi con cinematica speciale. Il parser non interpreta il firmware e può ignorare varianti sintattiche. Non verifica che il file sia completo, l'adesione, la larghezza reale, l'estrusione effettiva o la resistenza.

## Decisione dopo il confronto

Un solo attraversamento interno può nascondere una parete esterna interrotta. Esamina separatamente i due conteggi e le cuciture. Dove compare un'anomalia, confronta anteprima con e senza il modificatore sospetto a parità di orientamento. Verifica discontinuità tra volumi, cambi di spessore, vuoti e inversioni contro pareti interne. Prova un raccordo o una sovrapposizione strutturale, oppure limita il modificatore alla densità. Affetta di nuovo con le stesse finestre, annota gli strati interessati e le differenze. Valida su un campione orientato come il pezzo finale prima di dichiarare risolto un cedimento.

## Caso riprodotto su un giunto rinforzato

Su un elemento lungo stampato in piano le due radici mostravano attraversamenti esterni su 100 strati su 100. Lo stesso risultato si osservava dopo aver imposto quattro pareti nei rinforzi locali lasciandone sette nel resto del corpo. La differenza era più lontana. Ai due confini interni dei modificatori, la variante con sole variazioni di densità aveva passaggi esterni su 100 strati su 100. Quella con numero di pareti diverso ne aveva zero su entrambi i confini. La seconda consumava circa 0,8 g in meno ma richiedeva quasi dieci minuti in più. Sono dati di un singolo profilo, senza prova di rottura. Il comportamento va verificato a ogni nuova geometria o versione dello slicer.

Per ripetere il confronto su un altro pezzo usa due candidati temporanei uguali salvo il parametro sospetto. Per ciascuna radice, limite del modificatore e zona vuota di controllo, annota intervallo di strati, fascia XY, attraversamenti interni ed esterni, movimenti saltati e peso/tempo. Se l'anomalia segue il confine del modificatore spostandolo, rivedi prima quella suddivisione. Se resta ferma, controlla mesh, spigoli e cucitura.
