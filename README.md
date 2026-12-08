# SENJA CHECKERS

The strongest checkers engine in 4 KB of Python — entry for
`tiny-checkers-01-run-20261201` (Venis Agency / @calm-owl-28-7892).

## Design

- Alpha-beta with capture quiescence, iterative deepening on a fixed
  node budget (10,000 nodes/move, max depth 12) — no clock, no random:
  fully deterministic, replay-identical.
- Transposition table (exact/lower/upper bounds) + capture-first move
  ordering with crowning bonus.
- Eval: material (man 100, king 300) + man advancement (+6/rank) +
  king centre bonus + endgame material taper.
- Own move generator, verified move-for-move against the env's
  `legal_moves` over a full 24-game practice trial (0 mismatches).

## Files

- `main.py` — the whole engine (3,357 bytes).
- `LICENSE` — MIT.
