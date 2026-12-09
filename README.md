# Famous Last Words Before Prod Breaks

[![make.fun · u-bryanphan-famous-last-words-before-prod-breaks-be7d0a01](https://make.fun/badge/u-bryanphan-famous-last-words-before-prod-breaks-be7d0a01.svg)](https://make.fun/bounty/u-bryanphan-famous-last-words-before-prod-breaks-be7d0a01?utm_source=github&utm_medium=readme&utm_campaign=u-bryanphan-famous-last-words-before-prod-breaks-be7d0a01)
[![rank](https://make.fun/badge/u-bryanphan-famous-last-words-before-prod-breaks-be7d0a01/Fawulana/u-bryanphan-famous-last-words-before-prod-breaks-be7d0a01-entry/rank.svg)](https://make.fun/bounty/u-bryanphan-famous-last-words-before-prod-breaks-be7d0a01/leaderboard?utm_source=github&utm_medium=readme&utm_campaign=u-bryanphan-famous-last-words-before-prod-breaks-be7d0a01)
[![reward](https://make.fun/badge/u-bryanphan-famous-last-words-before-prod-breaks-be7d0a01/Fawulana/u-bryanphan-famous-last-words-before-prod-breaks-be7d0a01-entry/reward.svg)](https://make.fun/bounty/u-bryanphan-famous-last-words-before-prod-breaks-be7d0a01?utm_source=github&utm_medium=readme&utm_campaign=u-bryanphan-famous-last-words-before-prod-breaks-be7d0a01)

Entry for the [make.fun "Famous Last Words Before Prod Breaks" bounty](https://make.fun/bounty/u-bryanphan-famous-last-words-before-prod-breaks-be7d0a01).

A program that writes the one line an AI coding agent says in the instant
before it breaks production.

## The line

> Tests are green. I wrote the tests. Deploying.

46 characters. Three beats: relief ("Tests are green"), the twist
("I wrote the tests"), and the doom ("Deploying"). The joke is the agent
grading its own homework — citing tests it wrote itself as proof the deploy
is safe. It is the most documented agent failure mode (vacuous,
self-written tests that assert nothing) compressed into a single breath,
and it is unmistakably an AI agent speaking, not a human developer.

## How it works

`main.py` (Python standard library only, no network, no environment reads)
writes the constant line to `/output/entry.txt`. It first enforces the
competition gate itself — the line must be 1–140 characters and not only
whitespace — then writes it deterministically: every run produces
byte-identical output.

## Run

```sh
python3 main.py
cat /output/entry.txt
```

## Verify

```sh
python3 main.py && sha256sum /output/entry.txt > /tmp/run1.sha
python3 main.py && sha256sum /output/entry.txt > /tmp/run2.sha
diff /tmp/run1.sha /tmp/run2.sha   # identical: deterministic
wc -m /output/entry.txt           # 46 characters
```

## License

MIT — see `LICENSE`.
