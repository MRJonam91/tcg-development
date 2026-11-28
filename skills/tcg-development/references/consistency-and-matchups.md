# Consistenza e matchup

## Eventi di pesca

Esegui con Python 3.8+ dalla cartella della skill.

```sh
python scripts/draw_odds.py 60 8 7
python scripts/draw_odds.py 60 8 7 --minimum 2
```

Con 8 bersagli su 60 e 7 pescate uniformi senza reinserimento, il primo comando calcola circa 65,36% per almeno un bersaglio. Il secondo usa la soglia di due. La probabilità esatta è la coda della distribuzione ipergeometrica. L'output contiene frazione esatta e decimale. Per il caso «almeno uno» si può calcolare anche a mano con `1 - C(N-K, n) / C(N, n)`, intendendo il termine di mancata pesca come zero quando `n > N-K`.

Un mulligan richiede la politica di tenuta, il momento in cui si rimettono le carte e la procedura di mescolamento. Le carte da vedere entro un turno dipendono anche da chi inizia. Per «A e B» con gruppi sovrapposti puoi enumerare categorie disgiunte o simulare le regole effettive con seed esplicito e confrontare il simulatore con casi esatti piccoli.

## Registro di matchup

Usa una riga per partita con `rules_version`, `deck_a`, `deck_b`, `pilot_a`, `pilot_b`, `first`, `mulligan`, `result`, `turns` e nota della svolta. Se il campione è mirato a un loop o a un bersaglio ambiguo, salva anche lo stato precedente alla scelta. Per una matrice, riporta `vittorie/pareggi/sconfitte` e `n` per cella. Riporta la politica adottata per pareggi, concessioni e partite interrotte prima di confrontare percentuali.

## Revisione di un set

Per ciascuno slot annota il ruolo nel formato, la risorsa richiesta, il turno in cui entra in gioco, quale risposta concede e quali altri effetti abilita. Usa carte campione con ID e testo di regola versionati. Verifica che i mazzi di riferimento coprano archetipi e contromisure prima di ampliare il set. Per effetti digitali, prova replay, ordine di risoluzione e visibilità di ciascuna zona per ciascun giocatore.
