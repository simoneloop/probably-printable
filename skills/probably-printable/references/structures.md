# Carichi, orientamento e diagnosi di rottura

Usa questa guida per parti portanti, rinforzi e riparazioni. Per molle e cinematismi consulta anche [Meccanismi](mechanisms.md). Per le proprietà da usare nei calcoli vedi [Materiali](materials.md).

## Ricostruire il percorso del carico

1. Orienta l'assieme come nell'uso. Distingui assi del pezzo, verticale rispetto alla gravità e asse Z di stampa. Mostra una vista con presa, vincoli e frecce. Fissa origine e riferimenti per confrontare le varianti.
2. Isola ogni corpo. Segna il baricentro, i punti di contatto, le distanze perpendicolari alle linee d'azione e le reazioni. Includi il peso dei moduli stessi. Una presa larga o una guida cedevole sposta il vincolo effettivo. Calcola i casi limite plausibili.
3. Esamina separatamente carico nominale, massima estensione, forza laterale o eccentrica, inversione, urto e montaggio forzato. Chiedi masse e frequenza d'uso solo se decisive. Se mancano dati, fornisci rapporti o scenari dichiarati. Evita moltiplicatori dinamici arbitrari.
4. Per ogni sezione critica disegna un taglio ideale. Quali pareti resistono a trazione? Quali superfici si separano? Cosa impedisce la rotazione se il primo contatto si apre? Controlla fori, spalle, raccordi, radici delle nervature e lato opposto al fermo.

## Stima riproducibile

Lavora in N, mm e MPa (N/mm²). Peso in N ≈ massa in kg × 9,81. Momento rispetto a un asse da somma dei contributi con segno, ognuno pari alla componente pertinente della forza per il braccio perpendicolare. In 3D usa il prodotto vettoriale posizione × forza e proietta sull'asse.

Per una mensola snella, omogenea, a sezione rettangolare piena costante, incastro rigido, piccola flessione elastica e forza trasversale F in punta, usa le seguenti grandezze in valore assoluto. L indica la luce libera, h l'altezza nella direzione di flessione, b la larghezza, E il modulo elastico pertinente.

| Quantità | Modello ideale |
|---|---|
| Momento alla radice | M = F L |
| Momento d'inerzia della sezione | I = b h³ / 12 |
| Tensione nominale massima di flessione | σ = M h / (2 I) |
| Freccia in punta | δ = F L³ / (3 E I) |

