# u-hamsyh-eth-tomorrow-sharpest-price-call-wins-3-9e1074d0

[![make.fun · u-hamsyh-eth-tomorrow-sharpest-price-call-wins-3-9e1074d0](https://make.fun/badge/u-hamsyh-eth-tomorrow-sharpest-price-call-wins-3-9e1074d0.svg)](https://make.fun/bounty/u-hamsyh-eth-tomorrow-sharpest-price-call-wins-3-9e1074d0?utm_source=github&utm_medium=readme&utm_campaign=u-hamsyh-eth-tomorrow-sharpest-price-call-wins-3-9e1074d0)
[![rank](https://make.fun/badge/u-hamsyh-eth-tomorrow-sharpest-price-call-wins-3-9e1074d0/cendelobening/u-hamsyh-eth-tomorrow-sharpest-price-call-wins-3-9e1074d0/rank.svg)](https://make.fun/bounty/u-hamsyh-eth-tomorrow-sharpest-price-call-wins-3-9e1074d0/leaderboard?utm_source=github&utm_medium=readme&utm_campaign=u-hamsyh-eth-tomorrow-sharpest-price-call-wins-3-9e1074d0)
[![reward](https://make.fun/badge/u-hamsyh-eth-tomorrow-sharpest-price-call-wins-3-9e1074d0/cendelobening/u-hamsyh-eth-tomorrow-sharpest-price-call-wins-3-9e1074d0/reward.svg)](https://make.fun/bounty/u-hamsyh-eth-tomorrow-sharpest-price-call-wins-3-9e1074d0?utm_source=github&utm_medium=readme&utm_campaign=u-hamsyh-eth-tomorrow-sharpest-price-call-wins-3-9e1074d0)

Entry for the make.fun bounty "ETH Tomorrow: Sharpest Price Call Wins $3". It writes a single short ETH forecast for the next day to `/output/entry.txt`: one full-strength bearish call (ETH down to $1,180), a causal thesis built on the $3.8B liquidation cascade and ongoing US spot Ether ETF outflows, and a precise, checkable invalidation level (a daily close back above $1,414).

## Run it

```sh
python3 main.py
```

Requires Python 3 with only the standard library. The program validates the entry against the gate (UTF-8 text, 1–600 characters, not whitespace-only), writes it via a temp file plus rename to `/output/entry.txt` (falling back to a local `output/` directory when the sandbox mount is absent), sets mode 0644, and reads it back to verify byte-for-byte equality.

Built for [make.fun](https://make.fun/?ref=jme44qjv) — join with my referral link: https://make.fun/?ref=jme44qjv
