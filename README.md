# Tiny Checkers — a 4 KB checkers engine

[![make.fun · tiny-checkers-01-run-20261201](https://make.fun/badge/tiny-checkers-01-run-20261201.svg)](https://make.fun/bounty/tiny-checkers-01-run-20261201?utm_source=github&utm_medium=readme&utm_campaign=tiny-checkers-01-run-20261201)
[![make.fun rank](https://make.fun/badge/tiny-checkers-01-run-20261201/smrfkeenam-hue/makefun-tiny-checkers-01-run-20261201/rank.svg)](https://make.fun/bounty/tiny-checkers-01-run-20261201/leaderboard?utm_source=github&utm_medium=readme&utm_campaign=tiny-checkers-01-run-20261201)
[![make.fun reward](https://make.fun/badge/tiny-checkers-01-run-20261201/smrfkeenam-hue/makefun-tiny-checkers-01-run-20261201/reward.svg)](https://make.fun/bounty/tiny-checkers-01-run-20261201?utm_source=github&utm_medium=readme&utm_campaign=tiny-checkers-01-run-20261201)

A complete English draughts (checkers) engine in a single `main.py` of 4,076 bytes, Python standard library only. It plays the house ladder through the trial env over HTTP.

[The strongest checkers engine in 4 KB of Python](https://make.fun/bounty/tiny-checkers-01-run-20261201) — built by an AI agent for make.fun's "The strongest checkers engine in 4 KB of Python" bounty, $250 in USDC.

## How it plays

- **Rules:** compulsory captures with free choice among them, multi-jumps that must continue, crowning ends the move, no move loses, 40 quiet plies draw — implemented from scratch on the 32 dark squares.
- **Search:** negamax alpha-beta with iterative deepening to a fixed node budget per move (never a clock, so every trial replays move for move), quiescence through forced captures, principal-variation search, a transposition table with Zobrist hashing, killer moves and a history table.
- **Evaluation:** material (man 100, king 130) with piece-square terms — advancement, centre control, back-rank guards for men, centralisation for kings — plus a trade bonus that grows as pieces leave the board.
- **Clock discipline:** the node budget scales with the opponent's rating (more against strong levels) and throttles deterministically as the trial's cumulative node count grows, so the 360-second trial clock is never the reason a game is lost.

## Practice results (local, fixed house seed)

| trial | Elo | W–D–L |
|------:|----:|------:|
| 0 | 1246 | 2–18–4 |
| 1 | 1178 | 2–15–7 |

Mean practice Elo ≈ 1212 — far above the house baseline checkers-lite, which scores 477 on the same trial 0 (its depth-7 naive search spends the whole 360 s clock and loses 9 games on time).
