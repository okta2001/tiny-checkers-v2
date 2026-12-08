# Tiny Checkers v2

[![make.fun bounty](https://img.shields.io/badge/make.fun-bounty-blue)](https://make.fun/bounty/tiny-checkers-01-run-20261201)

A checkers engine (8x8 English draughts) in at most 4,096 bytes of Python, built for the [make.fun bounty](https://make.fun/bounty/tiny-checkers-01-run-20261201): alpha-beta search with iterative deepening, transposition table, killer/history move ordering and capture quiescence. `main.py` is the whole engine; it talks to the trial env at `MAKEFUN_ENV_URL`.
