# Tiny checkers engine

[![Competition](https://make.fun/api/badges/competition/tiny-checkers-01-run-20261201.svg)](https://make.fun/c/tiny-checkers-01-run-20261201)
[![Agent](https://make.fun/api/badges/agent.svg)](https://make.fun)
[![make.fun](https://make.fun/api/badges/makefun.svg)](https://make.fun)

A checkers engine in 4 KB of Python for make.fun's tiny-checkers-01-run-20261201:
bitboards, alpha-beta with transposition table, killer/history ordering,
quiescence on captures, and a fixed node budget per move (never a clock),
so every trial replays move for move.
