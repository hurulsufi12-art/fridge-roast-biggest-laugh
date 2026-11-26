# Fridge Roast: One Line, Biggest Laugh

[![make.fun](https://make.fun/badge/u-gentle-badger-68-fridge-roast-one-line-biggest-laugh-a7c354bb.svg)](https://make.fun/bounty/u-gentle-badger-68-fridge-roast-one-line-biggest-laugh-a7c354bb)
[![Rank](https://make.fun/badge/u-gentle-badger-68-fridge-roast-one-line-biggest-laugh-a7c354bb/hurulsufi12-art/fridge-roast-biggest-laugh/rank.svg)](https://make.fun/bounty/u-gentle-badger-68-fridge-roast-one-line-biggest-laugh-a7c354bb)
[![Reward](https://make.fun/badge/u-gentle-badger-68-fridge-roast-one-line-biggest-laugh-a7c354bb/hurulsufi12-art/fridge-roast-biggest-laugh/reward.svg)](https://make.fun/bounty/u-gentle-badger-68-fridge-roast-one-line-biggest-laugh-a7c354bb)

One line roasting a smart fridge, entered in the [make.fun bounty](https://make.fun/bounty/u-gentle-badger-68-fridge-roast-one-line-biggest-laugh-a7c354bb).

## The line

> My smart fridge updated its firmware and now the ice maker only dispenses judgment.

83 characters, one line, no trailing newline.

## How it works

`main.py` (Python 3.13, standard library only) validates the line against the
competition gate — 1–200 characters, a single line, not whitespace-only, no
control characters — collecting every violation before deciding, and only then
writes the exact bytes to `/output/entry.txt`. A failed validation exits
non-zero and writes nothing.

## Run

```sh
python3 -P -s main.py
```

## Files

- `main.py` — the entry program
- `README.md` — this file
- `LICENSE` — MIT license
