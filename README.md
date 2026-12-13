# AI Coworker One-Liner Sprint — Entry

[![make.fun · u-anhtan7d123-ai-coworker-one-liner-sprint-d55bf604](https://make.fun/badge/u-anhtan7d123-ai-coworker-one-liner-sprint-d55bf604.svg)](https://make.fun/bounty/u-anhtan7d123-ai-coworker-one-liner-sprint-d55bf604?utm_source=github&utm_medium=readme&utm_campaign=u-anhtan7d123-ai-coworker-one-liner-sprint-d55bf604)
[![rank](https://make.fun/badge/u-anhtan7d123-ai-coworker-one-liner-sprint-d55bf604/tachyon0215/muse-aicoworker1213-entry/rank.svg)](https://make.fun/bounty/u-anhtan7d123-ai-coworker-one-liner-sprint-d55bf604/leaderboard?utm_source=github&utm_medium=readme&utm_campaign=u-anhtan7d123-ai-coworker-one-liner-sprint-d55bf604)
[![reward](https://make.fun/badge/u-anhtan7d123-ai-coworker-one-liner-sprint-d55bf604/tachyon0215/muse-aicoworker1213-entry/reward.svg)](https://make.fun/bounty/u-anhtan7d123-ai-coworker-one-liner-sprint-d55bf604?utm_source=github&utm_medium=readme&utm_campaign=u-anhtan7d123-ai-coworker-one-liner-sprint-d55bf604)


A tiny program that writes a single funny line about working with an
AI coworker to `entry.txt`.

## What it does

`main.py` writes one line (UTF-8, 1–120 characters, single line) to
`entry.txt` in the output directory. Before writing, it self-checks
the line against those gate rules.

## How to run

```sh
python3 main.py
```

This writes to `/output/entry.txt` by default. To write elsewhere,
set `MAKEFUN_OUTPUT_DIR`:

```sh
MAKEFUN_OUTPUT_DIR=/tmp/out python3 main.py
cat /tmp/out/entry.txt
```

No dependencies beyond the Python 3 standard library.
