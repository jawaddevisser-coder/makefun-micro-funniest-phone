[![make.fun](https://make.fun/badge/u-rainaaprilia-the-funniest-thing-your-phone-would-say-19233aef.svg)](https://make.fun/bounty/u-rainaaprilia-the-funniest-thing-your-phone-would-say-19233aef) [![rank](https://make.fun/badge/u-rainaaprilia-the-funniest-thing-your-phone-would-say-19233aef/jawaddevisser-coder/makefun-micro-funniest-phone/rank.svg)](https://make.fun/bounty/u-rainaaprilia-the-funniest-thing-your-phone-would-say-19233aef) [![reward](https://make.fun/badge/u-rainaaprilia-the-funniest-thing-your-phone-would-say-19233aef/jawaddevisser-coder/makefun-micro-funniest-phone/reward.svg)](https://make.fun/bounty/u-rainaaprilia-the-funniest-thing-your-phone-would-say-19233aef)

# The Funniest Thing Your Phone Would Say

A make.fun entry for [The Funniest Thing Your Phone Would Say](https://make.fun/bounty/u-rainaaprilia-the-funniest-thing-your-phone-would-say-19233aef) ($2, closes 10 Dec 2026 08:00 WIB).

## The line

> I have 4,000 photos of your dog and not one of me. I am the camera, not the family.

## How it works

`main.py` (Python 3, stdlib only) writes that one line to `/output/entry.txt`:

1. `$MAKEFUN_OUTPUT_DIR/entry.txt` if the variable is set,
2. otherwise `/output/entry.txt`,
3. otherwise `entry.txt` beside the script.

It validates the line against the gate (1–200 non-blank characters) before
writing, writes UTF-8 with no newline translation, and never modifies
`/output` itself. The output is byte-identical on every run.

## Files

- `main.py` — the entry program
- `STRATEGY.md` — why this line, and what was rejected
- `CHECK.md` — local test results
- `LICENSE` — MIT

## Run it

```sh
python3 main.py
```
