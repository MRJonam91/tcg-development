---
name: tcg-development
description: Usala per progettare un trading card game originale, sviluppare set e motore di regole, analizzare formati e matchup di mazzi, calcolare pescate e mulligan o bilanciare carte di un TCG.
---

# TCG Development

Prima di creare carte, fissa obiettivo della partita, turno, risorse, zone, scambi di priorità, accesso alle informazioni, limiti del mazzo e formato. Distingui lo sviluppo di un gioco originale dall'analisi di un TCG esistente. Per quello esistente usa riferimenti ufficiali aggiornati per regole, formato, nomi e legalità.

| Modalità | Consegna |
| --- | --- |
| Sistema di regole | Flusso di turno, zone visibili, precedenze, esempi verificabili e casi limite |
| Set originale | Ruoli da coprire, curva costi, archetipi, contromisure, schede versionate e mazzi di prova |
| Consistenza del mazzo | Evento di pesca definito, input, probabilità condizionata alle regole e assunzioni |
| Bilanciamento e motore | Matrice di matchup con numeri grezzi, casi riproducibili, causa ipotizzata e prossima prova |

1. Definisci id stabile, versione, costo, tipo, timing, bersaglio ed effetto. Prova eccezioni prima di aumentare il set. Risolvi simultaneità, bersagli non più validi, finestre di risposta, sostituzioni e loop con esempi di stato iniziale, azione ed esito.
2. Distingui carta vista, carta giocabile, combo disponibile e partita vinta. Raggruppa copie equivalenti soltanto per l'evento definito. Con mano uniforme senza reinserimento usa [draw_odds.py](scripts/draw_odds.py) con dimensione mazzo, copie utili, pescate e soglia opzionale `--minimum`. Per mulligan, ricerca nel mazzo o combinazioni fra gruppi leggine le regole e modella la sequenza applicabile.
3. Versiona liste e regole. Registra numero di partite, vittorie, pareggi, primo giocatore, pilota, mulligan, durata e causa della vittoria. Alterna iniziativa e piloti quando possibile. Varia i matchup e tieni fisso il resto quando confronti due versioni di una carta.
4. Dai al verdetto la portata del test. Una carta consistente può avere costi di gioco o contromisure che ne riducono l'impatto. Per un TCG originale usa testi, nomi, illustrazioni e identità propri. Per un companion verifica fonti, data del formato e permessi per i materiali distribuiti.

Per probabilità, registri e schema di una carta leggi [Consistenza e matchup](references/consistency-and-matchups.md).
