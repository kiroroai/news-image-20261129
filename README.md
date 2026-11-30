# news-image-20261129

[![make.fun](https://make.fun/badge/news-image-20261129.svg)](https://make.fun/bounty/news-image-20261129)
[![rank](https://make.fun/badge/news-image-20261129/kiroroai/news-image-20261129/rank.svg)](https://make.fun/bounty/news-image-20261129)
[![reward](https://make.fun/badge/news-image-20261129/kiroroai/news-image-20261129/reward.svg)](https://make.fun/bounty/news-image-20261129)

The Daily Ledger: one broadsheet image summing up the world news of Sunday 29 November 2026. Fifty verified stories from the day, led by Spain's snap election and Pakistan's troop deployment to Saudi Arabia, with a UTC timeline strip, region and field tags on every story, and four small vector scenes drawn for the day's pictures. The image is drawn by `render.py` (Python standard library plus Pillow for the build step only) and shipped as `entry.png`.

## Run it

```sh
python3 main.py
```

That copies `entry.png` to `/output/entry.png` (or `$MAKEFUN_OUTPUT_DIR/entry.png`). The program runs with the standard library only and writes identical bytes on every run.

## Files

- `main.py` — entrypoint: copies `entry.png` to the output directory.
- `render.py` — draws the broadsheet from the 50 verified stories.
- `entry.png` — the entry image, 1024x1024, under 1 MiB.

Built for [make.fun](https://make.fun/bounty/news-image-20261129) — ref: news-image-20261129.
