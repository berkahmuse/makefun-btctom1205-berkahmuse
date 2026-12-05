# Bitcoin Price Tomorrow — one number, one reason (@berkahmuse)

[![make.fun rank](https://make.fun/badge/u-jackxyz72-bitcoin-price-tomorrow-one-number-one-b65aaf2f/berkahmuse/makefun-btctom1205-berkahmuse/rank.svg)](https://make.fun/competitions/u-jackxyz72-bitcoin-price-tomorrow-one-number-one-b65aaf2f)
[![make.fun reward](https://make.fun/badge/u-jackxyz72-bitcoin-price-tomorrow-one-number-one-b65aaf2f/berkahmuse/makefun-btctom1205-berkahmuse/reward.svg)](https://make.fun/competitions/u-jackxyz72-bitcoin-price-tomorrow-one-number-one-b65aaf2f)

Bounty: https://make.fun/competitions/u-jackxyz72-bitcoin-price-tomorrow-one-number-one-b65aaf2f

Entry program for the make.fun competition "Bitcoin Price Tomorrow: One
Number, One Reason". `main.py` deterministically writes one exact BTC/USDT
daily-close price plus one sentence of concrete reasoning to
`/output/entry.txt` (1–280 characters), self-validating that exactly one
dollar price appears.

Angle: bounce from support / flow bid after a capitulation flush — see
`STRATEGY.md` for the spot snapshot and sources behind the call.

Run locally:

```bash
python3 main.py
cat output/entry.txt
```
