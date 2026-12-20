# SolidCraft via MCP

## Sessione e sorgente

1. Scopri gli strumenti e i parametri della versione collegata. Controlla documenti aperti, stato di salvataggio, unità, selezioni e operazioni pendenti. Se manca la connessione, verifica processo e configurazione locale senza terminare sessioni o aprire servizi remoti. Distingui un server headless da un desktop. Non promettere visibilità nell'app se hai solo una sessione headless.
2. Associa ogni operazione al documento previsto. Per una prova usa una scheda dedicata con new_tab se disponibile. Evita il nuovo documento distruttivo e la chiusura forzata. Se più agenti usano lo stesso desktop, serializza i comandi e ricontrolla documento attivo e revisione prima di mutare, esportare o salvare.
3. Per modifiche ricostruisci i riferimenti dal sorgente, dai pezzi stampati e dalla configurazione del progetto. Leggi i comandi disponibili e il relativo schema prima di creare feature. Mantieni parametri nominati per quote guida, battute e giochi. Ricalcola a minimo, nominale e massimo se esiste un intervallo. Ripristina il valore scelto e verifica la rigenerazione.

## Verifiche geometriche

- Ispeziona cronologia, errori, funzioni soppresse, unità, numero di corpi, gusci chiusi, dimensioni principali e volume. Conta separatamente componenti, corpi portanti, modificatori e volumi negativi. I solidi destinati a lavorare come un pezzo richiedono un'unione valida. Due facce coincidenti possono lasciare solidi separati.
- Definisci assi d'uso e di stampa, lato di inserimento e direzione del carico. Inserisci ingombri di oggetti esterni, dita e utensili in una configurazione di prova esclusa dall'esportazione. Controlla il percorso completo di montaggio e smontaggio. Campiona estremi, cambi di contatto, posizioni intermedie e punti di minima luce. Infittisci o usa inviluppi dove una collisione può avvenire tra campioni. Distingui compenetrazione rigida, battuta e deformazione richiesta.
- Per una replica misura sezioni omologhe rispetto agli stessi riferimenti. Confronta profili e centri dei fori a più altezze, spalle, raggi e distanza fra appoggi. Due fori traslati possono lasciare volume e ingombro identici. Se il profilo cambia per raccordare un innesto, accerta che il pezzo esistente abbia spazio.
- Confronta CAD ed esportazione applicando le trasformazioni di istanza nel verso corretto. Controlla scala, volume, chiusura, spigoli non manifold, normali e dettagli sottili. Giustifica gli scarti con tolleranza di tessellazione e quota funzionale più piccola. Un controllo volumetrico da solo non certifica la corrispondenza.
- Per una richiesta visiva produci viste dal modello effettivo. Mostra chiuso, aperto, esploso o sezione in base al dubbio. Per una vista lungo Y specifica da quale verso guardi e l'asse verticale. Distingui una vista tecnica da una copertina illustrativa.

## Prove senza alterare il sorgente

Se la sessione espone `batch` con `dry_run: true`, esegui costruzione, pose e misure nella stessa prova. Controlla successo delle singole azioni e ripristino effettivo con `rolled_back`. Non inserire esportazione o salvataggio nel dry run. Se `inspect.interference` segnala coppie non controllate, risultati troncati o limiti numerici, riduci il gruppo, ripeti e rendi conto delle coppie mancanti. Una lista vuota è significativa solo se sono stati verificati i corpi previsti. In alternativa sottrai temporaneamente l'ingombro e misura il volume perso. L'assenza di volume comune può indicare sia luce sia contatto a zero. Per distinguerli misura la distanza o seziona.

## Salvataggio

Usa i percorsi autorizzati dalla sessione MCP corrente. Possono cambiare fra agenti. Se necessario salva nella sua area consentita, verifica il file e copialo nella destinazione richiesta entro i permessi. Se la scheda punta alla copia temporanea, comunicalo e non cancellarne il file mentre è in uso. Per una ricostruzione dalla cronologia riapri e confronta funzioni, quote e geometria con la sessione MCP. Se un'operazione non è disponibile, indica esattamente il controllo alternativo e il limite. Una simulazione geometrica non misura attrito, fatica o portata.
