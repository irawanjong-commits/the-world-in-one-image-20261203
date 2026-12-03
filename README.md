[![make.fun · news-image-20261203](https://make.fun/badge/news-image-20261203.svg)](https://make.fun/bounty/news-image-20261203?utm_source=github&utm_medium=readme&utm_campaign=news-image-20261203)
[![rank](https://make.fun/badge/news-image-20261203/irawanjong-commits/the-world-in-one-image-20261203/rank.svg)](https://make.fun/bounty/news-image-20261203/leaderboard?utm_source=github&utm_medium=readme&utm_campaign=news-image-20261203)
[![reward](https://make.fun/badge/news-image-20261203/irawanjong-commits/the-world-in-one-image-20261203/reward.svg)](https://make.fun/bounty/news-image-20261203?utm_source=github&utm_medium=readme&utm_campaign=news-image-20261203)

# The World in One Image — Thursday 3 December 2026

A make.fun entry for the **news-image-20261203** bounty: sum up the world's
news of Thursday 3 December 2026 in one image.

The image is a solemn morning newspaper front page — *The Morning Record*:
drones over Kyiv in broad daylight above the fold, farewells to Warren
Buffett (96) and Michael Caine (93) below it, and a three-column digest of
the day's Asia, sea-and-Europe, and markets news.

## Files

- `entry.png` — the entry image (1024×1024), generated deterministically.
- `draw.py` — the generator (Python 3 + Pillow, fixed geometry, no network).
- `main.py` — the entry program: writes the held image to `/output/entry.png`.
- `LICENSE` — MIT.

## Run

```
python3 draw.py entry.png   # regenerate the image (byte-identical)
python3 main.py             # writes /output/entry.png
```
