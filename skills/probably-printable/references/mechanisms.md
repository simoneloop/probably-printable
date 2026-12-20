# Giunti, incastri a scatto e ritorno elastico

Prima di modellare individua cosa deve scorrere o ruotare, cosa deve restare solidale, come si monta il dispositivo e quali azioni possono sbloccarlo involontariamente. Conserva gli attacchi stampati finché sono compatibili con il nuovo percorso del carico. Per le reazioni alle battute vedi [Strutture](structures.md).

## Scegliere il principio di chiusura

Orienta il sistema perché nella posizione normale il peso favorisca la chiusura e porti il corpo contro una battuta ampia. Confronta anche il componente ribaltato. Traccia cosa accadrebbe rimuovendo idealmente il fermo. Se il carico apre la sede o grava soprattutto su un dentino, su una linguetta elastica o su un piccolo perno, ridistribuiscilo su spalle e guide. Al fermo lascia la ritenzione. Se il verso di carico cambia, prevedi ritenzione positiva anche a peso nullo, sotto inversione e scuotimento. Controlla come si smonta senza lasciare cadere la parte sostenuta.

| Esigenza | Soluzione da valutare | Controllo decisivo |
|---|---|---|
| Innesto rapido laterale su asta con estremità ingombranti | Sede aperta con invito e labbro elastico | Prova diametri estremi, direzione di fuga, rotazione e scorrimento assiale. Una gola che trattiene radialmente può scorrere lungo l'asta |
| Giunto modulare lungo, soggetto a flessione | Sovrapposizione guidata, manicotto con battute distanziate e fermo trattenuto | Inverti il momento e prova ad aprire dal bordo opposto. Verifica che il manicotto possa raggiungere la sede senza smontare i terminali |
| Cerniera portante | Fulcro supportato da entrambe le parti e battuta ampia in apertura | Il momento in uso deve arrivare alle battute. Controlla flessione del perno, apertura delle guance ed estrazione assiale |
| Regolazione a scatti | Denti con fianco di arresto e cricchetto guidato | Prova primo dente, intermedi e ultimo senza contare sul fine corsa. Il contatto sul fianco può generare una componente di sollevamento |
| Sblocco con una mano | Pulsante prigioniero a pressione e richiamo guidato | Prova azionamento fuori centro, ritorno in ogni orientamento e impossibilità di uscita dalla mascherina |

Usa attrito o gravità come elementi funzionali solo se l'intero intervallo d'uso lo consente. Per un fermo a gravità, verifica inclinazioni e accelerazioni che liberano il fermo. Per un serraggio ad attrito misura la tenuta nelle condizioni di superficie previste, inclusi bagnato e usura quando pertinenti. Se serve un arresto positivo, cerca una spalla geometrica.

## Verificare in SolidCraft

1. Assegna un corpo identificabile a ogni parte mobile. Definisci origine, asse e verso di ciascun moto, arresti, limiti di corsa e presa delle dita. Registra le quote funzionali a riposo e agli estremi. Per un giunto stampato già assemblato controlla anche primo strato, distacco fra parti e possibilità di liberarle.
2. Costruisci le pose di ingresso, primo contatto, massima interferenza, innesto completo, servizio sotto carico, sblocco e uscita. Per denti ripetuti verifica ogni posizione distinta di arresto. Campiona più finemente vicino a spigoli, rampe e inversioni. Se disponibile usa il volume spazzato. Poche pose libere non escludono collisioni tra i campioni.
3. Esegui le trasformazioni su copie temporanee o in modalità di prova se disponibile. Misura il minimo gioco e l'eventuale volume comune fra corpi rigidi. Nelle clip, quantifica lo spostamento necessario per eliminare l'interferenza lungo la direzione di flessione ammessa. Controlla lo spazio dietro la linguetta per tutta la corsa. Una sovrapposizione CAD intenzionale richiede una verifica elastica separata.
4. Prova anche combinazioni sfavorevoli di tolleranze. In montaggio usa maschio massimo e sede minima. In ritenzione usa dente minimo, gioco massimo e componenti spinti verso il lato libero. Conta ogni scostamento una volta. Controlla il residuo d'aggancio lungo la direzione reale di sgancio. Se le tolleranze sono ignote, dichiara le ipotesi e proponi un provino locale.
5. Applica le azioni inverse come verifica geometrica. Cerca una sequenza di traslazione, rotazione, apertura a leva e sfilamento che aggiri il fermo senza premere il comando. Verifica anche che il percorso intenzionale di rimozione sia praticabile senza utensili o parti sciolte se così richiesto. Documenta pose, gioco minimo, sovrapposizione utile, eventuale via di fuga e limite della verifica.

## Dimensionare una linguetta o una molla a lamina

Per un fermo a due linguette simmetriche distingui primo inserimento, scatto di servizio e battuta contro l'estrazione. Per ogni strozzatura confronta la larghezza esterna dei denti con la luce della finestra. Sottrai la chiusura totale richiesta dalla fessura fra le linguette alla stessa sezione. Ripeti agli estremi di tolleranza. Verifica anche collisioni fra le linguette deformate e materiale di supporto rimasto nella guida. Un modello che permette ai due rami di attraversarsi può simulare un montaggio impossibile. Se il margine è confrontabile con l'errore dimensionale, prova la sola coppia guida e cursore prima di replicarla.

