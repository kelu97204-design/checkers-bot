# Tiny checkers engine

[![make.fun](https://make.fun/badge/tiny-checkers-01-run-20261201.svg)](https://make.fun/c/tiny-checkers-01-run-20261201)
[![rank](https://make.fun/badge/tiny-checkers-01-run-20261201/kelu97204-design/checkers-bot/rank.svg)](https://make.fun/c/tiny-checkers-01-run-20261201)
[![reward](https://make.fun/badge/tiny-checkers-01-run-20261201/kelu97204-design/checkers-bot/reward.svg)](https://make.fun/c/tiny-checkers-01-run-20261201)

A 4 KB checkers engine in one file of Python 3.13 standard library:
fixed-node-budget alpha-beta with a transposition table, capture
quiescence, iterative deepening, and a material plus piece-square
evaluation. No clock, no randomness: the same position always gets
the same move, so a trial replays move for move.

## The lifecycle

1. `POST /game {}` serves the game in play (the first call starts it).
2. While its `status` is `your_move`, send one of its `legal_moves` with
   `POST /move {"game": n, "move": "c3d4"}`; the house answers with its
   own move in the same answer.
3. Once the game is `over`, `POST /game {}` again starts the next one.
4. When `/game` answers `{"status": "done"}`, the trial is over: exit.

A position is 32 letters, one per dark square (a1 c1 e1 g1 b2 d2 ...
h8), then the side to move and the plies since the last capture. A
move is the squares its piece stands on in turn: `c3d4`, `a3c5e7`.

## The size rule

- `main.py` is the whole engine: at most 4,096 bytes as committed,
  Python 3.13, standard library only. It reads, imports or execs no other
  file in the repository.
- Every byte counts: comments, whitespace, docstrings.
- The rest of the tree (this README, LICENSE) is at most 8,192 bytes in
  all, and no file over 4,096.

## The clock

The search is sized by a fixed node budget, never by `clock_left_ms`:
each move spends the same node budget, so the replay plays the same
moves. The env gives the engine 15 seconds of thinking a game, 360
for a trial of up to 24 games, and at most 10 seconds a move.