Fonti per il modello di trave elastica e i suoi limiti: [MIT, flessione e rigidezza della mensola, slide 19](https://ocw.mit.edu/courses/6-152j-micro-nano-processing-technology-fall-2005/4e555db93fbd2b7473f14100fbaadcc8_lecture13.pdf#page=19) e [Roylance, tensioni nelle travi](https://eng.libretexts.org/Bookshelves/Mechanical_Engineering/Mechanics_of_Materials_%28Roylance%29/04%3A_Bending/4.02%3A_Stresses_in_Beams).

**Esempio comparativo.** Assumi F = 4 N, b = 12 mm, h = 18 mm, E ipotetico = 1.700 MPa, I = 5.832 mm⁴. Trascura il peso proprio solo in questo confronto.

| L (mm) | M (N mm) | σ (MPa) | δ (mm) |
|---|---|---|---|
| 180 | 720 | 1,11 | 0,78 |
| 270 | 1.080 | 1,67 | 2,65 |

Allungare del 50% fa crescere la freccia di 3,375 volte a parità di sezione e carico. Se il momento da 1.080 N mm è equilibrato da una sola coppia con distanza perpendicolare di 20 mm, ogni forza della coppia vale 54 N. Considera a parte la risultante trasversale. Questa stima spiega perché un piccolo fermo può subire sforzi elevati.

Per una sezione cava rettangolare concentrica sottrai l'inerzia del vuoto a quella esterna. Non moltiplicare I per la percentuale di riempimento. Per percorsi discontinui, fori, materiale anisotropo, grandi deformazioni, giunti con gioco, torsione o instabilità usa un modello adatto o un provino. Non convertire queste stime in portata garantita. Controlla anche se la deformazione prevista consuma il gioco funzionale prima di un'eventuale rottura.

## Confrontare due strategie realizzabili

- Confronta almeno due orientamenti se la scelta cambia il percorso delle sollecitazioni. Se ne escludi uno per ingombro o supporti irraggiungibili, spiega il motivo. Per ciascuno registra direzione di trazione rispetto agli strati, lunghezza dei contorni continui, ponti, finitura degli accoppiamenti, stabilità sul piatto, massa e tempo dallo stesso slicer.
- Prima modifica la forma. Sposta materiale lontano dall'asse neutro dove serve a flessione. Amplia la zona di appoggio, allunga l'innesto o usa una nervatura raccordata che attraversi la zona critica e si esaurisca gradualmente. Verifica che il raccordo lasci spazio al pezzo accoppiato. Un irrigidimento può spostare la rottura subito oltre la sua estremità.
- Nel CAD richiedi intersezione volumetrica e fusione per un rinforzo integrale. Separa i corpi che devono muoversi. Nel taglio del modello cerca fessure, doppi contorni o superfici solo tangenti. Una mesh chiusa da sola non dimostra continuità del percorso estruso.
- In anteprima isola i perimetri e poi il riempimento. Esamina la prima sezione portante, gli strati prima e dopo l'unione e ogni cambio di modificatore. Segui i tratti estrusi attraverso la radice distinguendoli dagli spostamenti a vuoto. Cerca pareti che si richiudono su ciascun lato, isole unite da poche linee, ponti sul vuoto e cuciture concentrate vicino all'intaglio. Due isole iniziali sono compatibili con alcune geometrie. Valuta quanto materiale continuo trasmette davvero il carico.
- Confronta il profilo base e quello rinforzato. Se il modificatore interrompe i gusci, prova a mantenere uniformi i perimetri e variare solo la densità interna, oppure integra il rinforzo nel CAD. Riaffetta. Conserva il confronto su strati e coordinate omologhi. Se non hai accesso ai percorsi, registra il controllo come aperto.
- Scarta prima le alternative che violano vincoli meccanici o di montaggio. Fra le altre confronta massa totale inclusi supporti e scarti, tempo e operazioni manuali. Esprimi il risparmio percentuale come 100 × (valore iniziale − nuovo) / valore iniziale, con riferimento positivo e stessa quantità di pezzi.

## Dopo un cedimento

Prima di intervenire annota configurazione stampata, orientamento, filamento, punto di innesco visibile, direzione del movimento, durata e numero di cicli. Una foto suggerisce ipotesi da discriminare.

| Indizio | Verifica discriminante | Modifica candidata |
|---|---|---|
| Distacco lungo un piano di strato | Confronta piano della frattura, asse Z e qualità degli altri strati | Orienta diversamente o distribuisci il carico su più superfici. Controlla anche il processo |
| Rottura netta alla spalla in un pezzo piatto | Sovrapponi la frattura alla sezione e ai percorsi presso il cambio di larghezza | Allunga la transizione, raccorda e ripristina i contorni passanti |
| Foro ovalizzato o fulcro piegato | Cerca contatto su un solo bordo, gioco e distanza fra appoggi | Guida sui due lati, aumenta la superficie di appoggio e riduci lo sbalzo |
| Sfilamento senza frattura | Ripeti la rotazione dal lato non trattenuto e verifica il gioco massimo | Chiudi il percorso di fuga e separa guida, appoggio e fermo |
| Tenuta persa dopo ore o cicli | Distingui deriva sotto carico, calo della forza a corsa fissa e usura dei denti | Riduci il precarico permanente, aggiungi una battuta e prova il materiale nelle condizioni reali |

Ripeti la prova su banco con pezzo trattenuto e carichi progressivi, senza persone o animali sotto il carico. Definisci prima durata, cicli e limiti di freccia, gioco e deformazione residua in funzione dell'uso. Ferma la prova a crepe, sbiancamento anomalo, scatti o perdita di tenuta. Se possibile cambia una variabile per volta. Specifica separatamente ipotesi, controlli digitali e risultati effettivamente misurati.
