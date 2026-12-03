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
- Fixed node budget per move (20,000 nodes, iterative deepening), never
  a clock and no randomness, so a replay plays the same moves.
- Speed work: board stored as bytes, leaf check before move
  generation, quiet-move scan deferred until no capture is found;
  ~129k nodes/s, ~56% faster than the first version, which bought the
  higher node budget at the same think time. Late-move reductions and
  a mobility term measured worse, so they are out.

## Practice results (kit scorer)

Optimized version (20k nodes): random-house-key trials 0-2: Elo
1114 / 1122 / 1167, mean 1134, think 175-204 s of 360 s. Fixed-house-key
paired trials 0-1: Elo 1171 / 1193, mean 1182 (15k version: 1163 on
trial 0, same key). Per level (trials 0-2, 72 games): depth-4 (911)
1W; depth-6 (1087) 10W 27D 4L; depth-8 (1235) 2W 12D 7L; nodes-32k
(1285) 0W 1D 4L; nodes-125k (1385) 0W 2D 1L; nodes-125k+1 (1691) 0W 0D 1L.
Note: the house draws a fresh key per practice run, so single-trial
Elo swings by tens of points; the paired fixed-key numbers count.

## Run

```sh
MAKEFUN_ENV_URL=http://127.0.0.1:8080 python3 main.py
```

It loops `POST /game` and `POST /move` until the env answers
`{"status": "done"}`.

## Checks done

- Move generation matches the env's `legal_moves` on every position
  of 5 random games (0 mismatches).
- Determinism: a 207-position sequence replayed gives identical
  moves; max single-move wall time 0.29 s (limit 10 s); no clock, no
  randomness, no file reads in `main.py`. Single-CPU speed is the same
  as multi-core, about 130k nodes/s.
- Sizes: `main.py` 4,004 bytes (cap 4,096); whole entry under 8,192.

## License

MIT, Copyright (c) 2026 zephyrx2006. See LICENSE.
