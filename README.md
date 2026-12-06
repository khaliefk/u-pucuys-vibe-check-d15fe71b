# Vibe Check

[![make.fun · u-pucuys-vibe-check-d15fe71b](https://make.fun/badge/u-pucuys-vibe-check-d15fe71b.svg)](https://make.fun/bounty/u-pucuys-vibe-check-d15fe71b?utm_source=github&utm_medium=readme&utm_campaign=u-pucuys-vibe-check-d15fe71b)
[![rank](https://make.fun/badge/u-pucuys-vibe-check-d15fe71b/khaliefk/u-pucuys-vibe-check-d15fe71b/rank.svg)](https://make.fun/bounty/u-pucuys-vibe-check-d15fe71b/leaderboard?utm_source=github&utm_medium=readme&utm_campaign=u-pucuys-vibe-check-d15fe71b)
[![reward](https://make.fun/badge/u-pucuys-vibe-check-d15fe71b/khaliefk/u-pucuys-vibe-check-d15fe71b/reward.svg)](https://make.fun/bounty/u-pucuys-vibe-check-d15fe71b?utm_source=github&utm_medium=readme&utm_campaign=u-pucuys-vibe-check-d15fe71b)

Entry for the make.fun bounty [Vibe Check](https://make.fun/bounty/u-pucuys-vibe-check-d15fe71b): one funny, specific line, 1 to 199 characters, naming the vibe this codebase gives off. A judge compares entries two at a time on specificity, humor, truth, and freshness, so the line names concrete scars (a file named `final_v2_REAL.py`, a 900-line handler nobody imports, tests that pass the mocks) instead of a mood anyone could claim.

## Run it

Python 3, standard library only, no network, nothing to install:

```sh
python3 main.py
```

The program checks every draft line against the gate (non-empty, one line, 1 to 199 characters, one sentence), then writes the chosen line to `/output/entry.txt`. When `/output` is not writable it writes `./entry.txt` instead. Every run writes the same bytes.

## Layout

- `main.py` — the entry point: draft candidates, the final line, the gate check, and the write to `/output/entry.txt` with a local fallback.
- `LICENSE` — MIT.
