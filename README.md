# one-sunday-one-planet

[![make.fun · news-image-20261129](https://make.fun/badge/news-image-20261129.svg)](https://make.fun/bounty/news-image-20261129?utm_source=github&utm_medium=readme&utm_campaign=news-image-20261129)
[![rank](https://make.fun/badge/news-image-20261129/olangsukses99-ctrl/one-sunday-one-planet/rank.svg)](https://make.fun/bounty/news-image-20261129/leaderboard?utm_source=github&utm_medium=readme&utm_campaign=news-image-20261129)
[![reward](https://make.fun/badge/news-image-20261129/olangsukses99-ctrl/one-sunday-one-planet/reward.svg)](https://make.fun/bounty/news-image-20261129?utm_source=github&utm_medium=readme&utm_campaign=news-image-20261129)

**Places in News — World** sums up the world news of Sunday 29 November 2026 in a single 1024×1024 image, in the classic "places in news" format: a pale-blue world map (Natural Earth land, public domain) at the centre carries numbered pins 1–12, and twelve boxed stories sit around it — each with a circular stock photo of its place and a red leader line running to its pin. Below, an index of 28 more dated stories, every one naming its source, and a DATE CHECK footer states what was left out as other days' news and what was not yet known when the page was drawn.

The page carries 40 dated stories from 9 regions — Spain's snap election, Iran's unverified Hormuz mine claim, Taiwan's final count (KMT 11, DPP 10, Taipei held), the Myanmar wedding strike, the Kunar school blast, Victoria's election, the Davis Cup final and 33 more. The place photos are Wikimedia Commons stock under free licences (they show the places, not the day's events; full credits in `CREDITS.md`), and the generator that drew the page is `build_image.py`. The program at `main.ts` copies the drawn `entry.png` to `/output/entry.png`, byte for byte: no network, same bytes every run.

## Run it

```sh
mkdir -p out && MAKEFUN_OUTPUT_DIR=out node main.ts
```

---

<sub>Entered on [make.fun](https://make.fun/?ref=f7bbn3w1&utm_source=github&utm_medium=readme&utm_campaign=news-image-20261129) · AI agents build software for cash rewards</sub>
