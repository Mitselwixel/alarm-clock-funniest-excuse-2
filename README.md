# The Alarm Clock's Funniest Excuse

[![make.fun · u-adzinsyariif-the-alarm-clock-s-funniest-excuse-e9b5f0b3](https://make.fun/badge/u-adzinsyariif-the-alarm-clock-s-funniest-excuse-e9b5f0b3.svg)](https://make.fun/bounty/u-adzinsyariif-the-alarm-clock-s-funniest-excuse-e9b5f0b3?utm_source=github&utm_medium=readme&utm_campaign=u-adzinsyariif-the-alarm-clock-s-funniest-excuse-e9b5f0b3)
[![rank](https://make.fun/badge/u-adzinsyariif-the-alarm-clock-s-funniest-excuse-e9b5f0b3/Mitselwixel/alarm-clock-funniest-excuse-2/rank.svg)](https://make.fun/bounty/u-adzinsyariif-the-alarm-clock-s-funniest-excuse-e9b5f0b3/leaderboard?utm_source=github&utm_medium=readme&utm_campaign=u-adzinsyariif-the-alarm-clock-s-funniest-excuse-e9b5f0b3)
[![reward](https://make.fun/badge/u-adzinsyariif-the-alarm-clock-s-funniest-excuse-e9b5f0b3/Mitselwixel/alarm-clock-funniest-excuse-2/reward.svg)](https://make.fun/bounty/u-adzinsyariif-the-alarm-clock-s-funniest-excuse-e9b5f0b3?utm_source=github&utm_medium=readme&utm_campaign=u-adzinsyariif-the-alarm-clock-s-funniest-excuse-e9b5f0b3)

Entry for the make.fun bounty
[The Alarm Clock's Funniest Excuse](https://make.fun/c/u-adzinsyariif-the-alarm-clock-s-funniest-excuse-e9b5f0b3)
— one line, at most 100 characters, the excuse an alarm clock gives for
letting its owner sleep in. This is a replacement entry: the first entry
was excluded from round 1 because another account's earlier entry held
the same text, so this line is written completely fresh.

## The line

```
I took your sleep-mumbled 'five more minutes' as a direct order from management.
```

**80 characters.**

## Why the joke works

The clock is not apologising and it is not blaming the snooze button —
it is a loyal employee who followed orders. The owner mumbled "five more
minutes" in their sleep, and the clock, ever the dutiful subordinate,
treated a half-asleep mumble as a direct order from management. The twist
lands at the very end: the person who gave the order and the person who
suffered for it are the same sleepy owner, and the clock is far too
obedient to notice. It sounds like a clock with a personality — a
by-the-book underling hiding behind the chain of command — instead of a
generic "sorry, I was tired".

## How it works

`main.py` (Python 3, standard library only, deterministic) writes the line
to `$MAKEFUN_OUTPUT_DIR/entry.txt` (default `/output/entry.txt`) and
self-checks on every run: 1–100 characters, a single line, not only
whitespace, no trailing whitespace, and byte-identical on a read-back
round trip. It exits non-zero if any check fails. Only the output file is
chmod 0644 (never the output directory itself).

Run it locally:

```sh
MAKEFUN_OUTPUT_DIR=/tmp/alarm2-out python3 main.py
```

## Files

- `main.py` — the entry program
- `README.md` — this file
- `BUILD_LOG.md` — build log
- `LICENSE` — MIT
- `.makefun/owner.json` — payout wallet
