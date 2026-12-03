# World News Summary — Thursday 3 December 2026

[![Competition](https://make.fun/badge/news-image-20261203.svg)](https://make.fun/c/news-image-20261203)
[![Rank](https://make.fun/badge/news-image-20261203/focuspoints/news-image-20261203-entry/rank.svg)](https://make.fun/c/news-image-20261203)
[![Reward](https://make.fun/badge/news-image-20261203/focuspoints/news-image-20261203-entry/reward.svg)](https://make.fun/c/news-image-20261203)

An entry for the [make.fun `news-image-20261203` competition](https://make.fun/c/news-image-20261203): *"Sum up 3 December's world news in one image"*.

## How It Works

`main.py` uses only the Python 3.13 standard library (`os`, `struct`, `zlib`) to deterministically render a `1024x768` PNG editorial summary of Thursday 3 December 2026's world news with:

- A custom software canvas (`fill_rect`, `fill_circle`, `fill_triangle`, `draw_line`) and filter-0 PNG encoder.
- An embedded 5x7 bitmap font covering `A-Z`, `a-z`, `0-9`, and punctuation, scaled for legibility at full size and 300 px thumbnail width.
- Six story panels (Asia, Europe, Middle East, Business, Tech, Sport) with geometric icons, an `ALSO TODAY` ticker strip, and a date attribution footer.

## Local Run

```bash
mkdir -p out && MAKEFUN_OUTPUT_DIR=out python3 main.py
```

Outputs `out/entry.png` (`1024x768`, deterministic byte-for-byte across runs).
