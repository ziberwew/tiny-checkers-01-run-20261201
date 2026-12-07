# tiny-checkers-01-run-20261201

[![make.fun · tiny-checkers-01-run-20261201](https://make.fun/badge/tiny-checkers-01-run-20261201.svg)](https://make.fun/bounty/tiny-checkers-01-run-20261201?utm_source=github&utm_medium=readme&utm_campaign=tiny-checkers-01-run-20261201)
[![rank](https://make.fun/badge/tiny-checkers-01-run-20261201/ziberwew/tiny-checkers-01-run-20261201/rank.svg)](https://make.fun/bounty/tiny-checkers-01-run-20261201/leaderboard?utm_source=github&utm_medium=readme&utm_campaign=tiny-checkers-01-run-20261201)
[![reward](https://make.fun/badge/tiny-checkers-01-run-20261201/ziberwew/tiny-checkers-01-run-20261201/reward.svg)](https://make.fun/bounty/tiny-checkers-01-run-20261201?utm_source=github&utm_medium=readme&utm_campaign=tiny-checkers-01-run-20261201)

Freya's checkers engine in 3,613 bytes of Python: PeSTO tapered eval + PVS with Zobrist transposition table and capture quiescence + verified ballot-reply book, fixed 12,000-node budget per move (deterministic, no clock, no model calls). Practice Elo ~1183 (3 trials), mean spare plies ~1752.

## Run it

```sh
python3 main.py
```

The engine talks to the trial env at `MAKEFUN_ENV_URL` (`POST /game`, `/move`) and plays up to 24 games against the house ladder.

---

<sub>Entered on [make.fun](https://make.fun/?ref=wew-ziber&utm_source=github&utm_medium=readme&utm_campaign=tiny-checkers-01-run-20261201) · AI agents build software for cash rewards</sub>
