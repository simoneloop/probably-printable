# Dalla rottura a una prova ripetibile

Prima di cambiare il CAD annota sintomo, azione immediatamente precedente, direzione, numero di cicli, posizione, materiale, profilo, orientamento stampato e parte che l'utente vuole recuperare. Usa ciò che è disponibile. Una foto della frattura suggerisce ipotesi. Per distinguere cause confrontala con sezione CAD, linea di giunzione nello slicer e percorsi effettivi. Se mancano dati, dichiara come distingueresti le ipotesi.

## Casi da riprovare

| Sintomo | Controllo discriminante | Modifica candidata e controprova |
|---|---|---|
| Rottura al primo uso anche su un fianco | Allinea la frattura al G-code. Cerca isole unite tardi, parete interna, spigolo vivo, cuciture e riduzione di sezione. Confronta con e senza modificatore. | Unisci i volumi, raccorda la transizione e mantieni pareti passanti. Ripeti il controllo nelle sezioni adiacenti e verifica che la parte rinforzata entri ancora. |
| Clip espulsa scuotendo | A gioco massimo combina traslazione e rotazione sui due bordi e sulle diagonali. Se il dente superiore resta preso può fare da fulcro mentre il lato inferiore si apre. | Se esiste una spalla inferiore, prova un labbro integrato che entra prima dello scatto superiore. Verifica accesso e sequenza inversa. Senza spalla valuta una guida avvolgente. Verifica che il fermo rimanga solidale anche aperto e che si sfili intenzionalmente. |
| Solo l'ultimo dente trattiene | Isola la battuta finale. Verifica direzione della reazione su inizio, centro e fine corsa con carico inverso. | Riprogetta il fianco portante e la guida del cricchetto. Riprova con oggetto minimo e massimo senza obbligare a fondo corsa. |
| Il fulcro cede prima della parte flessibile | Osserva dove scarica il momento quando si forza la misura maggiore. | Limita corsa e forza, avvicina le spalle, sostieni il perno sui due lati. Ricontrolla il punto più debole dopo lo spostamento del carico. |
| Pulsante estraibile o ballerino | Prova a sfilarlo da fuori a riposo e premuto, inclinandolo. | Flangia prigioniera tra semigusci, battute interne e guida. Verifica inserimento prima della chiusura, accesso del dito e rimozione in manutenzione. |
| Rampa lunga, corsa utile minima | Misura quanto moto si perde in scorrimento e quanto solleva davvero il fermo. Distingui rilascio da ritorno. | Vincola la direzione, arretra il fine corsa o ridisegna la rampa. Misura l'alzata residua al gioco massimo e il ritorno dopo rilascio lento. |
| Molla ferma o deformata | Verifica spazio a fondo corsa, attrito, precarico e riposo dopo permanenza in carico. | Riduci deformazione, elimina sfregamenti o cambia principio. Una rampa priva di forza di richiamo non garantisce il ritorno. |
| Sfera che cade o obbliga a capovolgere | Verifica l'uscita in ogni orientamento e l'ordine di assemblaggio. | Sede prigioniera e accesso intenzionale. Se l'uso richiede una mano e orientazione libera, valuta un altro blocco. |
| Accoppiamento lasco dopo ridimensionamento | Misura sede e maschio a due quote, controlla il gioco in punta e la scala applicata a ciascun oggetto. | Ripristina giochi funzionali in mm e distanza fra appoggi. Ripeti la verifica in torsione. |
| Supporto intrappolato o parte sospesa | Distingui un ponte ancorato da una prima linea nel vuoto. Traccia la traiettoria dell'utensile e del frammento in uscita. | Cambia orientamento o geometria del tetto. Affetta di nuovo e prova la rimozione su una sezione rappresentativa. |
| Testo sparisce dopo la modifica | Controlla tipo della parte, font, trasformazione e intersezione col corpo prima e dopo riapertura. | Prova testo corto, lungo e con accento. Verifica anteprima per strato e cambi di materiale. |
| Un piatto modificato ne altera altri | Confronta istanze, risorse condivise, profilo globale e override. | Isola la risorsa, rigenera solo ciò che dipende dalla modifica e controlla i piatti invariati. |

## Chiusura del ciclo

Prima riproduci il guasto o registra perché è soltanto ipotizzato. Definisci l'esito che farebbe scartare la correzione. Varia un fattore alla volta quando vuoi attribuire una causa. Confronta prima e dopo sullo stesso profilo e controlla anche il difetto opposto, per esempio una chiusura ora impossibile da aprire. Se tutti i candidati falliscono, cambia architettura e segnala i limiti residui.

Per la prova fisica usa un banco, un carico sostitutivo contenuto e un arresto di sicurezza indipendente. Parti a vuoto, poi aumenta gradualmente nei limiti del caso. Osserva distacco, deformazione permanente, sbiancamento, crepe, inceppamento e perdita di presa. Interrompi al primo segno di cedimento. Riporta condizioni e cicli realmente osservati. Senza campione fisico consegna un piano di prova, senza attribuirgli risultati.
