---
name: probably-printable
description: Progetta parti e assiemi per stampa 3D a filamento FDM o FFF tramite SolidCraft MCP. Usa per CAD stampabile, incastri, meccanismi, rotture, supporti, orientamento, ottimizzazione e verifica dei percorsi o aggiornamenti di progetti 3MF multipiatto. Also for filament printing, snap fits, mechanical failures and slicer checks.
---

# Probably Printable

Rispondi nella lingua dell'utente. Rispetta la fase richiesta. Per una discussione o uno schizzo fermati al confronto. Se è richiesta la realizzazione, costruisci e verifica. Per una modifica conserva quanto già funziona.

## Prima di decidere

- Identifica obiettivo, verso d'uso e gravità, ingombri, presa, carichi, cicli, ambiente, accesso, montaggio, pezzi da riutilizzare e strumenti disponibili. Cerca prima nelle prove e nei file del progetto. Distingui misure, quote derivate e ipotesi. Le foto senza scala documentano la forma. Chiedi solo dati mancanti decisivi.
- Ricava dal profilo o dall'utente stampante, volume utile, zone escluse, ugello, materiale, piano e slicer. Non fissare una marca o una taglia. Se mancano dati, procedi col CAD parametrico dove possibile e specifica quali verifiche restano sospese.
- Fissa criteri osservabili prima di modellare. Per esempio montaggio laterale senza smontare estremità, fermo prigioniero che regge una rotazione inversa e giunto che si rimuove a mano. Se il requisito è semplicità, privilegia pochi gesti, componenti trattenuti e ferramenta effettivamente disponibile. Valuta il monopezzo in base a giochi, orientamento e accessibilità.
- Per un guasto leggi subito [Diagnosi e controprove](references/failure-analysis.md). Registra il caso che fallisce, l'alternativa e la prova che li distingue. Riproduci la condizione prima di proporre altre varianti.

## Guide da usare nel lavoro

Leggi le guide pertinenti prima della rispettiva operazione. Combinale quando i vincoli si influenzano.

| Operazione | Procedura |
|---|---|
| Costruire, modificare o mostrare il modello reale | [SolidCraft tramite MCP](references/solidcraft.md). Proteggi il documento attivo e verifica il sorgente. |
| Selezionare materiale, stimare deformazioni o durata | [Materiali](references/materials.md) e [carichi e rinforzi](references/structures.md). Segui il carico fino ai vincoli anche a leva massima. |
| Accoppiare, replicare o scalare pezzi | [Tolleranze](references/tolerances.md). Misura entrambi gli assi, i giochi estremi e le sezioni funzionali. Usa `scripts/check_fit.py` dove applicabile. |
| Clip, cerniere, molle, pulsanti e chiusure | [Meccanismi](references/mechanisms.md) insieme a tolleranze, materiali e carichi. Controlla corsa completa, rotazione, rilascio, ritorno e possibili uscite. |
| Preparare una parte per la stampa | [Orientamento e consumi](references/orientation.md) e [supporti](references/supports.md). Le support fins sono sperimentali e disattivate salvo richiesta. |
| Creare o aggiornare file, piatti o scritte | [Gestione progetto](references/projects.md). Un solo 3MF per prodotto, nome significativo e stabile, piatti nominati, sorgenti separati. Aggiorna solo ciò che serve, niente versioni numerate salvo richiesta. |
| Affettare o verificare una stampa | [Slicing](references/slicing.md) e, per sezioni strutturali o rotture, [continuità dei percorsi](references/paths.md). Verifica radici e confini dei modificatori in sezioni distinte. Cerca isole, pareti interne, supporti e avvisi anche nell'archivio. |

I comandi Python sono relativi alla cartella di questa skill. I controlli specifici di uno slicer valgono per i formati descritti. Se incompatibili esegui verifiche equivalenti con lo slicer effettivo, registra i limiti e non interpretare dati assenti come esito positivo.

## Quando fermarsi e cosa consegnare

1. Confronta obiettivi e misure effettive. Se trovi una collisione, una via di fuga, una parete interrotta o una modifica collaterale, correggi la causa e ripeti il controllo mirato insieme alle prove già superate che la modifica può invalidare. Se manca una misura o una prova fisica decisiva, indica il limite e proponi il campione più piccolo che riproduce davvero il problema.
2. Per un progetto pronto alla stampa riapri il candidato completo, verifica piatti e parametri effettivi e affetta prima di sostituire il master. Conserva l'originale in caso di fallimento. Pulisci solo gli intermedi creati da te. Non avviare stampe, invii o pubblicazioni senza richiesta.
3. Consegna collegamenti, modifiche, orientamento d'uso e di stampa, ordine di montaggio e smontaggio, esiti e avvisi. Quando utili riporta tempi, grammi e supporti per piatto. Distingui analisi dimensionale, simulazione CAD, verifica dei percorsi e prova al banco. Non dedurre portata, durata o presa reale dal solo slicing.
