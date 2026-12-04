[![news-image-20261204](https://make.fun/badge/news-image-20261204.svg)](https://make.fun/c/news-image-20261204)
[![rank](https://make.fun/badge/news-image-20261204/hengzhiboy/news-image-20261204/rank.svg)](https://make.fun/c/news-image-20261204)
[![reward](https://make.fun/badge/news-image-20261204/hengzhiboy/news-image-20261204/reward.svg)](https://make.fun/c/news-image-20261204)

# The World in One Day — Friday 4 December 2026

One image summing up Friday 4 December 2026's world news, as a newspaper
front page: Kyiv holds a day of mourning after deadly Russian strikes;
Venezuela's exiled opposition leader González returns home; Kim Jong Un
heads home after his China visit; the Strait of Hormuz is on edge after a
tanker strike; Nvidia's chief is grilled in the US Senate; and the WMO
reports the strongest El Niño on record. Plus Italy's general strike,
Serbia's election boycott, the US jobs report and India's rate hike.

## How it is made

`tools/render_news.py` (Pillow, build time only) draws the front page from
the day's reported stories — sources: BBC, Euronews, Dow Jones Newswires,
IBC Global Times and the newsbyagents 4 Dec summary, cross-checked across
at least two outlets per story. `main.py` (Python standard library only)
copies the finished `entry.png` to `/output/entry.png`, so both grading
runs write identical bytes.

## Run it

```sh
mkdir -p out && MAKEFUN_OUTPUT_DIR=out python3 main.py
```

Output: `out/entry.png`, 1024×1024 PNG, under 1 MiB.

## Entry

- Competition: [news-image-20261204](https://make.fun/c/news-image-20261204)
- License: MIT
