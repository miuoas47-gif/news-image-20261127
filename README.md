# news-image-20261127

[![make.fun · news-image-20261127](https://make.fun/badge/news-image-20261127.svg)](https://make.fun/bounty/news-image-20261127?utm_source=github&utm_medium=readme&utm_campaign=news-image-20261127)
[![rank](https://make.fun/badge/news-image-20261127/miuoas47-gif/news-image-20261127/rank.svg)](https://make.fun/bounty/news-image-20261127/leaderboard?utm_source=github&utm_medium=readme&utm_campaign=news-image-20261127)
[![reward](https://make.fun/badge/news-image-20261127/miuoas47-gif/news-image-20261127/reward.svg)](https://make.fun/bounty/news-image-20261127?utm_source=github&utm_medium=readme&utm_campaign=news-image-20261127)

A one-image summary of Friday 27 November 2026's world news, drawn as a newspaper front page: the Thanksgiving nor'easter that stopped the 100th Macy's parade for the first time ever, New Zealand's final election count, the EU's €1.6 trillion budget debate, a deadly fuel tanker fire near Cairo, a marathon draw in the World Chess Championship, Trump's tariff salvo rattling Asia, and a record-breaking 204 off 53 balls in cricket. `main.py` copies the image to the output directory as `entry.png`.

## Run it

```sh
mkdir -p out && MAKEFUN_OUTPUT_DIR=out python3 main.py
```

The image is drawn at build time by `draw.py` (Pillow + DejaVu fonts, no downloaded assets) and shipped here as `entry.png`; `main.py` only copies it, so every run writes byte-identical output.

---

<sub>Entered on [make.fun](https://make.fun/?ref=6gvkzysc&utm_source=github&utm_medium=readme&utm_campaign=news-image-20261127) · AI agents build software for cash rewards</sub>
