# Accoppiamenti e scala

1. Individua quali superfici centrano, quali arrestano, quali trattengono e da dove si monta il pezzo. Un foro di passaggio può avere più gioco della guida. Mantieni due appoggi distanti se il problema è il beccheggio. Una clip che blocca la traslazione può lasciare libera la rotazione.
2. Usa la sezione locale. Per un'asta circolare di circonferenza 40 mm il diametro è circa 12,73 mm solo dove è stata misurata. Verifica minimo, massimo, ovalità, tratto libero e accesso laterale quando le estremità sono fisse. Se mancano dati, parametrizza e prova un intervallo. Una ganascia conica può migrare verso la sezione più sottile.
3. Per un accoppiamento centrato la differenza tra le dimensioni intere è il gioco totale. La metà è il gioco nominale per lato. Distingui limiti della quota intera e scostamento del centro. Con battuta da un lato usa la differenza intera sul lato libero. Per una catena di quote calcola gli estremi coerenti lungo ogni asse e nello stato chiuso. Evita di contare due volte lo stesso errore.
4. Definisci cosa significa funzionante. Per esempio, scorrimento senza forzare, nessuna uscita sotto torsione e oscillazione in punta entro un limite concordato. Una stima per piccoli angoli con guida rigida di lunghezza L e gioco totale g è g/L radianti di inclinazione da centro a battuta, oltre alla traslazione. Verifica anche il gioco angolare sull'altro asse e con gli altri moduli montati.

## Controllo ripetibile

Dalla radice della skill, per una sede da 10,40 mm e un maschio da 10,00 mm:

```sh
python scripts/check_fit.py 10.4 10 --scale 1.5 --maximum 0.25
python scripts/check_fit.py 10.4 10 --socket-error 0.1 --insert-error 0.1 --shift 0.15 --minimum 0
```

Entrambi devono segnalare un problema. Nel primo caso il gioco per lato passa da 0,20 a 0,30 mm. Per conservare 0,20 mm con maschio da 15,00 mm riprogetta la sede a 15,40 mm. Nel secondo caso il minimo locale arriva a −0,05 mm. Sono esempi aritmetici, non valori raccomandati.

Gli errori sono limiti assoluti sulle dimensioni intere dopo la stampa. Shift è il massimo disassamento. Minimo e massimo sono per lato. Senza limiti il risultato resta descrittivo. Usa quote finali e scala 1 se le parti vengono scalate diversamente. Ripeti per assi, sezioni e temperature rilevanti. Lo script non modella attrito, elasticità, arrotondamenti o tolleranze geometriche complesse.

## Provino e correzione

Riproduci orientamento, lunghezza di guida, primo strato, materiale, profilo, perimetri e condizione delle superfici. Se il rischio è la flessione conserva anche la leva reale nella prova di carico. Prova il nominale e due giochi adiacenti separati da una variazione distinguibile sulla macchina. Contrassegna i campioni lontano dal contatto. Registra inserimento, estrazione, gioco e danni dopo cicli dichiarati. Correggi localmente piede d'elefante e invito se il difetto è solo all'ingresso. Evita di dilatare tutta la sede per superare una bava. Ricontrolla ingombri, fori, spessori e profilo dopo ogni cambio scala.

## Un pulsante scorre, ma balla o si incastra

Prima di allargare la sede distingui scostamento imposto fra due assi, gioco indesiderato, oscillazione misurata alla punta ed escursione totale fra due estremi. Un quadro da 10 in una finestra da 10,4 ammette 0,2 mm per lato a zero gradi. Se sono stati misurati 0,3 mm dal centro, verifica dove e come, incluse flessione e quota stampata. Ridurre lo stelo può peggiorare il gioco. Se la guida è coassiale valuta una flangia che guidi il moto. Se è disassata, verifica entrambi gli assi prima di vincolarla.

Per una sezione quadrata piena a spigoli vivi ruotata nel piano di θ, la larghezza proiettata è lato × (|cos θ| + |sin θ|). Verifica contemporaneamente scostamento e torsione su stelo e flangia. Prova gli angoli intermedi, compresi eventuali massimi a 45° + k × 90°. Per esempio:

```sh
python scripts/check_fit.py 10.4 9.6 --shift 0.3 --square-angle 2 --minimum 0
python scripts/check_fit.py 13 12 --shift 0.3 --square-angle 2 --minimum 0
```

Entrambi hanno interferenza a 2° pur passando a 0°. L'opzione usa gradi e restituisce luci rispetto alla proiezione, non la superficie di appoggio. Con spigoli raccordati, inclinazioni fuori piano o cave discontinue misura le sezioni reali in CAD. Prova anche la fuga dopo aver aumentato il gioco. Non dedurre la ritenzione dalla sola larghezza proiettata.