Per una lamina rettilinea snella incastrata a un estremo, piena, omogenea, a sezione rettangolare costante, con piccole deformazioni elastiche e spinta trasversale all'estremo libero, usa il modello seguente. E è il modulo efficace nella direzione di lavoro in N/mm². L è la lunghezza libera fino al contatto, b la larghezza e t lo spessore lungo la flessione. Espressi in mm, includono la geometria realmente stampabile. Indica con y lo spostamento trasversale rispetto alla forma scarica.

| Grandezza | Stima nominale |
|---|---|
| Rigidezza | k = E b t³ / (4 L³) in N/mm |
| Reazione elastica | F = k y in N |
| Deformazione unitaria massima alla radice | ε = 1,5 t y / L² |
| Tensione nominale nel campo lineare | σ = E ε in MPa |
| Lunghezza minima teorica con ε limite noto | L ≥ √(1,5 t y / ε limite), deformazione in frazione |

Riferimenti per la trave e il progetto di scatto: [MIT, rigidezza della mensola](https://ocw.mit.edu/courses/6-152j-micro-nano-processing-technology-fall-2005/4e555db93fbd2b7473f14100fbaadcc8_lecture13.pdf#page=19) e [BASF, Snap-Fit Design Manual, figura III-3](https://productdesignonline.com/wp-content/uploads/2019/08/Snap-Fit-Design-Manual.pdf#page=9). I dati ammissibili per stampaggio a iniezione non si trasferiscono direttamente alla stampa a filamento.

**Esempio.** E ipotetico = 1.800 MPa, L = 30 mm, b = 8 mm e y = 1,2 mm. Con t = 1,8 mm si ottengono k ≈ 0,778 N/mm, F ≈ 0,93 N e ε = 0,36%. Aumentando t a 2,4 mm, F sale a 2,21 N ed ε a 0,48%. A corsa imposta ispessire la parte flessibile può peggiorare la deformazione alla radice. Allunga la zona flessibile, riduci la corsa richiesta o cambia la geometria. Nel modello ideale aumentare b alza la forza a parità di deformazione.

- Ricava y dalla massima deviazione durante montaggio, utilizzo o rilascio, includendo precarico e tolleranze. Per due bracci simmetrici verifica anche l'inserimento disassato che carica soprattutto un lato. Evita di dimezzare automaticamente la corsa.
- La reazione trasversale F differisce dalla forza al dito, che dipende da rampa, leva, attrito e vincoli. Verifica separatamente forza di inserimento, tenuta e sblocco. Scegli un invito progressivo e un fianco che non espella il dente sotto carico. Usa un arresto rigido per la sovracorsa.
- Raccorda la radice e porta perimetri continui dalla base al tratto flessibile. Mantieni libero il volume di flessione. Evita incavi, cuciture concentrate e cambi di riempimento nel tratto più sollecitato. Controlla che il profilo estruda effettivamente i tratti sottili.
- Confronta ε con un limite ripetibile misurato su [materiale e orientamento pertinenti](materials.md) per durata, temperatura e cicli previsti. L'allungamento a rottura non è un limite elastico. Per grandi rotazioni, pareti di ancoraggio flessibili, sezioni variabili, serpentine, anelli o molle elicoidali misura una curva forza-corsa sul provino oppure usa un modello validato per quella forma.

## Pulsante prigioniero e prova di ritorno

1. Trattieni una flangia fra i gusci con appoggi interni. Controlla che alla massima inclinazione non attraversi la finestra, che resti accessibile e che sia montabile con i gusci aperti. Se usi spine interne di centraggio, prevedi separatamente cosa tiene chiusi i gusci.
2. Guida il pulsante lungo il solo asse di pressione con appoggi distanziati. Calcola lo spostamento effettivo del fermo dopo il gioco morto e la corsa persa in traslazioni laterali. Una battuta limita la corsa. Il ritorno richiede una forza disponibile lungo tutto il percorso.
3. A pressione massima il fermo deve liberare il dente più alto con margine. A riposo deve restare innestato anche col gioco peggiore. Dimensiona la battuta oltre il disimpegno e prima della flessione eccessiva. Se manca spazio fra questi due limiti, cambia rapporto di leva, corsa o posizione della guida.
4. Confronta la forza minima di ritorno con gli attriti e le altre resistenze riportate sullo stesso asse, anche vicino al riposo. Nell'esempio con t = 1,8 mm, precarico 0,3 mm e corsa aggiuntiva 0,9 mm, il richiamo nominale va da 0,23 a 0,93 N. Una resistenza di 0,30 N può impedire il rientro completo. Ripeti il controllo dopo permanenza in chiusura per verificare il rilassamento.
5. Per la prova fisica proponi di stampare il solo gruppo funzionale comprendendo guida, radice, battuta e controparte reali. Confronta centrato e fuori asse, lento e rapido, diritto e capovolto. Registra corsa, ritorno completo, tenuta a riposo, scorrimento sotto carico e deriva al numero di cicli concordato. Se il meccanismo si impunta, individua il contatto prima di aumentare la forza della molla. Dichiara quali prove fisiche restano da eseguire.
