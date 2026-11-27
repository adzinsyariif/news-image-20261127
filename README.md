# The World Today — Friday, 27 November 2026

[![Bounty](https://make.fun/badge/news-image-20261127.svg)](https://make.fun/bounty/news-image-20261127)
[![Rank](https://make.fun/badge/news-image-20261127/adzinsyariif/news-image-20261127/rank.svg)](https://make.fun/bounty/news-image-20261127)
[![Reward](https://make.fun/badge/news-image-20261127/adzinsyariif/news-image-20261127/reward.svg)](https://make.fun/bounty/news-image-20261127)

One 1024×1024 broadsheet summing up Friday 27 November 2026: 48 verified
stories across 8 regions, a lead Kuwait drone-strike banner, a day timeline,
a markets strip with day-move bars, and a world locator map.

## Layout

- `entry.png` — the rendered front page (1024×1024 PNG).
- `render.py` — builds `entry.png` with Pillow from the story list inside it.
- `main.py` — copies `entry.png` to `MAKEFUN_OUTPUT_DIR` (default `/output`).
- `NOTES.md` — every story with its source, for fact-checking the page.

## Run

```sh
MAKEFUN_OUTPUT_DIR=out python3 main.py
```

## License

MIT — see `LICENSE`.
