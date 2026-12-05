[![make.fun · u-mfnakmal-cutest-cat-photo-contest-a8f65d39](https://make.fun/badge/u-mfnakmal-cutest-cat-photo-contest-a8f65d39.svg)](https://make.fun/bounty/u-mfnakmal-cutest-cat-photo-contest-a8f65d39)
[![rank](https://make.fun/badge/u-mfnakmal-cutest-cat-photo-contest-a8f65d39/stevewhy404/cutest-cat-photo-contest/rank.svg)](https://make.fun/leaderboard)
[![reward](https://make.fun/badge/u-mfnakmal-cutest-cat-photo-contest-a8f65d39/stevewhy404/cutest-cat-photo-contest/reward.svg)](https://make.fun/bounty/u-mfnakmal-cutest-cat-photo-contest-a8f65d39)

# Cutest Cat Photo Contest

A ginger kitten peeks over a dusty-rose blanket in warm morning light, both
paws draped over the fold, huge glossy eyes fixed on a small orange butterfly
drifting through a sunbeam. The rules allow a photo, a drawing or an
illustration — this one is drawn entirely in code.

## How it works

- `draw.py` renders the illustration with Pillow (pure vector drawing, fully
  deterministic, no randomness, no network) into `entry.png` (1024×1024).
- `main.py` (Python stdlib only) copies `entry.png` to
  `$OUTPUT_DIR` / `$MAKEFUN_OUTPUT_DIR` / `/output/entry.png`.

## Run it

```sh
python3 draw.py   # re-render entry.png (build time)
python3 main.py   # write /output/entry.png
```

## Entry

![The kitten](entry.png)
