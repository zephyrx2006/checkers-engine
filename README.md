# Tiny Checkers Engine

A checkers (English draughts) engine in a single 4,096-byte `main.py`,
standard library only. It plays the make.fun gauntlet through the env
at `MAKEFUN_ENV_URL`.

## How it works

- 32-square board, precomputed step/jump tables; captures compulsory,
  multi-jumps, crowning ends the move, no-move loses.
- Negamax alpha-beta with principal variation search, a transposition
  table (kept across moves), killer-move ordering, and a capture-only
  quiescence search so a leaf never has a forced capture pending.
- Evaluation: man 100, king 200, plus piece-square terms (advancement,
  back-rank guard, centre).
- Fixed node budget per move (15,000 nodes, iterative deepening), never
  a clock and no randomness, so a replay of a trial plays the same moves.

## Practice results (kit scorer, Elo per trial)

| version | trial-0 | trial-1 | trial-2 | mean | think used |
|---|---|---|---|---|---|
| 10k nodes | 989 | — | — | 989 | ~120 s |
| 20k nodes | 1150 | 1142 | 1066 | 1119 | 274–293 s |
| 20k + killers/history | 1179 | 1089 | 1056 | 1108 | 318–350 s |
| 20k + killers + PVS | 1109 | 1204 | 1122 | 1145 | 261–340 s |
| 20k + killers + PVS, king 250 | 1077 | 1055 | — | 1066 | 263–298 s |
| **15k + killers + PVS (submitted)** | **1118** | **1118** | — | **1118** | **203–207 s** |

The 20k-node PVS version scores ~38 Elo more on trials 0–1, but its
think time reached 340 s of the 360 s trial clock; the 15k version
gives up that margin for a large clock-safety margin in the 1-CPU
sandbox. King 250 tested worse than king 200 and was rejected.

Per level (submitted version, trials 0–1, 48 games): depth-6 (1087)
8 wins, 24 draws, 5 losses; depth-8 (1235) 0 wins, 3 draws, 2 losses;
nodes-32k (1285) 0 wins, 4 draws, 2 losses; the odds levels (1586+)
were not reached.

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
- Sizes: `main.py` 4,057 bytes, whole entry 6,598 bytes (caps 4,096 /
  8,192).

## License

MIT, Copyright (c) 2026 zephyrx2006. See LICENSE.
