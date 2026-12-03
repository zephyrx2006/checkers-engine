[![make.fun · tiny-checkers-01-run-20261201](https://make.fun/badge/tiny-checkers-01-run-20261201.svg)](https://make.fun/bounty/tiny-checkers-01-run-20261201?utm_source=github&utm_medium=readme&utm_campaign=tiny-checkers-01-run-20261201)
[![rank](https://make.fun/badge/tiny-checkers-01-run-20261201/zephyrx2006/checkers-engine/rank.svg)](https://make.fun/bounty/tiny-checkers-01-run-20261201/leaderboard?utm_source=github&utm_medium=readme&utm_campaign=tiny-checkers-01-run-20261201)
[![reward](https://make.fun/badge/tiny-checkers-01-run-20261201/zephyrx2006/checkers-engine/reward.svg)](https://make.fun/bounty/tiny-checkers-01-run-20261201?utm_source=github&utm_medium=readme&utm_campaign=tiny-checkers-01-run-20261201)

# Tiny Checkers Engine

A checkers (English draughts) engine in a single 4,096-byte `main.py`,
standard library only. It plays the [make.fun](https://make.fun/bounty/tiny-checkers-01-run-20261201) gauntlet through the env at `MAKEFUN_ENV_URL`.

## How it works

- 32-square board, precomputed step/jump tables; captures compulsory,
  multi-jumps, crowning ends the move, no-move loses.
- Negamax alpha-beta with principal variation search, a transposition
  table (kept across moves), killer-move ordering, and a capture-only
  quiescence search so a leaf never has a forced capture pending.
- Evaluation: man 100, king 200, plus piece-square terms (advancement,
  back-rank guard, centre).
- Fixed node budget per move (15,000 nodes, iterative deepening), never
  a clock and no randomness, so a replay plays the same moves.

## Practice results (kit scorer)

Submitted version (15k nodes + killers + PVS): trial-0 Elo 1118,
trial-1 Elo 1118, mean 1118, think 203-207 s of 360 s.
Per level (trials 0-1, 48 games): depth-6 (1087) 8W 24D 5L;
depth-8 (1235) 0W 3D 2L; nodes-32k (1285) 0W 4D 2L.

## Run

```sh
MAKEFUN_ENV_URL=http://127.0.0.1:8080 python3 main.py
```

It loops `POST /game` and `POST /move` until the env answers
`{"status": "done"}`.

## Checks done

- Move generation matches the env's `legal_moves` on every position
  of 5 random games (0 mismatches).
- Determinism: a 40-position sequence replayed from a fresh process
  state gives identical moves; max single-move wall time 0.28 s
  (limit 10 s); no clock, no randomness, no file reads in `main.py`.
- Sizes: `main.py` 4,057 bytes (cap 4,096).

## License

MIT, Copyright (c) 2026 zephyrx2006. See LICENSE.
