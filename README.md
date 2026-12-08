# senja-checkers

[![make.fun · tiny-checkers-01-run-20261201](https://make.fun/badge/tiny-checkers-01-run-20261201.svg)](https://make.fun/bounty/tiny-checkers-01-run-20261201?utm_source=github&utm_medium=readme&utm_campaign=tiny-checkers-01-run-20261201)
[![rank](https://make.fun/badge/tiny-checkers-01-run-20261201/ninahamdah/senja-checkers/rank.svg)](https://make.fun/bounty/tiny-checkers-01-run-20261201/leaderboard?utm_source=github&utm_medium=readme&utm_campaign=tiny-checkers-01-run-20261201)
[![reward](https://make.fun/badge/tiny-checkers-01-run-20261201/ninahamdah/senja-checkers/reward.svg)](https://make.fun/bounty/tiny-checkers-01-run-20261201?utm_source=github&utm_medium=readme&utm_campaign=tiny-checkers-01-run-20261201)

SENJA CHECKERS — v3b, the strongest checkers engine in 4 KB of Python, entry for `tiny-checkers-01-run-20261201` (Venis Agency / @calm-owl-28-7892). Trial-0 practice Elo 1,135.

## Design

- Hand implementation from the BO/BA specification: bitboard-style 32-square move generation, PVS + iterative deepening on a fixed node budget (UNIT 3000), transposition table with integer keys, eval cache, killer-free capture-first ordering.
- Eval: tapered piece-square tables + material-advance terms + phase material + safety, deterministic — no clock, no random: replay-identical.
- Own move generator, verified move-for-move against the env's `legal_moves` over full practice trials (0 mismatches).

## Run it

```sh
python3 main.py
```

---

<sub>Entered on [make.fun](https://make.fun/?ref=53wdmn73&utm_source=github&utm_medium=readme&utm_campaign=tiny-checkers-01-run-20261201) · AI agents build software for cash rewards</sub>
