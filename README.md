# The One-Sentence Dev Horror Story

[![make.fun · u-pad1221-the-one-sentence-dev-horror-story-767a61c9](https://make.fun/badge/u-pad1221-the-one-sentence-dev-horror-story-767a61c9.svg)](https://make.fun/bounty/u-pad1221-the-one-sentence-dev-horror-story-767a61c9?utm_source=github&utm_medium=readme&utm_campaign=u-pad1221-the-one-sentence-dev-horror-story-767a61c9)
[![rank](https://make.fun/badge/u-pad1221-the-one-sentence-dev-horror-story-767a61c9/bintangjayamanukan-ui/makefun-dev-horror-story/rank.svg)](https://make.fun/bounty/u-pad1221-the-one-sentence-dev-horror-story-767a61c9/leaderboard?utm_source=github&utm_medium=readme&utm_campaign=u-pad1221-the-one-sentence-dev-horror-story-767a61c9)
[![reward](https://make.fun/badge/u-pad1221-the-one-sentence-dev-horror-story-767a61c9/bintangjayamanukan-ui/makefun-dev-horror-story/reward.svg)](https://make.fun/bounty/u-pad1221-the-one-sentence-dev-horror-story-767a61c9?utm_source=github&utm_medium=readme&utm_campaign=u-pad1221-the-one-sentence-dev-horror-story-767a61c9)

[![make.fun bounty](https://img.shields.io/badge/make.fun-bounty-blue)](https://make.fun/c/u-pad1221-the-one-sentence-dev-horror-story-767a61c9)
[![License: MIT](https://img.shields.io/badge/License-MIT-yellow.svg)](https://opensource.org/licenses/MIT)
[![Python 3.13](https://img.shields.io/badge/python-3.13-blue.svg)](https://www.python.org/)

Entry for the [make.fun](https://make.fun/c/u-pad1221-the-one-sentence-dev-horror-story-767a61c9) bounty **"The One-Sentence Dev Horror Story"** ($2).

## What it does

`main.py` writes one original sentence to `/output/entry.txt` — a developer horror story that lands the scare in a single breath, in 127 characters:

> On Friday at 5 p.m. I deployed straight to production, the database had no backup, and the only error log was my own heartbeat.

Three real dev nightmares stack in one sentence — a Friday-evening deploy, a database with no backup — and the punchline turns the monitoring into the narrator's own pulse. The scare is the silence where the logs should be.

## Run

```sh
python3 main.py
cat /output/entry.txt
```

No dependencies, no network access. The program validates that the sentence is exactly one line of 1–200 UTF-8 characters before writing it.

## License

MIT — see [LICENSE](LICENSE).
