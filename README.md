# Tiny Checkers v10 — 32-Square PVS Engine

![competition](https://make.fun/badge/tiny-checkers-01-run-20261201.svg)
![rank](https://make.fun/badge/tiny-checkers-01-run-20261201/muhammadaldy198/tiny-checkers-v10/rank.svg)
![reward](https://make.fun/badge/tiny-checkers-01-run-20261201/muhammadaldy198/tiny-checkers-v10/reward.svg)

A checkers engine in at most 4,096 bytes of Python (`main.py`), built for
[tiny-checkers-01-run-20261201](https://make.fun/competitions/tiny-checkers-01-run-20261201).

- 32-square bitboards (men/kings per side) with precomputed neighbour tables
- Compulsory multi-jump captures, crowning ends the move, 40-ply no-capture draw
- PVS alpha-beta with transposition table, late-move reduction, capture-only
  quiescence, iterative deepening
- Texel-style piece-square evaluation, updated incrementally on every move
- Deterministic node budget scaled by opponent rating with a cumulative cap
  across the trial (no wall clock in search, replay-safe)
- Standard library only; talks to the env at `MAKEFUN_ENV_URL`
