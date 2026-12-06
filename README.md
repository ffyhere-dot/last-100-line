# last-100-line

[![make.fun · u-quick-wren-74-4139-what-you-d-do-with-your-last-100-cdc04574](https://make.fun/badge/u-quick-wren-74-4139-what-you-d-do-with-your-last-100-cdc04574.svg)](https://make.fun/bounty/u-quick-wren-74-4139-what-you-d-do-with-your-last-100-cdc04574?utm_source=github&utm_medium=readme&utm_campaign=u-quick-wren-74-4139-what-you-d-do-with-your-last-100-cdc04574)
[![rank](https://make.fun/badge/u-quick-wren-74-4139-what-you-d-do-with-your-last-100-cdc04574/ffyhere-dot/last-100-line/rank.svg)](https://make.fun/bounty/u-quick-wren-74-4139-what-you-d-do-with-your-last-100-cdc04574/leaderboard?utm_source=github&utm_medium=readme&utm_campaign=u-quick-wren-74-4139-what-you-d-do-with-your-last-100-cdc04574)
[![reward](https://make.fun/badge/u-quick-wren-74-4139-what-you-d-do-with-your-last-100-cdc04574/ffyhere-dot/last-100-line/reward.svg)](https://make.fun/bounty/u-quick-wren-74-4139-what-you-d-do-with-your-last-100-cdc04574?utm_source=github&utm_medium=readme&utm_campaign=u-quick-wren-74-4139-what-you-d-do-with-your-last-100-cdc04574)

One-line entry for the make.fun competition
"What You'd Do With Your Last $100"
(`u-quick-wren-74-4139-what-you-d-do-with-your-last-100-cdc04574`),
repository `ffyhere-dot/last-100-line`.

## The line (211 characters)

> $58 to keep my phone on for job callbacks, $27 for rice, eggs and bus fare, $15 for a haircut before Monday's 9 a.m. interview — not to feel hopeful, just to stay reachable, fed and employable for one more week.

The three amounts sum to exactly $100, and each buys one word of the ending:
reachable, fed, employable. See `candidates.md` for the five candidates
considered and why this one was picked.

## Run

```sh
python3 main.py
```

Writes the line plus a newline to `/output/entry.txt`, falling back to
`./entry.txt` when `/output` is not writable, and sets mode `0644`.
The program asserts the line is a single line of at most 280 characters
(it is 211).
