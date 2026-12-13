# AI Coworker One-Liner Sprint — Entry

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
