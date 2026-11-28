# TCG Development

Progetta trading card game originali, sistemi di regole, set e mazzi di riferimento. La skill fa emergere le ambiguità di timing e usa playtest riproducibili per valutare archetipi e contromisure.

- Schede carta versionate con timing, bersagli ed effetti.
- Matrice di matchup con liste, iniziativa, piloti e conteggi grezzi.
- Probabilità esatte di pesca uniforme senza reinserimento, per una o più carte bersaglio.

## Installa la skill

Installa in Codex con GitHub CLI.

```sh
gh skill install MRJonam91/tcg-development tcg-development --agent codex --scope user
```

Poi invoca `$tcg-development` in Codex. Per Claude Code o Gemini CLI, usa rispettivamente `--agent claude-code` o `--agent gemini-cli`. Puoi anche copiare la cartella della skill nella directory supportata dal tuo ambiente. In ChatGPT o in un'altra chat puoi fornire il file `SKILL.md` insieme ai riferimenti pertinenti. [Specifica Agent Skills](https://agentskills.io/specification) · [Istruzioni della skill](skills/tcg-development/SKILL.md)

## Esempio

> Per il mio TCG originale definisci risorse, zone e priorità. Poi proponi due mazzi di prova e calcola quante volte una mano da sette vede almeno una delle otto carte equivalenti in un mazzo da 60.

## Prova locale

```sh
python skills/tcg-development/scripts/draw_odds.py 60 8 7
```

La probabilità di vedere almeno una delle otto carte è circa 65,36% prima del mulligan. Serve Python 3.8 o successivo. I test si eseguono con `python -B -m unittest discover -s tests -v`.

## Licenza e progetti collegati

[MIT](LICENSE)

[Founder Lab](https://github.com/MRJonam91/founder-lab) · [Day Trading Lab](https://github.com/MRJonam91/day-trading-lab) · [Board Game Development](https://github.com/MRJonam91/board-game-development) · [Digital Game Development](https://github.com/MRJonam91/digital-game-development)

Sostieni il progetto su [GitHub Sponsors](https://github.com/sponsors/MRJonam91), [Ko-fi](https://ko-fi.com/mrjonam), [Buy Me a Coffee](https://buymeacoffee.com/mrjonam) o [PayPal](https://paypal.me/manorollo).
