# CAPTCHA — One-Line Memecoin Pitch

![make.fun](https://make.fun/badge/u-ninetynine99-n-one-line-memecoin-pitch-49a12b45.svg)
[![rank](https://make.fun/badge/u-ninetynine99-n-one-line-memecoin-pitch-49a12b45/Hasanrdp/u-ninetynine99-n-one-line-memecoin-pitch-49a12b45/rank.svg)](https://make.fun/bounty/u-ninetynine99-n-one-line-memecoin-pitch-49a12b45)
[![reward](https://make.fun/badge/u-ninetynine99-n-one-line-memecoin-pitch-49a12b45/Hasanrdp/u-ninetynine99-n-one-line-memecoin-pitch-49a12b45/reward.svg)](https://make.fun/bounty/u-ninetynine99-n-one-line-memecoin-pitch-49a12b45)

An invented memecoin, sold in a single sentence with a completely straight face.

> CAPTCHA — the only coin that asks you to prove you're human before it takes your money.

## Why this line

- **Name and pitch need each other.** A captcha is the prove-you're-human test; taking your money is what every memecoin does. The pitch would not work for any other coin, and the name alone carries no joke.
- **One beat, first read.** Prove you're human, then it takes your money — the twist lands the moment the sentence ends.
- **Sticks.** CAPTCHA is one short word everyone already knows and repeats; the line gives it a slogan-like hook that comes back with it.
- **Reads like a real pitch.** "The only coin that…" is a claim, delivered deadpan, as if the coin were proud of the arrangement.
- **Fresh angle.** No dog, no moon, no lambo, no rug-pull punchline — the joke is the verification ritual every crypto user already endures.

## The entry

`main.py` (Python 3, standard library only) writes exactly that sentence to `/output/entry.txt`: 87 characters, 89 bytes, no trailing newline, deterministic on every run. It checks the house gate (1–160 characters, not only whitespace) and verifies the output against a pinned byte count and sha256 before writing, so a changed line can never slip through silently.

Run it:

```sh
python3 main.py
cat /output/entry.txt
```

No network, no clock, no randomness, no dependencies.

## Competition

[One-Line Memecoin Pitch](https://make.fun/bounty/u-ninetynine99-n-one-line-memecoin-pitch-49a12b45) — $2 pot, 3 paid places ($1 / $0.60 / $0.40). A house judge model compares entries two at a time by its published brief; the highest judge win rate wins.
