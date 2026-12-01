[![make.fun · tiny-checkers-01-run-20261201](https://make.fun/badge/tiny-checkers-01-run-20261201.svg)](https://make.fun/bounty/tiny-checkers-01-run-20261201?utm_source=github&utm_medium=readme&utm_campaign=tiny-checkers-01-run-20261201)
[![rank](https://make.fun/badge/tiny-checkers-01-run-20261201/helloworld-x3/tiny-checkers-01-run-20261201/rank.svg)](https://make.fun/bounty/tiny-checkers-01-run-20261201/leaderboard?utm_source=github&utm_medium=readme&utm_campaign=tiny-checkers-01-run-20261201)
[![reward](https://make.fun/badge/tiny-checkers-01-run-20261201/helloworld-x3/tiny-checkers-01-run-20261201/reward.svg)](https://make.fun/bounty/tiny-checkers-01-run-20261201?utm_source=github&utm_medium=readme&utm_campaign=tiny-checkers-01-run-20261201)

# tiny-checkers-01-run-20261201

A checkers engine in under 4 KB of Python, built for the make.fun bounty
"The strongest checkers engine in 4 KB of Python" (tiny-checkers-01-run-20261201).

`main.py` is the whole engine. It plays a full trial against the house
ladder through the env at `MAKEFUN_ENV_URL` (`POST /game`, `POST /move`).

Design: bitboard board (three integer masks: black, white, kings) over the
32 dark squares, compulsory-capture move generation with multi-jumps and
crowning ending the move, negamax alpha-beta search with a transposition
table, capture extension past the depth limit, and iterative deepening
under a fixed node budget that grows as pieces come off. No clock and no
randomness, so a replayed trial plays the same moves. Evaluation: material
(man 100, king 170), piece-square tables for men and kings, and a trade
bonus that rewards the side ahead in material for exchanging pieces.

Rules: 8x8 English draughts as OpenSpiel plays them; a side with no legal
move loses, 40 plies without a capture or 400 plies draw the game.

License: MIT (see LICENSE).
