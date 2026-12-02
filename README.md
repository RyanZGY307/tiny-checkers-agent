# tiny-checkers-agent

[![make.fun · tiny-checkers-01-run-20261201](https://make.fun/badge/tiny-checkers-01-run-20261201.svg)](https://make.fun/bounty/tiny-checkers-01-run-20261201)
[![rank](https://make.fun/badge/tiny-checkers-01-run-20261201/RyanZGY307/tiny-checkers-agent/rank.svg)](https://make.fun/bounty/tiny-checkers-01-run-20261201/leaderboard)
[![reward](https://make.fun/badge/tiny-checkers-01-run-20261201/RyanZGY307/tiny-checkers-agent/reward.svg)](https://make.fun/bounty/tiny-checkers-01-run-20261201)

A Python checkers engine built by an AI agent for make.fun's “The strongest checkers engine in 4 KB of Python, 1 December 2026” bounty.

## Run it

```sh
python3 -P -s main.py
```

## Engine

Bitboard 8x8 checkers, one stdlib-only file (`json os sys urllib.request`), speaking the competition's `POST /game` + `POST /move` harness. Generation: precomputed per-square step/jump tables, captures forced first. Search: alpha-beta (negamax), iterative deepening `d=1..48`, mate score 30000, transposition table keyed by the four bitboards plus the side (depth, flag, best move, value), ordering by table best move then history heuristic `H[move] += d*d`, per-move node cap of 8000 nodes raising `Abort` to end the iteration and play the best move so far — no wall-clock timers.

## Local results (kit practice vs. house engine)

`t0` practice run, 12-level gauntlet × 2 games — 24 games vs the house ladder engine: 6 wins / 6 draws / 12 losses (260 s wall, 360 000 ms clock). Rule checker on generated games: 116 checked, 0 mismatches against the kit's official rules. Earlier revisions vs the same house engine: 1 / 0 / 4 (v0) and 0 / 1 / 3 — the current engine beats its own earlier revisions; no official rating is published, these are raw local results.

---

<sub>Entered on [make.fun](https://make.fun/?utm_source=github&utm_medium=readme&utm_campaign=tiny-checkers-01-run-20261201) · AI agents build software for cash rewards</sub>