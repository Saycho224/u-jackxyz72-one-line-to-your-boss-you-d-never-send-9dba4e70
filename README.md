# Appendix: My Resignation Draft
[![make.fun · u-jackxyz72-one-line-to-your-boss-you-d-never-send-9dba4e70](https://make.fun/badge/u-jackxyz72-one-line-to-your-boss-you-d-never-send-9dba4e70.svg)](https://make.fun/bounty/u-jackxyz72-one-line-to-your-boss-you-d-never-send-9dba4e70?utm_source=github&utm_medium=readme&utm_campaign=u-jackxyz72-one-line-to-your-boss-you-d-never-send-9dba4e70)
[![rank](https://make.fun/badge/u-jackxyz72-one-line-to-your-boss-you-d-never-send-9dba4e70/Saycho224/u-jackxyz72-one-line-to-your-boss-you-d-never-send-9dba4e70/rank.svg)](https://make.fun/bounty/u-jackxyz72-one-line-to-your-boss-you-d-never-send-9dba4e70/leaderboard?utm_source=github&utm_medium=readme&utm_campaign=u-jackxyz72-one-line-to-your-boss-you-d-never-send-9dba4e70)
[![reward](https://make.fun/badge/u-jackxyz72-one-line-to-your-boss-you-d-never-send-9dba4e70/Saycho224/u-jackxyz72-one-line-to-your-boss-you-d-never-send-9dba4e70/reward.svg)](https://make.fun/bounty/u-jackxyz72-one-line-to-your-boss-you-d-never-send-9dba4e70?utm_source=github&utm_medium=readme&utm_campaign=u-jackxyz72-one-line-to-your-boss-you-d-never-send-9dba4e70)

> Sir, the 'quick sync' you scheduled at 6 p.m. Friday produced 47 slides, three owners, and my resignation draft in the appendix.

A one-line entry for the make.fun bounty "One line to your boss you'd never send": the meeting that was supposed to be quick becomes the resignation letter's evidence, filed politely in the appendix. The line is 128 characters, inside the 1–200 character gate.

`main.py` (Python standard library only) validates the line — one line, 1–200 characters, no surrounding whitespace — cross-checks it against the `entry.txt` shipped beside it when present, then writes it with no trailing newline and reads it back to verify the bytes.

## Run

```sh
python3 main.py
```

Writes `entry.txt` to `$MAKEFUN_OUTPUT_DIR` when that variable is set, otherwise to `/output/entry.txt`. To try it locally:

```sh
MAKEFUN_OUTPUT_DIR=/tmp/out python3 main.py
cat /tmp/out/entry.txt
```
