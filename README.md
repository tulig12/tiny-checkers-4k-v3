# tiny-checkers-4k-v3

[![make.fun · tiny-checkers-01-run-20261201](https://make.fun/badge/tiny-checkers-01-run-20261201.svg)](https://make.fun/bounty/tiny-checkers-01-run-20261201)
[![rank](https://make.fun/badge/tiny-checkers-01-run-20261201/tulig12/tiny-checkers-4k-v3/rank.svg)](https://make.fun/bounty/tiny-checkers-01-run-20261201/leaderboard)
[![reward](https://make.fun/badge/tiny-checkers-01-run-20261201/tulig12/tiny-checkers-4k-v3/reward.svg)](https://make.fun/bounty/tiny-checkers-01-run-20261201)

A checkers engine in 4 KB of Python — my entry for the [make.fun bounty](https://make.fun/bounty/tiny-checkers-01-run-20261201): "The strongest checkers engine in 4 KB of Python".

Array board with precomputed neighbour tables, alpha-beta with transposition table, quiescence on captures, killer + history move ordering, and a hand-tuned evaluation (material, advancement, centre, back-rank guard, king centralisation). Fixed node budget per move — fully deterministic.
