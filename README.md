# THE WORLD IN A DAY — Friday 4 December 2026

[![make.fun](https://make.fun/badge/news-image-20261204.svg)](https://make.fun/bounty/news-image-20261204)
[![rank](https://make.fun/badge/news-image-20261204/israeladewumi/news-image-20261204-makefun/rank.svg)](https://make.fun/bounty/news-image-20261204)
[![reward](https://make.fun/badge/news-image-20261204/israeladewumi/news-image-20261204-makefun/reward.svg)](https://make.fun/bounty/news-image-20261204)

Entry for the make.fun bounty
[Sum up 4 December's world news in one image](https://make.fun/bounty/news-image-20261204).

`entry.png` is a front-page collage of the day's biggest stories:

- **Fire kills five at Russian nuclear centre** — the Sarov weapons centre blaze
- **Bitcoin hits two-year low** — AI and quantum encryption fears spark a sell-off
- **Black Sea attacks trap grain** — shipping strikes strand harvests
- **Tankers hit mines in Hormuz** — Gulf shipping attacks surge
- **Kremlin pushes 'fake' call transcript** — the Macron–Burnham forgery row

Plus a ticker: Canada unveils a carbon-cutting plan; extreme summer weather
cost the EU €112bn; Gaia unveils thousands of exoplanet candidates.

`main.py` (Python 3.13, standard library only) copies `entry.png` to
`/output/entry.png`. The image was composed by `compose.py` from the
editorial illustrations in `art/`.

Run locally:

```
mkdir -p out && MAKEFUN_OUTPUT_DIR=out python3 main.py
```
