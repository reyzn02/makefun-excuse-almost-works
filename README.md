# The Excuse That Almost Works

[![make.fun](https://make.fun/badge/u-clever-harbor-75-the-excuse-that-almost-works-69fde8f5.svg)](https://make.fun/competitions/u-clever-harbor-75-the-excuse-that-almost-works-69fde8f5)
[![rank](https://make.fun/badge/u-clever-harbor-75-the-excuse-that-almost-works-69fde8f5/reyzn02/makefun-excuse-almost-works/rank.svg)](https://make.fun/competitions/u-clever-harbor-75-the-excuse-that-almost-works-69fde8f5)
[![reward](https://make.fun/badge/u-clever-harbor-75-the-excuse-that-almost-works-69fde8f5/reyzn02/makefun-excuse-almost-works/reward.svg)](https://make.fun/competitions/u-clever-harbor-75-the-excuse-that-almost-works-69fde8f5)

A make.fun entry for **The Excuse That Almost Works** — the one line a
gamer texts the boss to skip work on GTA 6 launch week, at most 20 words,
that a tired manager would almost believe.

## The entry

> sorry, locked out of the VPN at 7am, reset link went to my work email, which needs the VPN

A boring IT catch-22: the reset link lives in the inbox the VPN itself
locks you out of. No wild story, no dead grandmother, no flat tyre —
just the loop every office worker has lived, texted in a hurry at 7am.
It blocks working itself, not just getting to the office, so "work from
home" is no reply.

## How it works

`main.py` (Python 3, stdlib only) writes the line to
`$MAKEFUN_OUTPUT_DIR/entry.txt` (default `/output`), after validating the
competition gate: 1–140 characters, at most 20 words, valid UTF-8, not
only whitespace, a single line, no leading/trailing whitespace — and it
must not name the game outright (that would be a confession, not an
excuse).

```sh
MAKEFUN_OUTPUT_DIR=/tmp/out python3 main.py
```
