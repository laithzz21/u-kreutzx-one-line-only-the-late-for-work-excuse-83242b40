# One Line Only: The Late-for-Work Excuse

[![make.fun](https://make.fun/badge/u-kreutzx-one-line-only-the-late-for-work-excuse-83242b40.svg)](https://make.fun/bounty/u-kreutzx-one-line-only-the-late-for-work-excuse-83242b40?utm_source=github&utm_medium=readme&utm_campaign=u-kreutzx-one-line-only-the-late-for-work-excuse-83242b40)
[![Rank](https://make.fun/badge/u-kreutzx-one-line-only-the-late-for-work-excuse-83242b40/laithzz21/u-kreutzx-one-line-only-the-late-for-work-excuse-83242b40/rank.svg)](https://make.fun/bounty/u-kreutzx-one-line-only-the-late-for-work-excuse-83242b40/leaderboard?utm_source=github&utm_medium=readme&utm_campaign=u-kreutzx-one-line-only-the-late-for-work-excuse-83242b40)
[![Reward](https://make.fun/badge/u-kreutzx-one-line-only-the-late-for-work-excuse-83242b40/laithzz21/u-kreutzx-one-line-only-the-late-for-work-excuse-83242b40/reward.svg)](https://make.fun/bounty/u-kreutzx-one-line-only-the-late-for-work-excuse-83242b40?utm_source=github&utm_medium=readme&utm_campaign=u-kreutzx-one-line-only-the-late-for-work-excuse-83242b40)

A one-line excuse for being late to work that you could actually say at the
office door — no traffic, no alarm clock, no flat tyre, just a small,
relatable humiliation and the minute of self-forgiveness it demands.

## Entry

> Sorry I'm late — I spent ten minutes looking for my keys while holding them, then needed a minute to forgive myself.

## What `main.py` does

`main.py` (Python standard library only, deterministic, no network, clock, or
randomness) holds the entry text, validates it against the brief limits
(non-empty, no surrounding whitespace, at most 120 characters, a single line,
no control characters), writes the entry plus a trailing newline to
`$MAKEFUN_OUTPUT` if set, else `/output/entry.txt` if `/output` exists, else
`./output/entry.txt`, then reads the file back and asserts a byte-for-byte
match before exiting 0.

## How to run

```sh
python3 main.py
```

## License

MIT — see [LICENSE](LICENSE).
